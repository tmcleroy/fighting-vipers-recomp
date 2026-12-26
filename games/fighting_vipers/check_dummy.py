#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 Tommy McLeroy. Part of Fighting Vipers Recomp: https://github.com/tmcleroy/fighting-vipers-recomp
"""The training dummy's Record and Replay (src/training.cpp), played through in the game's training mode and judged frame by
frame: a recording made with player 1's pad must come back as the same moves. No window, no GPU.

    games/fighting_vipers/check_dummy.py               (make check-dummy; the game built, its disc in disc/)
    games/fighting_vipers/check_dummy.py --self-test   its judging, on made-up frames (no game needed; make audit runs it)

    --program P  the game's program (build/fighting_vipers/fighting_vipers)   --disc D  the disc's .cue or .chd
    --out DIR    logs and states (work/check-dummy)

The training mode is reached and a state kept once the two may move. Then, in one run (the recording is the program's, kept
through the loading of a state):
  record   Dummy: record switched on and player 1's pad worked: down, a jump, a step back and one towards, a punch, a kick, a low
           kick, down. The opponent must be given every press, player 1's own fighter none, and jump and attack
  replay   Dummy: replay: two passes and a part of a third, every press on its frame
  again    replay switched off in the middle of a pass and on again: from the recording's start
  same     the state loaded and the replay begun on the frame the recording was: both fighters where they were and doing what
           they did, exactly, on every frame. Then begun 1, 2 and 3 frames later: the same moves on the same frames of it
  side     from the other side: left and right turned round (towards stays towards), the steps going the other way
  loaded   the state loaded in the middle of a recording: a new one is begun, with nothing of the first in it
Exits 0 if every part is right."""
import argparse
import math
import os
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
RIGHT, LEFT, DOWN, UP, START, A, C, B = 0x8000, 0x4000, 0x2000, 0x1000, 0x0800, 0x0400, 0x0200, 0x0100  # (the pad's bits)
# (src/fv.h's input bits; right is towards the other fighter in the log)
PUNCH, KICK, GUARD, IN_DOWN, IN_UP, TOWARDS, AWAY = 0x01, 0x02, 0x04, 0x10, 0x20, 0x40, 0x80
PAD = {DOWN: IN_DOWN, UP: IN_UP, A: GUARD, B: PUNCH, C: KICK}
OFF, RECORD, REPLAY = 0, 9, 10
LINE = re.compile(r'^dummy-frame \d+ fight (\d) mode (\d+) at (\d+) len (\d+) one (\w+) two (\w+) x (-?\d+) (-?\d+) z (-?\d+) (-?\d+) '
                  r'y (-?\d+) (-?\d+) right (\d) state (\w+) (\w+)', re.M)
KEYS = ('fight', 'mode', 'at', 'len', 'one', 'two', 'x1', 'x2', 'z1', 'z2', 'y1', 'y2', 'right', 'state1', 'state2')
PLACES = KEYS[6:12] + KEYS[13:]

# What is recorded, on the pad: the frame from the recording's first, for how many, and what is held (the opponent begins on the
# right: left is towards player 1), its attacks out of reach. It ends standing still, for the next pass to begin so
MOVES = [(20, 3, DOWN), (60, 6, UP), (150, 40, RIGHT), (220, 16, LEFT), (260, 5, B), (330, 5, C), (400, 8, DOWN | C), (480, 3, DOWN)]
LENGTH = 540
BACK, ON = MOVES[2], MOVES[3]
LEAD = 30


def pad(n):
    return next((bits for start, count, bits in MOVES if start <= n < start + count), 0)


def expected(n):
    """The recording's nth frame as the game is given it, from the opponent's side"""
    bits = pad(n)
    return sum(given for button, given in PAD.items() if bits & button) | (AWAY if bits & RIGHT else 0) | (TOWARDS if bits & LEFT else 0)


