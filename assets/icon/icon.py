#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 Tommy McLeroy. Part of Fighting Vipers Recomp: https://github.com/tmcleroy/fighting-vipers-recomp
#
# The Fighting Vipers Recomp icon, written as icon.svg: FV in tall arcade lettering (a chrome face in bands, a red rim,
# a deep drop down and to the right, as sf3comp's icon has), in front of a panel of chain-link fence in a red frame
# with a yellow top rail: the walls round every Fighting Vipers arena, seen head-on. The letters are the outlines of
# an open-licence font (fonts/: Rubik Mono One, SIL OFL 1.1). Drawn from scratch: no maker's logo, no lettering or
# art from the game.
#
#   python3 assets/icon/icon.py && <recomp-common>/tools/make_icons.sh assets/icon/icon.svg assets/icon assets/icon/android
#
# Needs fontTools and shapely (pip install fonttools shapely). The tile and colours follow recomp-common's
# docs/ICONS.md. The SVG has no transform= and no gradients, as make_icons.sh's renderer needs: polygons, and paths of
# straight lines (even-odd, for holes); the tile is the only shape with rx="224".
import io
import math
import os

from fontTools.pens.basePen import BasePen
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from shapely import affinity
from shapely.geometry import Point, Polygon, box
from shapely.ops import unary_union

HERE = os.path.dirname(os.path.abspath(__file__))


def font(name, weight=None):
    f = TTFont(os.path.join(HERE, 'fonts', name))
    if weight:  # (Cinzel is a variable font: its Black)
        f = instancer.instantiateVariableFont(f, {'wght': weight})
        buf = io.BytesIO(); f.save(buf); buf.seek(0); f = TTFont(buf)
    return f


class Flat(BasePen):
    """A glyph's outline as straight-line contours (curves cut into short lines)."""
    def __init__(self, glyphs):
        super().__init__(glyphs); self.contours = []; self.c = []
    def _moveTo(self, p): self.c = [p]
    def _lineTo(self, p): self.c.append(p)
    def _curveToOne(self, a, b, c):
        p = self.c[-1]
        for k in range(1, 9):
            t = k / 8; u = 1 - t
            self.c.append(tuple(u**3 * p[i] + 3 * u * u * t * a[i] + 3 * u * t * t * b[i] + t**3 * c[i] for i in (0, 1)))
    def _qCurveToOne(self, a, b):
        p = self.c[-1]
        for k in range(1, 7):
            t = k / 6; u = 1 - t
            self.c.append(tuple(u * u * p[i] + 2 * u * t * a[i] + t * t * b[i] for i in (0, 1)))
    def _closePath(self):
        if len(self.c) > 2: self.contours.append(self.c)
        self.c = []
    _endPath = _closePath


def text(f, s, track=0):
    glyphs = f.getGlyphSet(); cmap = f.getBestCmap(); x = 0; parts = []
    for ch in s:
        g = glyphs[cmap[ord(ch)]]; pen = Flat(glyphs); g.draw(pen); shape = None
        for c in pen.contours:  # (even-odd: a contour inside another is a hole)
            p = Polygon([(x + a, -b) for a, b in c]).buffer(0)
            shape = p if shape is None else shape.symmetric_difference(p)
        if shape is not None: parts.append(shape)
        x += g.width + track
    return unary_union(parts)


def fit(shape, width, cx, top):
    x0, y0, x1, y1 = shape.bounds; s = width / (x1 - x0)
    shape = affinity.scale(shape, s, s, origin=(x0, y0))
    x0, y0, x1, y1 = shape.bounds
    return affinity.translate(shape, cx - (x0 + x1) / 2, top - y0)


def polygons(shape):
    return [p for p in (shape.geoms if hasattr(shape, 'geoms') else [shape]) if isinstance(p, Polygon) and p.area > 0.5]


def path(shape, fill):
    out = []
    for p in polygons(shape):
        d = ' '.join('M' + ' L'.join('%.1f %.1f' % c for c in list(r.coords)[:-1]) + ' Z' for r in [p.exterior, *p.interiors])
        out.append('<path d="%s" fill="%s" fill-rule="evenodd"/>' % (d, fill))
    return out


def bands(shape, colours):
    """shape filled in horizontal bands, top to bottom (a gradient in steps)."""
    x0, y0, x1, y1 = shape.bounds; n = len(colours); out = []
    for i, c in enumerate(colours):
        a = y0 + (y1 - y0) * i / n - (1e4 if i == 0 else 0)
        b = y0 + (y1 - y0) * (i + 1) / n + (1e4 if i == n - 1 else 0)
        out += path(shape.intersection(Polygon([(x0 - 50, a), (x1 + 50, a), (x1 + 50, b), (x0 - 50, b)])), c)
    return out


