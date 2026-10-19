/*
*	AirStrike 3D: the title's description (supported versions by their archives' SHA-1) on the AirStrike module.
*/

#include "airstrike/game/AirStrikeGame.h"
#include "hanatoka/app/Main.h"


namespace
{
	hanatoka::airstrike::AirStrikeTitle makeTitle()
	{
		hanatoka::airstrike::AirStrikeTitle title;
		title.mInfo.mName = "AirStrike 3D";
		title.mInfo.mOrganization = "Hanatoka";
		title.mInfo.mFolderName = "airstrike3d";
		title.mInfo.mVersion = "0.1.0";
		title.mEngine = hanatoka::airstrike::EngineVersion::AirStrike3D;
		title.mLogoImage = "";
		title.mVersions.push_back({ "1.70 (with the patch archives pak3, pak4)", {
			{ "data/pak0.apk", "7dccc419306cf4ba2a5864f7d439399b013781cc" },
			{ "data/pak1.apk", "b14737d501e32d78c23571bb77a79d39591fd3f0" },
			{ "data/pak2.apk", "1f79bb6d47b8a81abce492a868207b90c20538e7" },
			{ "data/pak3.apk", "4e196bbad8c24737cad89b13f9a78560d3eb6b89" },
			{ "data/pak4.apk", "d8652c67440fbd35f4bae8f17035d04afff22d54" } } });
		title.mVersions.push_back({ "1.70", {
			{ "data/pak0.apk", "7dccc419306cf4ba2a5864f7d439399b013781cc" },
			{ "data/pak1.apk", "b14737d501e32d78c23571bb77a79d39591fd3f0" },
			{ "data/pak2.apk", "1f79bb6d47b8a81abce492a868207b90c20538e7" } } });
		return title;
	}
}


int main(int argc, char* argv[])
{
	hanatoka::airstrike::AirStrikeGame game(makeTitle());
	return hanatoka::app::run(argc, argv, game);
}
