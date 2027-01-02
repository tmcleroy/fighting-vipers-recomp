# Changelog

## Unreleased

- **Android: the launcher turns with the phone.** Held upright, every page fits the screen. The phone's rotation lock is
  respected. The game stays sideways.
- **CRT launcher**: with CRT output on, the launcher opens on the CRT in 240p, for a stick and buttons alone. Start up's CRT
  launcher switch turns it off.
- **Set up buttons asks whose controller first**: it shows the player and the controller's name before the buttons, and waits
  for a button on it again. A button on another controller chooses that one.
- **Menu button can be Off** (Controllers page): no gamepad button opens the in-game menu, Start and Select together included.
  Esc, F1 and a key or button given to Open the menu still do.
- **Cathode shader** (Shader): Jeffrey Wilbur's slot-mask TV from [nativeshvc](https://github.com/jeff-strutb/nativeshvc). Scanlines
  widen as they brighten, colors keep their brightness, and dithered shadows turn see-through.
- **CRT output on Linux** (X11: a CRT on Batocera, say): the game makes its own mode at the Saturn's exact rate as it starts, as on
  Windows, and puts the desktop back at the end. CRT picture works there too. Before, it only took a mode the system listed.
- **Launcher: IP addresses are hidden** on the Online page until you turn on **Show IP addresses**.
- **Overlay text** (Display): what an online match writes over the game (the names, the score, the ping and the input delay) in
  Small, Medium (the usual), Large or Extra large letters, with a dark outline, so they read on a CRT too. The match's code to
  give is as large as fits. The Frame time graph's numbers are larger too.
- **CRT DOS shaders** (Shader): three of Retro Crisis' presets, a sharp computer monitor made for a 4K screen: clean, dirty
  (softer, the colours bleeding) and with scanlines.
- **Save states made before this version don't load**: what a state holds has changed.
- **The in-game menu in your own colours**: a cog beside Resume opens eight themes and every colour of the menu, each set on
  a colour wheel or typed as red, green and blue or hex. **Export theme** writes them to a JSON file, which works in any of
  these ports; to import one, put it in the `menu_themes` folder or drop it on the open menu.
- **Android TV**: the app is listed among a TV's apps, with a picture of its own.
- **The dummy's replay starts at the recording's start each time**: switched on again, or after a new recording was made, it
  went on from the middle, where the replay before had been left.
- **Mono sound** (Sound): left and right played together, the same in both ears, so that with one earbud in nothing is
  missed. Recordings stay stereo.
- **The game's program opened directly** (not from the launcher) plays with the launcher's saved disc and settings. If the
  disc is missing, the launcher opens its setup page.
- **The sticks can be given to any action**: each way of the right stick, and of the left one, in the launcher's
  Controllers page and in the game's own Set up buttons. The right stick was not heard at all. A way of the left stick
  given to something does that alone, so a stick can be turned a quarter for a screen held upright.
- **A controller's layout set up in the launcher works in the game**: Set up buttons (Controllers) was kept for the
  launcher alone, so the game played the controller as if it had not been set up. The layout keeps the right stick now
  too (one saved before has none: Reset to default, or set it up again). An arcade stick the system knows only as a
  joystick plays as well, as it did in the launcher.
- **Frame time graph** (off by default): how long this machine works on each frame, as bars against the time the game's own
  screen gives one, in the top right corner: green with time to spare, yellow, then red at the line where frames begin to
  drop.
- **A red close button in the launcher**, always at its top right: with a gamepad, Right along the tabs gets to it. It was
  there only in full screen, and not in Steam's game mode, so a gamepad alone could not close the launcher.
- **Text and UI scale** in the launcher, and the launcher and menu in Korean.

## 0.4.0

- **Online play with rollback**: host or join from the launcher's new Online page (a match's code, the lobby, an
  invitation or an address). Both games start from the beginning with the host's saves and match settings; your own
  picture, sound and controls stay yours. The router is asked for a forward, and a relay is the last resort. The
  game's own online service is in `online/`. Widescreen is the host's for both. In a match, Esc opens a small menu
  over the game, which goes on for both players: your own picture, sound and touch rows, Mute and Leave match. When the
  two copies differ in their discs (the Japanese disc beside one only), the message says which.
