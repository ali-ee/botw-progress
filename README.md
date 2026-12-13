# BotW Progress Map

[![Sponsor](https://img.shields.io/badge/Sponsor-%E2%9D%A4-db61a2?logo=githubsponsors&logoColor=white)](https://github.com/sponsors/phatnguyen-v1)

![The map around Kakariko: what's still missing, with a shrine's name and trial](docs/screenshots/map.webp)

A companion app for [Savage Wind Recomp](https://github.com/Revivedx/SavageWindRecomp), the native PC port of
*Breath of the Wild*. It reads your save and shows what you have and haven't found on the map of Hyrule: Korok
seeds, shrines (including ones you found but haven't finished), Sheikah Towers, Divine Beasts, Great Fairies,
locations, Hinoxes, Taluses, Moldugas, Lynels, armor chests and every other treasure chest (with what's inside).
A yellow arrow marks where Link was when the game last saved; the **Link** button jumps there.

The **Quests** tab lists the 152 adventure-log quests (Main Quests, Side Quests, Shrine Quests, with the DLC's) with
their status (in progress, not started, not available yet, done), the quest giver and region, and the adventure log
text of the step you're on. "Show on map" jumps to where the quest wants you to go, and active quest targets can be
shown on the map (gold). "Where to start quests" puts a blue **!** where the quest giver stands. **Hidden quest
goals** (off by default: spoilers) puts a violet **?** where a quest really wants you to go when it only pins the
person to report to, like the treasure in *Misko, the Great Bandit*: the spot where the game marks that step as done.

The **Outfits** tab lists all 107 armor pieces with their pictures, set by set: which ones you've found, the upgrade level (★) you
have, and how to get the rest: the shopkeeper and town that sell it (and the price), the treasure chest or shrine it's
in, or the quest or amiibo that gives it. "Show on map" marks the shop or chest. For upgrades it shows what each
Great Fairy level takes, with how many of each material you carry. Shops, chests and upgrade materials come from
your own game files; quest and amiibo rewards from a short hand-written list.

![Outfits tab: every armor piece with its picture, where to buy it and what upgrading takes](docs/screenshots/outfits.webp)

| Quests tab | The whole map |
|---|---|
| ![Quests tab: what's left to do, with the quest giver](docs/screenshots/quests.webp) | ![Zoomed out: everything still missing in Hyrule](docs/screenshots/overview.webp) |

**Spoiler-free mode** (checkbox at the top of the legend) shows everything you haven't found yet as a plain **?**:
no type, name or chest contents, all under one "Undiscovered" filter. A **?** never matches a search.

![Spoiler-free mode: everything not found yet is a ?](docs/screenshots/spoiler_free.webp)

**Korok hints:** each Korok's popup says what its puzzle is (lift a rock, complete the rock circle, race to the
goal, dive into the lily pads, follow the flower trail, and so on) for 889 of the 900 seeds, worked out from the
game's placement data. Races, flower trails and the loop a moving light flies draw their path on the map. **Place names** show as you zoom in
(towns and Divine Beasts first, then stables, towers and shrines, then smaller places), with the game map's own names
for regions, lakes, mountains and forests; they hide where they would overlap, and can be turned off in the legend.
Where markers sit on top of each other (a chest on a Korok's rock, a quest next to a shrine), a click opens one list
of all of them.

Also on the map: the **Captured Memories** (each spot with its album photo and whether you've recalled it; the
last one shows once the twelve are done, as in the game), the 10 **Zora Stone Monuments** (read or not), the
**Ancient Tech Labs**, the **Stables**, **Malanya**, the Horse God who brings back a horse that died, and the
**Dragons**: Farosh, Dinraal and Naydra where each rises, the routes they fly and the parts they drop. Under
*Services*: the **Goddess Statues** and **cooking pots**. Popups say how a chest is hidden (buried, behind a cracked
wall, frozen in ice, in an enemy camp...), what keeps a shrine hidden or sealed (which quest, ice), and which weapons
hang on a Hinox's necklace, all worked out from the game files.

**Mini map:** in the app window, the mini map button (bottom right of the map, next to the phone button) turns the
window into a small map that stays on top of the game (bottom right of the screen, 360×360; move and resize it, and
it keeps its place). With the live position on it follows Link. ⤢ or Esc goes back to the
full window.

It re-reads the save every few seconds, so the map updates on its own whenever the game saves. It only ever
reads your game and save files; it never writes to them. When a new version is out, a notice links to it
(⚙ → *Updates* turns the check off).

It's the sister app of [TotK Progress Map](https://github.com/phatnguyen-v1/totk-progress) and works the same way.

## Get started

You need Savage Wind set up with your game files (game version 1.9.0, with or without the DLC). The app builds
its map, collectibles and quests from those files.

1. Download `BotWProgressMap.exe` from [Releases](../../releases/latest), put it anywhere and double-click it
   (Windows may say the app is unrecognized: *More info* → *Run anyway*; the exe isn't code-signed). On Linux
   (also a Steam Deck in Desktop Mode): `BotWProgressMap-linux-x86_64`, `chmod +x` it and run it; the map opens in
   your browser. Or run it from source, see below.
2. The setup page opens. Pick your Savage Wind folder: the one with `savagewind.exe`, or its data folder (the one
   with `extracted` and `save`, e.g. the `SAVAGEWIND_DATA_ROOT` you set). The app looks on your drives and usually
   finds it; otherwise click **Browse…**.
3. Click **Set up**. It draws the map and finds every shrine, Korok, tower, boss, chest and quest in your own game
   files (a minute or two: most of it is drawing the map at the game's full detail, on all your CPU cores). Then
   the map opens with your progress.

**⚙** at the top of the panel changes the game folder, the language, and has *Open in browser* and the phone view.
Close the window to stop the app; opening the exe again while it runs brings the window to the front. Settings and the
data built from your game files are kept in `%LOCALAPPDATA%\BotWProgressMap` (Linux: `~/.local/share/BotWProgressMap`);
delete that folder to reset.

**Portable mode:** to keep everything next to the exe instead (on a USB stick, say), create an empty file named
`portable.txt` next to `BotWProgressMap.exe` (Linux: next to the binary). Settings, the built map data, the log and
the window's browser data then live in that folder, and **⚙** shows the folder with *(portable)*. To keep what you
already have, copy the contents of `%LOCALAPPDATA%\BotWProgressMap` into that folder first. If the folder can't be
written to (e.g. inside `Program Files`), the app ignores `portable.txt` and uses the normal folder (`app.log` says
why).

**On your phone:** click the phone button at the bottom right of the map, *Turn on*, and scan the QR code. Only
phones and tablets on the **same Wi-Fi or network** as your PC can open it. They get the same map, read-only.

**Live position:** the map normally shows where Link was at the last save. Start Savage Wind with **▶ Play** (at the
top of the map, or **⚙** → *Live position*) and the arrow follows Link while you play, turned the way the camera
looks. The app starts the game with the environment variable `SAVAGEWIND_CONTROL=7777` for that run only: nothing in
the game or its folder changes, and closing the map leaves the game running. It starts `savagewind.exe` from the game
folder; if that isn't where the exe is (a separate data folder, or a build that needs its own launcher), pick
`savagewind.exe` or the `.cmd` you start it with in *Choose game…*. The page never tells the app which file to start;
only that file window does.

Starting the game yourself works too, with the same variable. On Windows, put a file like `savagewind-live.cmd` next
to `savagewind.exe`:

```bat
@echo off
set "SAVAGEWIND_CONTROL=7777"
start "" "%~dp0savagewind.exe"
```

and start the game with it (on Linux: `SAVAGEWIND_CONTROL=7777 ./Savage_Wind-<version>.AppImage`, or pick the
AppImage in *Choose game…* and use ▶ Play). The game then listens on `127.0.0.1`
only, and the app asks it `pos` four times a second while the map is open. The only other command it sends is
`goto`, when you press *Teleport* (below). That port also unlocks Savage Wind's developer commands for any program on
this PC, so only start the game this way when you want the live map. Switch following off in **⚙** → *Live position*. Another
port: `"savagewind_control_port": 7778` in the app's `config.json`.

**Target:** *Set as target* in any place's popup, or a right-click anywhere on the map, marks a spot. A dashed line
from Link and an arrow at the bottom of the map (over the game in the mini map too) show the way, how far it is and
how much higher or lower. While the game is live the arrow turns with the camera, so straight up is straight ahead;
it clears itself when Link gets there. ✕ clears it.

**Teleport:** while the game is live on this PC, a place's popup also has *Teleport here* (and *Teleport to the start*
for a Korok race or flower trail). The app sends Savage Wind's `goto`, which puts Link just above the spot once the
ground there has loaded. Stand still first: not while riding, in a cutscene or on a loading screen. Phones and other
devices never get the buttons, and the app refuses them anyway.

The map starts with Koroks, shrines, towers, Divine Beasts, Great Fairies and armor chests; turn on more in the
legend. Your choices (legend, filters, tab) are kept by the app.

Place, item and quest names and quest texts come from your game files, in the language Savage Wind is set to
(`text_language` in its `savagewind.ini`); pick another of the game's languages in **⚙** → *Language*. The app's
own interface is in English for now.

## Run from source

Needs Python 3.10+. Double-click `start.bat` (Linux: `sh start.sh`), or:

```
pip install -r requirements.txt   # texture2ddecoder and Pillow, to draw the map from the game's textures
python server.py                  # opens the app window (or http://localhost:8788/) and walks you through setup
```

Options: `--save-dir DIR` reads saves from another folder (one with `<slot>/game_data.sav`), `--port`, `--browser`,
`--no-browser`. `BOTW_DIR` points the folder search at your Savage Wind data folder.

Building a single-file app: `build_exe.bat` (Windows) or `sh build_linux.sh` (Linux).

**Releases** are made by [semantic-release](https://github.com/semantic-release/semantic-release) from the commit
messages, so write them as [Conventional Commits](https://www.conventionalcommits.org/): `feat: …` is a new minor
version, `fix: …` or `perf: …` a patch, `feat!: …` or a `BREAKING CHANGE:` footer a major one; `docs:`, `chore:`,
`ci:`, `refactor:`, `test:` and `build:` release nothing. On every push to `main`, `.github/workflows/release.yml`
works out the next version, builds both apps with it (`tools/set_version.py` writes it into `paths.py`), then tags
`v<version>` and publishes the GitHub release: the commits' changes, plus downloads and docs from
`tools/release_notes.py`. Don't tag by hand. `VERSION` in `paths.py` is only set in the build; the one committed
(0.4.1) is what running from source shows.

## How it works

| What | From the game files | Done when (save flag, CRC32 of the name in `game_data.sav`) |
|---|---|---|
| Map | `UI/MapTex/MainField/MapTex{,1,2}_<col>-<row>.sbmaptex` (Yaz0 BFRES, BC1; 3000, 840 and 300 px) | |
| Shrines | `Map/MainField/Static.smubin` `LocationMarker` `Icon: Dungeon` | `Clear_DungeonNNN`; found: `Location_DungeonNNN` |
| Sheikah Towers | `LocationMarker` `Icon: Tower` (`TowerNN`) | `MapTower_NN` |
| Divine Beasts | `LocationMarker` `Icon: Remains*` | `Clear_Remains<Name>` |
| Locations | `LocationMarker` / `LocationPointer` with a `Location_*` save flag | that flag |
| Korok seeds | `Static.smubin` `KorokLocation`; the puzzle type from the actors linked to the hidden Korok (see `docs/PROGRESS.md`) | its `Flag` (`MainField_Npc_HiddenKorok*_<id>`) |
| Great Fairies | placed `Npc_DressFairy_0N` | `RevivalGreatFairy<N+1>` |
| Hinox, Talus, Molduga | placed `Enemy_Giant*`, `Enemy_Golem*`, `Enemy_Sandworm*` | `MainField_IsDefeat_<actor>_<id>` |
| Chests | placed `TBox_*`, contents from `DropActor` | `MainField_<actor>_<id>` |
| Dragons | placed `Enemy_Dragon_<kind>`, routes from the rails named `Dragon_<kind>_*`, parts from the drop tables its `AIProgram` names in `DropTable/Enemy_Dragon.bdrop` | not tracked |
| Quests | `Quest/QuestProduct.sbquestpack` (in `TitleBG.pack`), texts `QuestMsg/QL_<quest>.msbt` | each step's `NextFlag` |

Placed actors are read from the 80 map sections (`Map/MainField/<A-J>-<1-8>_{Static,Dynamic}.smubin`, the DLC's
copies first). Lynels come back after every Blood Moon, so they're shown but not tracked.

## Thanks

To mfnman1987 on Reddit for pointing out Savage Wind's `SAVAGEWIND_CONTROL` port, which the live position is built on.
Their own live map prototype is at [botw-live-map](https://github.com/thomashodgkinson1987/botw-live-map).

To the forks [Hyrule Compass](https://github.com/Talha-Gencan/Hyrule-Compass) and
[ali-ee/botw-progress](https://github.com/ali-ee/botw-progress), where the target arrow, teleport, region names,
Captured Memories, chest and shrine hints and more first appeared.
