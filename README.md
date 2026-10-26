# AirStrike 3D on Hanatoka Engine

**Powered by [Hanatoka Engine](https://github.com/aidisumairu/hanatoka-engine)**

A native rebuild of DivoGames' **AirStrike 3D** on [Hanatoka Engine](https://github.com/aidisumairu/hanatoka-engine),
from the reverse engineering of the original. **Nothing of the game is in this repo**: you need your own copy of the
full version.

## The game

AirStrike 3D is a top-down helicopter shoot 'em up by DivoGames (2002–2004), re-released by GameTonic in 2010 as
v1.70. It is the first of three games on one engine, and its older branch: OpenGL 1.x where the sequels use Direct3D 8.

Supported (identified by the SHA-1 of the data archives): **1.70** (`pak0` … `pak2`), and **1.70 with the patch
archives** `pak3` / `pak4`. The setup also needs the executable `AirStrike3D.exe` from the **October 2007 build**
(SHA-1 `2c9da0a6…`, the GameTonic rebuild), whose texts (the information pages, the game's end) are read from it. The
January 2007 build isn't accepted yet.

## Where it stands (2026-10-25)

Played on the engine's AirStrike module: the levels, its own HUD (`mainbar.tga`, the Mouse Control cursor), its
menus in its own look (the main menu with the 3D banner, start game with the helicopter grid, Options with Configure
Controls in the sequels' three tabs, top scores, the name entry, information and credits, pause, Mission Complete,
Game Over, the game's end) and its loading picture. Input: Mouse Control, the keyboard, gamepads (8 directions as its
script takes them; Analog Movement as an option). Still to come: checks against the original, widescreen,
packages. The engine's [TASKS.md](https://github.com/aidisumairu/hanatoka-engine/blob/main/TASKS.md) and this repo's
TASKS.md have the milestones.

## Build and run

Hanatoka Engine is a git submodule (`hanatoka/`), which has libhanahanu as its own submodule. After cloning, run
`git submodule update --init --recursive`. Without it, the sibling checkout `../hanatoka-engine` is used.

    cmake --preset msvc
    cmake --build --preset msvc-debug
    build/msvc/bin/Debug/airstrike3d.exe

The player package, a zip in `build/msvc/package/` (the executable, the Direct3D 12 runtime in `D3D12\`, LICENSE.txt
and THIRD_PARTY_NOTICES.txt; nothing of the game):

    cmake --build --preset msvc-release
    cpack --config build/msvc/CPackConfig.cmake -C Release

On Linux (CMake 4.2+, with `appimagetool` and `patchelf` on the PATH) the same makes an AppImage in
`build/linux/package/`:

    cmake --preset linux && cmake --build --preset linux-release
    cpack --config build/linux/CPackConfig.cmake -C Release

**The first start** asks for your game: the folder it is installed in, or a zip of that folder (or drop either on the
window). Hanatoka checks the version and copies the game's `data` folder into its own user folder
(`%APPDATA%\Hanatoka\airstrike3d`, or `user\` next to the executable with `-portable`), then plays from that copy.
Later starts play straight away. Options: `-setup=<folder or zip>` sets the data up again, `-dev` opens the developer
mode.

## Credits

This rebuild is by **aidisumairu**. **AirStrike 3D** is by **DivoGames** (programming: Anton Petrov; art and level
design: Dmitry Zakharov; sound effects: Konstantin Elgazin; music: Alexander Matchugovsky, as the game's credits list
them); the 1.70 release by GameTonic. The game, its name and its data belong to their owners. This project is not
affiliated with or endorsed by them, and contains none of their files.

Third-party code comes with the engine: SDL3 (zlib license), Dear ImGui (MIT), libopenmpt (BSD-3-Clause, with minimp3
and stb_vorbis), zlib (zlib license), the Vulkan headers
(Apache-2.0 or MIT), VulkanMemoryAllocator and D3D12MemoryAllocator (MIT), the DirectX 12 Agility SDK (Microsoft's
license), and libhanahanu (MIT). Versions and links:
[the engine's README](https://github.com/aidisumairu/hanatoka-engine#credits).

## License

MIT, by aidisumairu ([LICENSE](LICENSE)).
