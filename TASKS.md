# AirStrike 3D on Hanatoka Engine — tasks

Milestones of this game; the engine's (the AirStrike module, the core) are in the engine's TASKS.md
(`hanatoka/TASKS.md`), whose H4 – H7 these follow. This game comes third (after AirStrike 3D II and Gulf Thunder).

Supported: 1.70 (`pak0` … `pak2`), and 1.70 with the patch archives `pak3` / `pak4` (30 files differ, enemy AI among them); 24 levels.

## G0 — Repo (2026-10-19)
- [x] The repo: CMake on the engine (`hanatoka` submodule), the title's description, its supported versions by their
      archives' SHA-1, README, CLAUDE.md, MIT license (aidisumairu)
- [x] The first start: the game folder chosen, identified, mounted; a stand-in picture (engine H2)

## G1 — First playable level (engine H4)
- [ ] The level runs as the original: entities, scripts, the player's helicopter, weapons, enemies, collision, scoring
- [ ] Drawn and heard as the original: terrain, models, effects, HUD, sound effects, music
- [ ] Checked against the original in Windows Sandbox (input recordings, state captures, screenshots)

## G2 — The whole game (engine H5)
- [ ] Every level, the bosses, the menus as the original draws them, the saves and high scores (`game.bin`)
      (2026-10-25: the menus on, in AirStrike 3D's look: the main menu with its banner, the quit confirmation, the
      pause menu; the progress' defaults, the helicopters and levels)
- [ ] Its differences from the other two games (as data or in this repo)

## G3 — Enhancements (engine H6; each off by default, in the game's own options menus)
- [ ] Widescreen without a stretched UI, the display's resolution, higher frame rates, gamepads and rebinding

## G4 — Releases (engine H7)
- [ ] Packages for Windows, then Linux and Android; the player points them at their installed copy

## Notes
- The older engine branch: OpenGL 1.x instead of Direct3D 8, fewer features; packed structures (the entity is 0x1e3 bytes; script field numbers as the sequels'), 85 built-ins (engine docs/game/entities.md, docs/formats/rcsl.md)
- Reference executable: the unmodified January 2007 build (`AirStrike3D.orig.exe`); the October build is the one run in Windows Sandbox (the January one crashes there: the log's extension-string overrun)
- Its differences from the sequels as the engine module finds them: the level parser's `water`, the terrain's normals and lighting, the tile coordinates