- **Quit to launcher, one key or button**: the launcher's Controllers page has a new row for it, empty until you give it
  one. Pressed, the game quits at once and the launcher is back, as the menu's Quit game does.
- **The mouse pointer hides while it is still**: two seconds after it last moved, in the game; it comes back as soon as
  the mouse moves, and stays while the menu or the CRT picture adjustment is open.
- **Launcher: messages from the developer**: news about the port (online play being down, say) in a strip like the new
  version's, with Dismiss until the launcher is next opened, or for good with "Do not show again". Read from GitHub when
  the launcher opens, with the update check, and switched off with it.
- **Start up** (the launcher's Settings tab): open the launcher with the computer, open it full screen, and start a game
  full screen as soon as it opens; quitting the game comes back to the launcher. With Restart and shut down on, the
  game's menu has a System tab with Restart the computer and Shut down the computer, in red, each asking for a second
  press, and the launcher has the same buttons. While full screen the launcher has a close button (an × at the right
  of the top bar, and "Close the launcher" at the foot of the Sidebar layout).
- **Card size** (the Library's Filter & Sort): Small, as the game cards were, Medium or Large.

### Fixed

- **A variable-refresh (VRR) screen flickered with the launcher open**: the launcher now draws every frame of the
  screen while it is in front, where it rested at a few frames a second until the mouse moved.
- **A black window with a shader on, once the picture or the menu grew past a size**, on PCs whose graphics driver
  forces antialiasing (an override in the NVIDIA control panel): the picture is now drawn to the window, never copied,
  which such a window refuses at any size but its own.

## 0.3.1

- Android: shaders at full speed. With any Display page shader on, a phone dropped frames (a Retroid Flip 2): the
  game waited for the GPU each frame before going on. The shader's drawing now has a thread of its own, the picture
  shown as soon as it is drawn, no frame later (satrecomp #40).
- The OSSC shader drew a widescreen or stretched picture thin: it squeezed a picture already its shape to 4:3 again
  (satrecomp #40).

## 0.3.0

- The in-game menu is sharp with a Display page shader on: it was drawn at the Saturn's own resolution and blown
  up, blurry (satrecomp #39).
- **Arcade monitor**: a CRT of 15 kHz, a TV or an arcade monitor, set on the launcher's Settings tab (CRT output: Off,
  TV or Arcade monitor; CRT screen: Auto, or which screen). The game goes full screen on the CRT in a mode of 240 lines
  at the Saturn's own rate, 2560 x 240 at 59.826 Hz, made by Switchres as the game starts on Windows (CRT Emudriver,
  no modes to install), else a mode the system lists. A 224-line picture sits in its middle and a high-resolution one
  goes on the same lines, so the screen never changes mode for it. Synced to the screen with a frame delay, the menu
  compact; CRT picture in the menu (Display > Arcade monitor) sets the picture's size and place on the CRT. More in
  [docs/PICTURE.md](docs/PICTURE.md#arcade-monitor). Toolkit at satrecomp (crt-simple).
- **An icon**: FV in tall chrome arcade lettering in front of a panel of chain-link fence in a red frame with a yellow top rail (the walls round every arena). On macOS, Windows, Linux and Android, on the game's window and the
  launcher's, beside the name in the launcher's top bar and at the left of the in-game menu's top row.
- **The in-game menu in tabs, and a launcher that shows only what is set before the game starts.** Back, Save state,
  Load state, Slot, Reset game, Quit game and Resume stay in a row at the top; every option is under one of the tabs
  Game, Display, Sound, Online, Training, Modes, Stage, Cheats and Capture (the empty ones are hidden). LB/RB (or Q/E)
  change tab, X (or Delete) puts an option back as the Enhanced preset has it, and an option changed from that is
  marked. The launcher has a Settings tab (Pure or Enhanced, and the window's size; every other option is in the
  in-game menu, and what you change there stays that way), and the game's tile shows the picture it left on
  quitting. Toolkit at satrecomp (menu-tabs).
- Android touch controls: a K+G button beside the others, and a layout editor (Controls page of the menu, Edit touch
  layout): move and resize each button and the stick, set how strong the pad shows, saved on the device. The Controllers
  page's Menu button text says what applies on a phone.
- Which controller is which player: the launcher's Controllers page gives each connected gamepad Automatic, Player 1,
  Player 2 or Not used. On a Steam Deck, set its own controls to Not used and two gamepads plugged into it play each
  other. With nothing chosen, gamepads go to the players in the order they were connected, as before.
- The launcher's Game page has a link to the Discord server under Play: find players for a match, tell us what to fix
  or add, hear about new versions first. In the in-game menu, Reset all options asks "Are you sure?" first.

## 0.2.1

- .chd disc images: the game, the launcher's disc check and picker and the Android app read a
  `.chd` file as well as a `.cue` with its `.bin` files. A `.chd` holds every track in one file, the music's too (an
  `.iso` has only the data track, so no music). libchdr's license is in the download's licenses folder.
- The in-game menu is laid out as in the other recomp ports: Display and Game first, Speed and Mute on the Game
  page (with Cheats, Sound and Pictures under it), and a new **Reset all options** (every option back to the
  Enhanced preset, and full speed). The Armour page is under Training mode now. Speeds from 1/8 to 8x. The mouse works the menu; held arrows repeat;
  the gamepad's Guide button opens it (Back alone no longer does; Start and Back together still do). **P** pauses
  and **O** goes on a frame (F4 and F8 still do), **F12** saves a screenshot.
- Toolkit at satrecomp 0756c55.

## 0.2.0

- Android: an app for ARM64 phones and tablets, Android 9 and later (`FightingVipers-android.apk`). Touch controls beside
  the picture (a stick, the buttons and their pairs, Start and Menu) hide while a gamepad is used; Back opens the
  in-game menu. The disc is chosen with Android's picker, its .cue and all its .bin files at once, and copied into
  the app's folder. Played on a Pixel 9, widescreen and high resolution included (the GPU renderer no longer asks
  for GPU features it doesn't use, which Mali GPUs like the Pixel's lack).
- Honey's clothes: with clothes chosen, the computer's Candy in arcade mode (and team battle) was given them in
  the middle of being set up, and fought as her own model on the other clothes' data: with Aloha's, curled up in a
  ball, jumping about the arena, the camera close up on her. Only a Honey a player chooses wears them now; the
  computer's Candy is as in the original.
- Widescreen, the staff roll after arcade mode: rows of stripes showed at the sides from the sixth stage's scene on.
  The staff roll is drawn for 4:3 (each scene in a frame of its own), so it is shown in 4:3 now, black at the sides.
- The staff roll's song fades out over the winner's picture (Game, Enhanced), instead of going on at full volume
  into the GAME OVER music. The original game's command for the fade fades only CD music, and this song is not.
- Export pictures writes PNG files instead of JPEG: each picture exactly as the Saturn shows it. Pictures exported
  before stay as they were; export again for the PNG files.
- Toolkit at satrecomp 9616b00.

## 0.1.0-beta.5

Pepsiman, Honey's other clothes, the Portrait gallery and most of the exported pictures need the Japanese disc
image (Fighting Vipers (Japan)) beside your American one.

- Export pictures (in-game menu, Game → Pictures): every full-screen picture of the game as a JPEG file, 84 with the Japanese
  disc beside yours (the endings, the Portrait gallery, Pepsiman's, the Japanese versions), to the pictures folder
  in your files; Show pictures folder opens it.
- The winner's close-up after a fight: the winner was drawn mostly off the bottom of the screen. The game draws
  that shot in double interlace (twice the lines), which the GPU renderer drew at twice its height; it is drawn
  at its height now, as the software renderer and the Saturn draw it.
- Pepsiman, the Japanese release's extra fighter (Game, Enhanced): keep your Japanese disc image (Fighting Vipers
  (Japan)) in the same folder as the American one, or a folder in it, and the game takes his files from it; the
  launcher says under your disc whether it found it. He is unlocked as in Japan, or by Unlock everything; on the
  character select, left of Kumachan, left of Grace.
- Honey's clothes (Game): the Japanese release's other four (Pink, White ribbon, Uniform, Aloha with its
  ukulele attack), from the same disc, in arcade, versus, team battle and training.
- Portrait in Options Plus (Game, Enhanced): the Japanese release's picture viewer, the characters' pictures and
  a gallery of 22 more from the same disc; with Pepsiman unlocked, Options Plus's PEPSIMAN RESET row too.
- Unlock everything now shows Options Plus on the title's menu, as it said it did (the menu shows it only after
  arcade mode is finished, which the cheat did not count).
- The in-game menu as in the other ports: training mode's aids under Alternative modes → Training mode, the
  dummy's choices on a Dummy page under it, and Reset game at the bottom (the game starts again as when switched
  on; your saves are kept).