class Script:
    """One run's frames, counted from the first after the state is loaded: when it is loaded again, what is switched on, and
    what player 1's pad does"""

    def __init__(self, side):
        self.loads, self.dummy, self.press = [], [], []
        self.record = LEAD
        self.switch(self.record, 'dummy_record')
        self.moves(self.record)
        self.switch(self.record + LENGTH, 'off')
        self.replay = self.record + LENGTH + 20
        self.switch(self.replay, 'dummy_replay')
        off = self.replay + 2 * LENGTH + 100  # (in the third pass)
        self.switch(off, 'off')
        self.again = off + 30
        self.switch(self.again, 'dummy_replay')
        self.end = self.again + LENGTH
        self.same = []
        for late in range(4):
            start = self.load()
            self.same.append(start + LEAD + late)
            self.switch(self.same[-1], 'dummy_replay')
            self.end = self.same[-1] + LENGTH
        self.side = None
        if side:
            start = self.load()
            self.press += [(start + at, count, bits) for at, count, bits in side]
            self.side = start + SIDE_FRAMES
            self.switch(self.side, 'dummy_replay')
            self.end = self.side + LENGTH
        start = self.load()
        self.switch(start + LEAD, 'dummy_record')
        self.press.append((start + LEAD + MOVES[0][0], MOVES[0][1], DOWN))
        self.cut = start + LEAD + 100
        self.end = self.cut
        self.loaded = self.load(stop=False)
        self.end += 60

    def load(self, stop=True):
        if stop:
            self.switch(self.end - 1, 'off')
        self.loads.append(self.end)
        return self.end

    def switch(self, at, what):
        self.dummy.append((at, what))

    def moves(self, at):
        self.press += [(at + start, count, bits) for start, count, bits in MOVES]


# The ways to the opponent's other side, tried in turn: what player 1 does and when; then left to stand
SIDE_FRAMES = 700
SIDES = [[(20, 60, RIGHT), (100, 5, A | B)], [(20, 90, RIGHT), (130, 5, A | B)], [(20, 40, RIGHT), (80, 5, A | B)],
         [(20, 60, RIGHT), (100, 30, UP | RIGHT)], [(20, 60, RIGHT), (100, 40, UP | RIGHT | A)], [(20, 100, RIGHT), (140, 60, UP | RIGHT)],
         [(20, 120, RIGHT), (160, 5, RIGHT | A | B)], [(20, 60, RIGHT), (100, 5, RIGHT | A | B)]]


def apart(f):
    return math.hypot(f['x2'] - f['x1'], f['z2'] - f['z1']) / 65536


IN_THE_AIR = 0x10  # (src/fv.h, fighter::kState)
SWAY = 0.15  # (how far a fighter moves about as it stands; a step is several times that)


def runs(frames):
    """[3, 4, 5, 9] as 3-5, 9 (the first few)"""
    out = []
    for n in frames:
        if out and out[-1][1] == n - 1:
            out[-1][1] = n
        else:
            out.append([n, n])
    return ', '.join(f'{a}-{b}' if a != b else str(a) for a, b in out[:4]) + (' ...' if len(out) > 4 else '')


def judge(log, script, say):
    def presses(begin, count=LENGTH, late=0):
        bad = [n for n in range(count) if log[begin + n]['two'] != expected(n)]
        return [f'{len(bad)} frames with other presses than recorded ({runs(bad)})'] if bad else []

    def moved(f, begin, step):
        return apart(log[begin + step[0] + step[1]]) - apart(log[begin + step[0]])

    recorded = script.record
    log_record = log[recorded:recorded + LENGTH]
    wrong = presses(recorded)
    if any(f['mode'] != RECORD for f in log_record) or log[recorded - 1]['mode'] == RECORD:
        wrong.append('not recording on just those frames')
    if any(f['one'] for f in log_record):
        wrong.append("player 1's own fighter was given presses too")
    if log[script.replay - 1]['len'] != LENGTH:
        wrong.append(f"{log[script.replay - 1]['len']} frames kept of {LENGTH}")
    if not all(f['fight'] for f in log):
        wrong.append('not in the fight throughout')
    flown, busy = sum(f['state2'] & IN_THE_AIR != 0 for f in log_record), sum(f['state2'] != log_record[0]['state2'] for f in log_record)
    if not flown or not busy:
        wrong.append(f'the dummy was off the ground for {flown} frames and doing something for {busy}: nothing to judge a replay by')
    say('record', wrong, f'{LENGTH} frames, {flown} off the ground, {busy} doing something')

    for n in range(2):
        say(f'replay, pass {n + 1}', presses(script.replay + n * LENGTH) + ([] if log[script.replay]['mode'] == REPLAY else ['no replay']))
    say('switched off and on again', presses(script.again))

    for late, begin in enumerate(script.same):
        wrong = presses(begin)
        if late:
            # (they sway as they stand, so where in the sway a move begins is another place, by a little)
            bad = [n for n in range(LENGTH) if log[begin + n]['state2'] != log_record[n]['state2']]
            if bad:
                wrong.append(f'the dummy is not doing what it did in {len(bad)} frames ({runs(bad)})')
            off = max(abs((apart(log[begin + n]) - apart(log[begin])) - (apart(log_record[n]) - apart(log_record[0]))) for n in range(LENGTH))
            if off > SWAY:
                wrong.append(f'up to {off:.2f} from where it went as recorded')
        else:
            bad = [n for n in range(LENGTH) if any(log[begin + n][k] != log_record[n][k] for k in PLACES)]
            if bad:
                wrong.append(f'the fighters are not where they were, doing what they did, in {len(bad)} frames ({runs(bad)})')
        say(f'same, {late} frames later' if late else 'same', wrong)

    if script.side is None:
        say('side', ['no way found to the other side'])
    else:
        wrong = presses(script.side)
        if log[script.side]['right'] == log[recorded]['right']:
            wrong.append('the dummy is not on the other side')
        steps = [(moved(log, recorded, step), moved(log, script.side, step)) for step in (BACK, ON)]
        if any(a * b <= 0 for a, b in steps):
            wrong.append('not turned round: ' + ', '.join(f'{what} {b:+.2f}, {a:+.2f} as recorded' for what, (a, b) in zip(('back', 'towards'), steps)))
        say('side', wrong)

    kept = log[script.end - 1]['len']
    wrong = [] if log[script.cut - 1]['mode'] == RECORD and log[script.cut - 1]['len'] == script.cut - 1 - script.loads[-2] - LEAD + 1 else ['not recording as the state was loaded']
    if kept != script.end - script.loaded:
        wrong.append(f'{kept} frames in a recording that began {script.end - script.loaded} frames ago')
    say('loaded', wrong)