def drop(shape, dx, dy):
    """The walls of shape pushed back by (dx, dy), each coloured by the way it faces (light from the top left), the
    farthest drawn first."""
    walls = []; length = math.hypot(dx, dy)
    for p in polygons(shape.buffer(0)):
        for ring in [p.exterior, *p.interiors]:
            cs = list(ring.coords)
            for a, b in zip(cs, cs[1:]):
                ex, ey = b[0] - a[0], b[1] - a[1]; l = math.hypot(ex, ey)
                if l < 0.01: continue
                nx, ny = ey / l, -ex / l
                if p.contains(Point((a[0] + b[0]) / 2 + nx * 0.5, (a[1] + b[1]) / 2 + ny * 0.5)): nx, ny = -nx, -ny
                if nx * dx + ny * dy <= 0: continue  # (faces away from the drop: behind the face)
                lit = (-nx * 0.6 - ny * 0.8 + 1) / 2
                colour = DROP[min(len(DROP) - 1, int((1 - lit) * len(DROP)))]
                key = ((a[0] + b[0]) * dx + (a[1] + b[1]) * dy) / 2 / length
                walls.append((key, [a, b, (b[0] + dx, b[1] + dy), (a[0] + dx, a[1] + dy)], colour))
    out = path(affinity.translate(shape, dx, dy), DROP[0])
    for _, q, c in sorted(walls, key=lambda w: w[0]):
        out.append('<polygon points="%s" fill="%s" stroke="%s" stroke-width="0.8"/>' % (' '.join('%.1f,%.1f' % t for t in q), c, c))
    return out


def word(s, width, height, track):
    """s in Rubik Mono One, width x height (stretched taller than the font draws it), centred across the tile."""
    w = text(font('RubikMonoOne-Regular.ttf'), s, track)
    x0, y0, x1, y1 = w.bounds
    w = affinity.scale(w, width / (x1 - x0), height / (y1 - y0), origin=(x0, y0))
    x0, y0, x1, y1 = w.bounds
    return affinity.translate(w, 512 - (x0 + x1) / 2, -y0)


def centred(shapes, cy=540):
    """shapes moved together so their whole sits centred on cy (a little low of the middle)."""
    y0, y1 = unary_union(shapes).bounds[1::2]
    return [affinity.translate(s, 0, cy - (y0 + y1) / 2) for s in shapes]


def letters(w):
    """The lettering as sf3comp's: the drop down and to the right, a dark outer edge, the rim, the face in bands."""
    outline = w.buffer(12, join_style=1)
    return drop(outline, 22, 44) + path(outline, RIM_DARK) + path(w.buffer(7, join_style=1), RIM) + bands(w, FACE)


def write(body):
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1024" viewBox="0 0 1024 1024">',
           '<!-- Made by icon.py: edit that, not this. -->',
           '<rect width="1024" height="1024" rx="224" fill="#0d1016"/>'] + body + ['</svg>']
    with open(os.path.join(HERE, 'icon.svg'), 'w') as f:
        f.write('\n'.join(out) + '\n')

FACE = ['#ffffff', '#e8ecf2', '#c9d2e0', '#9aa6ba', '#7d889c', '#c9d2e0']  # (chrome, the face's bands top to bottom)
RIM, RIM_DARK = '#e0443a', '#8a1e18'                                       # (the rim and its outer edge)
DROP = ['#8a1e18', '#6a1612', '#4a0f0c', '#2e0906']                        # (the drop's walls, lit to dark)
RED, YELLOW, FENCE, PANEL = '#e0443a', '#ffd640', '#5d6677', '#1a1f2b'


def chainlink(region, cell=58, wire=7):
    """A diamond lattice of wire, clipped to region."""
    x0, y0, x1, y1 = region.bounds
    span = (x1 - x0) + (y1 - y0)
    lines = []
    for k in range(-int(span / cell) - 2, int(span / cell) + 3):
        c = x0 + k * cell
        lines.append(Polygon([(c - 2000, y0 - 2000), (c - 2000 + wire * 1.41, y0 - 2000), (c + 2000 + wire * 1.41, y0 + 2000), (c + 2000, y0 + 2000)]))
        lines.append(Polygon([(c + 2000, y0 - 2000), (c + 2000 + wire * 1.41, y0 - 2000), (c - 2000 + wire * 1.41, y0 + 2000), (c - 2000, y0 + 2000)]))
    return unary_union(lines).intersection(region)


# FV 520 x 300; the fence panel 640 x 600 (the art's 64%) behind it, the two centred together
fv, panel = centred([word('FV', 520, 300, 60), box(192, -150, 832, 450)])
inside = panel.buffer(-18, join_style=2)
x0, y0, x1, y1 = panel.bounds
body = path(panel, PANEL) + path(chainlink(inside), FENCE) + path(panel.difference(inside), RED)
body += path(box(x0, y0, x1, y0 + 18), YELLOW)  # (the top rail)
body += letters(fv)
write(body)