- The credits after the last arcade match no longer stop on their STAFF title: the game asks every frame after the
  file being streamed and took the "complete" the credits were waiting for. A background queue of files that
  loaded slowly in ordinary play for the same reason now loads at once.
- Widescreen: the training character select (its top row of faces cut apart, a purple bar showing through), the
  training's SELECT CPU TYPE and its display at the top were cut apart by the fight's gauge layout; that layout
  is now used in fights only, and not in training.
- Save states made by earlier versions can no longer be loaded (the toolkit's save states now keep the music's place).
- Toolkit at satrecomp 67a5fd4.

## 0.1.0-beta.4

- Sound effects in fights: fights had only the music and the round calls. The round's start hands the sound
  driver a request and waits for it to be taken; that code runs from the rewritten round code, where no time
  passed for the driver, so the game decided the driver was dead and turned effects off. The sound side now
  keeps up during such calls, and reads of the sound chip take as long as on the hardware. Toolkit at
  satrecomp 2086530.
- The training mode's input display no longer shows the stick at rest (5) as a line.

## 0.1.0-beta.3

- Unlock everything (Cheats): Mahler, B.M., Kumachan, Options Plus, Big Heads and the wall display, without
  playing for them. The game is shown its save with them unlocked; the save kept is your own (matches played
  still count), so with it off the game has what you have unlocked. From the next start or reset. Toolkit at
  satrecomp a7b9c65 (save unlocks).
