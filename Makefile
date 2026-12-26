# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 Tommy McLeroy. Part of Fighting Vipers Recomp: https://github.com/tmcleroy/fighting-vipers-recomp
# Build a game with the satrecomp toolkit. Pick the game with GAME=<id>
# (a directory under games/ with a game.cfg); see satrecomp/build.mk for targets.
GAME ?= fighting_vipers
SR ?= satrecomp
include $(SR)/build.mk

# The training dummy's Record and Replay (games/fighting_vipers/check_dummy.py: the game's own disc, no window): run after any
# change to src/training.cpp, the input step or save states, and before a release
.PHONY: check-dummy
check-dummy: port
	games/fighting_vipers/check_dummy.py --program $(B)/fighting_vipers $(if $(DISC),--disc "$(DISC)")

# Nothing from the game, no emulator's sources, no personal paths (tools/audit.sh); run before every push
.PHONY: audit
audit:
	@tools/audit.sh
	@games/fighting_vipers/check_dummy.py --self-test
