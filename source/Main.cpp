/*
*	AirStrike 3D: the title's description (supported versions by their archives' SHA-1; their data files,
*	files-*.inc, set up a zip in any layout) on the AirStrike module.
*/

#include "airstrike/game/AirStrikeGame.h"
#include "hanatoka/app/Main.h"

#include <string>


namespace hanatoka::embedded
{
	std::vector<std::span<const uint8_t>> touchArt();		// source/airstrike_touch_ui/svg (hanatoka_embed_touch_art)
}

namespace
{
	hanatoka::airstrike::AirStrikeTitle makeTitle()
	{
		hanatoka::airstrike::AirStrikeTitle title;
		title.mInfo.mName = "AirStrike 3D";
		title.mInfo.mOrganization = "Hanatoka";
		title.mInfo.mFolderName = "airstrike3d";
		title.mInfo.mVersion = "1.0.0";
		title.mEngine = hanatoka::airstrike::EngineVersion::AirStrike3D;
		title.mLogoImage = "";
		// Its own menus (docs/game/menus.md "AirStrike 3D's menus": the main, quit, pause, start-game, Mission Complete and
		// Game Over menus so far) and the progress' defaults (game.bin's tables in the executable, 32-byte names and an open flag: the
		// helicopters 0x456660, the levels 0x456840)
		title.mMenus = true;
		title.mMenuLook = hanatoka::airstrike::MenuLook::AirStrike3D;
		// The executable its game's end text is read from (0x424520's lines): the October 2007 build with the startup fix
		title.mExecutable = { "AirStrike3D.exe", "2c9da0a69cf0000ed22b75b04c4e47151030a320", 708608 };
		title.mProgress.mHelicopters = { { "p_apache", true }, { "p_comanche", true }, { "p_apache_white", false },
			{ "p_apache_impala", false }, { "p_comanche_white", false }, { "p_comanche_lava", false }, { "p_apache_blue", false },
			{ "p_comanche_sand", false }, { "p_comanche_blue", false }, { "p_comanche_green", false } };
		for (int level = 1; level <= 20; ++level)
			title.mProgress.mLevels.push_back({ "mission" + std::to_string(level), level <= 2 });
		title.mVersions.push_back({ "1.70 (with the patch archives pak3, pak4)", {
			{ "data/pak0.apk", "7dccc419306cf4ba2a5864f7d439399b013781cc" },
			{ "data/pak1.apk", "b14737d501e32d78c23571bb77a79d39591fd3f0" },
			{ "data/pak2.apk", "1f79bb6d47b8a81abce492a868207b90c20538e7" },
			{ "data/pak3.apk", "4e196bbad8c24737cad89b13f9a78560d3eb6b89" },
			{ "data/pak4.apk", "d8652c67440fbd35f4bae8f17035d04afff22d54" } }, {
#include "files-1.70-patch.inc"
			} });
		title.mVersions.push_back({ "1.70", {
			{ "data/pak0.apk", "7dccc419306cf4ba2a5864f7d439399b013781cc" },
			{ "data/pak1.apk", "b14737d501e32d78c23571bb77a79d39591fd3f0" },
			{ "data/pak2.apk", "1f79bb6d47b8a81abce492a868207b90c20538e7" } }, {
#include "files-1.70.inc"
			} });
		title.mTouchArt = hanatoka::embedded::touchArt();
		return title;
	}
}


int main(int argc, char* argv[])
{
	hanatoka::airstrike::AirStrikeGame game(makeTitle());
	return hanatoka::app::run(argc, argv, game);
}