- Toolkit at satrecomp a7b9c65: the file library's Fread is the game's own again, reading through the CD drive
  (the toolkit's replacement read at once; in Fighters Megamix that stopped a fight's sound effects). The
  opening movie reads through the drive too. The widescreen cage limit is the toolkit's shared one now, with
  a wider margin. Known: a fight's sound effects are still missing (the music plays); the cause is in how the
  port loads files, not in the sound chip, and is being looked for.
- README: a short section per feature, with training mode, the picture and the launcher in docs/TRAINING.md,
  docs/PICTURE.md and docs/LAUNCHER.md.
- Toolkit at satrecomp 7b57029, from the Fighters Megamix movie fix: the CD drive goes on reading when
  sectors are taken out of a full buffer, and a CPU's loop that the other CPU overwrites keeps running from
  its cache. Fighting Vipers plays the same, state hash for hash.

## 0.1.0-beta.2

The first release from the public repository.

- Toolkit at satrecomp a29937a: the file, CD music and controller routines are the toolkit's shared ones
  (`satrecomp/runtime/shared_lifts.h`, also used by Fighters Megamix); the game plays the same, state hash
  for hash. The CD drive gives data sectors, cache purges leave memory alone, the SCU offers a higher
  interrupt over a lower one not yet taken. The audit passes again (librashader's header and its pinned
  shaders commit).