class Game:
    def __init__(self, program, disc, out):
        self.program, self.disc, self.out = Path(program).resolve(), Path(disc).resolve(), Path(out).resolve()
        self.out.mkdir(parents=True, exist_ok=True)

    def run(self, name, frames, presses, *more, **environment):
        """`presses`: (frame, for how many, what player 1's pad holds). The log's lines, and all that was said"""
        edges = sorted({0} | {e for at, count, _ in presses for e in (at, at + count)})
        movie = self.out / f'{name}.movie'
        movie.write_text(''.join(f'{e} {sum(b for at, count, b in presses if at <= e < at + count):04x} 0000\n' for e in edges))
        for kept in ('settings.ini', 'backup.bin'):
            (self.out / kept).unlink(missing_ok=True)
        done = subprocess.run([self.program, '--disc', self.disc, '--headless', '--frames', str(frames), '--movie', movie, '--settings', self.out / 'settings.ini',
                               '--backup', self.out / 'backup.bin', *more], capture_output=True, text=True, cwd=self.out,
                              env=dict(os.environ, FV_DUMMY_LOG='1', **environment))
        said = done.stdout + done.stderr
        (self.out / f'{name}.log').write_text(said)
        if done.returncode:
            sys.exit(f'{name}: the program stopped: ' + (said.strip().splitlines() or ['nothing said'])[-1])
        return [dict(zip(KEYS, (int(v, 16) if k in ('one', 'two', 'state1', 'state2') else int(v) for k, v in zip(KEYS, row)))) for row in LINE.findall(said)]

    # (the title, the menu's third row, then the first of everything asked until the fight)
    MENU = [(400, 5, START), (460, 4, DOWN), (490, 4, DOWN), (520, 4, START)]
    STATES = range(1100, 2000, 100)

    def to_the_fight(self):
        states = ','.join(f'{n}:{self.out}/{n}.state' for n in self.STATES)
        self.run('start', self.STATES[-1] + 2, self.MENU + [(n, 5, C) for n in range(620, 900, 90)], '--state-save', states)
        for n in self.STATES:
            state = self.out / f'{n}.state'
            log = self.run('look', 100, [], '--state-load', f'{LOAD}:{state}')
            if len(log) > 90 and all(f['fight'] and f['state2'] == log[-1]['state2'] and f['state1'] == log[-1]['state1'] for f in log[-60:]):
                self.state = state
                # (frames of the run before the first in the fight)
                self.before = 100 - len(log)
                return
        sys.exit('no fight reached')

    def find_side(self):
        for way in SIDES:
            log = self.run('side', self.before + SIDE_FRAMES, [(at + self.before, count, bits) for at, count, bits in way], '--state-load', f'{LOAD}:{self.state}')
            if log and all(f['right'] != log[0]['right'] and f['state2'] == log[0]['state2'] for f in log[-60:]):
                return way
        return None

    def check(self, say):
        self.to_the_fight()
        script = Script(self.find_side())
        loads = [LOAD + n for n in (0, *script.loads)]
        # A frame's presses are the fight's in the frame they are read, `late` frames of the run on: found out here
        log = None
        for late in (0, 1, 2):
            log = self.run('dummy', self.before + script.end, [(at + self.before - late, count, bits) for at, count, bits in script.press],
                           '--state-load', ','.join(f'{n}:{self.state}' for n in loads), FV_DUMMY_AT=','.join(f'{at}:{what}' for at, what in script.dummy))
            if len(log) == script.end and log[script.record + MOVES[0][0]]['two'] and not log[script.record + MOVES[0][0] - 1]['two']:
                break
        if len(log) != script.end:
            sys.exit(f'{len(log)} frames of the fight logged of {script.end}')
        judge(log, script, say)