- A free camera (the Display page): the fight seen from wherever you turn it, round the two fighters, with a
  gamepad's right stick or I, J, K and L, nearer or farther with U and O. The game plays exactly the same.
- The Display page: Scaling (sharp, whole pixels, smooth), Picture shape (4:3, square pixels, fill), Window size,
  and Shader: CRT, CRT Lottes, CRT Royale, CRT Guest, CRT Light, scanlines (light, strong, OSSC, dark), xBRZ,
  ScaleFX or your own RetroArch preset, drawn by librashader at the Saturn's own resolution.
- Combined buttons on the Controllers page: punch + kick, guard + punch, guard + kick, guard + punch + kick.
- The launcher updates itself: it checks this repository's releases when it opens (the Updates card on
  its first page has the switch and Check now) and installs a newer version in place, keeping your
  settings and saves. It can find them once the repository is public. Its version is shown under its name.
- A download for Linux ARM64 (aarch64): `FightingVipers-linux-arm64.tar.gz`.
- Portable mode: an empty `portable.txt` beside the launcher (on macOS, beside the app) keeps your
  settings, saves and save states in a `user` folder there instead of your user folder. The launcher's
  first page says where they are, with Show to open the folder.
- The launcher: Play at the top of the first page; it fits a small window or large text; it is dark
  unless the system says light (so dark in Steam's Gaming Mode).
- The launcher no longer takes `.chd`, `.ccd` or `.mds` images, which the port cannot read.
- Toolkit at satrecomp 3490121 (recomp-common 28503a2).
- Run-ahead: off, 1 or 2 frames (the menu's Game page, or the launcher). What you press is seen a
  frame or two sooner; the game runs exactly as without it.
- The training aids work in the game's own TRAINING MODE, and stay off in the other modes (the menu
  and the settings keep what you chose). In the training mode they now also work at all: its fight
  is a state of its own, and its gauges take no damage (what a hit is worth is shown all the same).
- The dummy at random: its way up when knocked down, what it does as it gets up, and whether it
  struggles out of a throw; and "Dummy answers now and then", its counter and wake-up one time in two.
- Move log: every move done, a line of `frame_data.csv` beside the settings.
- Widescreen can be switched in the menu while playing (Display page); the launcher's switch follows
  it, and the window takes the picture's shape.

## 0.1.0-beta.1

The first public version.

- Fighting Vipers (USA) runs from your own disc image, with no Saturn BIOS: the game's SH-2 code
  translated to C++ ahead of time, on the port's own video renderer, sound chip and machine.
- A launcher: your disc image, features (Pure, Enhanced or your own choice), keys and gamepad
  buttons for each player.
- High resolution and 16:9 widescreen.
- A menu while playing: save states, the features' pages, speed, a reset point.
- Training: input display, damage and frame data readouts, the hit overlay, armour options, a dummy
  that guards, punches back, jumps or replays a recording, and how it gets up.
- Cheats: no damage, one-hit knockouts, infinite time, quick rounds.
- Builds for macOS (Apple silicon and Intel), Linux x86_64 (SteamOS) and Windows x64.
- The launcher can be used with a gamepad alone, or with the arrow keys and Space or Enter: a ring
  shows what is chosen, A presses it, B goes back, the shoulder buttons change the page. With a
  gamepad, Choose opens a list of folders and files in the launcher's own window.
- In the in-game menu Space, Enter and a gamepad's A choose and Backspace and B go back, whatever
  the game's buttons are set to.
- Sound can be switched off: a "Muted" switch in the launcher (off unless switched on) and a
  "Sound" row in the in-game menu.
- The `satrecomp` toolkit has a [repository of its own](https://github.com/tmcleroy/satrecomp); `satrecomp/` here is a copy of it, made by
  `satrecomp/tools/sync-toolkit.sh` and checked by `make check-toolkit` (part of `make check`,
  `make check-rewrites` and CI). `make SR=../satrecomp` builds the game against a clone of the
  toolkit, to `build/fighting_vipers-dev`.