LOAD = 5  # (the frame of a run a state is loaded on)


def self_test():
    """The judging on a made-up fight that does what it is told, and on ones broken in the ways a replay can be"""
    script = Script(SIDES[0])

    def play(shift=0, drop=0, goes_on=False, turns=True, keeps=False):
        log = [dict(fight=1, mode=OFF, at=0, len=LENGTH, one=0, two=0, x1=0, x2=5 << 16, z1=0, z2=0, y1=0, y2=0, right=1, state1=0, state2=0) for _ in range(script.end)]
        parts = [(script.record, RECORD, 0)] + [(at, REPLAY, 0) for at in [script.replay, script.replay + LENGTH, *script.same, script.side]]
        parts.append((script.again, REPLAY, 100 if goes_on else 0))
        for begin, mode, offset in parts:
            place = 5.0
            for n in range(LENGTH):
                bits = expected((n - (shift if mode == REPLAY else 0) + offset) % LENGTH) & ~(drop if mode == REPLAY else 0)
                other = begin == script.side
                sent = bits ^ (TOWARDS | AWAY) if other and not turns and bits & (TOWARDS | AWAY) else bits
                place += 0.02 * ((sent & AWAY > 0) - (sent & TOWARDS > 0))
                log[begin + n].update(mode=mode, two=sent, x2=int(place * 65536) * (-1 if other else 1), right=0 if other else 1, y2=0, state2=bits | IN_THE_AIR * (66 < n - (shift if mode == REPLAY else 0) < 100))
        first = script.loads[-2] + LEAD
        for n in range(first, script.end):
            again = n >= script.loaded
            log[n].update(mode=RECORD, len=n + 1 - (script.loaded if again and not keeps else first))
        bad = []
        judge(log, script, lambda name, wrong, right='': bad.append(name) if wrong else None)
        return bad

    wanted = [('as it should be', {}, lambda bad: not bad), ('a frame late', dict(shift=1), lambda bad: 'replay, pass 1' in bad and 'same' in bad),
              ('the punch dropped', dict(drop=PUNCH), lambda bad: 'replay, pass 2' in bad and 'side' in bad),
              ('on from where it was', dict(goes_on=True), lambda bad: bad == ['switched off and on again']),
              ('not turned round', dict(turns=False), lambda bad: bad == ['side']), ('a recording goes on', dict(keeps=True), lambda bad: bad == ['loaded'])]
    failed = 0
    for name, broken, right in wanted:
        bad = play(**broken)
        failed += not right(bad)
        print(f"  {'ok  ' if right(bad) else 'FAIL'} {name}: {', '.join(bad) or 'nothing'} found wrong")
    print('check_dummy self-test: ' + ('FAILED' if failed else 'ok'))
    return 1 if failed else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--program', default=ROOT / 'build/fighting_vipers/fighting_vipers')
    parser.add_argument('--disc')
    parser.add_argument('--out', default=ROOT / 'work/check-dummy')
    parser.add_argument('--self-test', action='store_true')
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    disc = args.disc or next(iter(sorted((ROOT / 'disc').glob('*.cue'))), None)
    if not disc:
        parser.error('no disc: disc/*.cue, or --disc')
    failed = []

    def say(name, wrong, right=''):
        print(f'  {name}: ' + (f"FAIL: {'; '.join(wrong)}" if wrong else f'ok{right and ": " + right}'), flush=True)
        if wrong:
            failed.append(name)

    Game(args.program, disc, args.out).check(say)
    print('check_dummy: ' + (f'{len(failed)} parts FAILED' if failed else 'ok'))
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
