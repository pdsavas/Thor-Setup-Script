"""Writes obtainium/thor-setup-apps.json, the Obtainium import list.

Run it after changing an entry:  python obtainium/make_list.py
Each entry: package ID, name, author, source page, Obtainium settings, source
override. Settings left out get Obtainium's defaults when the list is imported.
"""
import json, pathlib
GH = "https://github.com/"
apps = [
  # id, name, author, url, settings, overrideSource
  ("com.iisulauncher", "iiSU", "iisu-network", GH + "iisu-network/iiSU",
   {"versionDetection": False}, None),
  ("com.retroarch.aarch64", "RetroArch", "libretro", "https://buildbot.libretro.com/stable/",
   {"intermediateLink": [{"customLinkFilterRegex": r"/stable/\d+\.\d+\.\d+/$"},
                         {"customLinkFilterRegex": r"/android/$"}],
    "apkFilterRegEx": r"/RetroArch_aarch64\.apk$",
    "versionExtractionRegEx": r"/stable/(\d+\.\d+\.\d+)/", "matchGroupToUse": "$1_GIT"}, None),
  ("org.ppsspp.ppsspp", "PPSSPP", "hrydgard", "https://www.ppsspp.org/download/",
   {"apkFilterRegEx": r"/files/[0-9_]+/ppsspp\.apk$",
    "versionExtractionRegEx": r"/files/(\d+)_(\d+)(?:_(\d+))?/", "matchGroupToUse": "$1.$2.$3"}, None),
  ("org.azahar_emu.azahar", "Azahar", "azahar-emu", GH + "azahar-emu/azahar",
   {"apkFilterRegEx": r"-vanilla-.*\.apk$", "versionExtractionRegEx": r"^(.+)$", "matchGroupToUse": "$1-vanilla"}, None),
  ("com.armsx2", "ARMSX2", "ARMSX2", GH + "ARMSX2/ARMSX2",
   {"apkFilterRegEx": r"-a13-armv8\.2-sdk33\.apk$"}, None),
  ("com.armsx3", "ARMSX3", "ARMSX2", GH + "ARMSX2/ARMSX3",
   {"apkFilterRegEx": r"-a13-armv8\.2-sdk33\.apk$"}, None),
  ("dev.eden.eden_emulator", "Eden", "eden-emu", "https://git.eden-emu.dev/eden-emu/eden",
   {"apkFilterRegEx": r"-standard\.apk$", "versionDetection": False}, "Codeberg"),
  # Tags look like v0.2.2.1-1; the app itself reports 0.2.2.1.
  ("dev.nxnative.android.peanuts", "Peanuts Native", "igawa6", GH + "igawa6/peanuts-native",
   {"versionExtractionRegEx": r"\d+(\.\d+)+", "matchGroupToUse": "0"}, None),
  ("com.rfandango.haku_x", "hakuX", "rfandango", GH + "rfandango/hakuX", {}, None),
  ("xendroid.compose.fork", "Xendroid+", "phforner0", GH + "phforner0/Xendroid-Plus",
   {"releaseTitleAsVersion": True, "versionExtractionRegEx": r"\d+(\.\d+)+", "matchGroupToUse": "0"}, None),
  ("com.droiddeck.launcher", "DroidDeck", "Droid-Deck", GH + "Droid-Deck/DroidDeck",
   {"apkFilterRegEx": r"^DroidDeck-[0-9.]+\.apk$"}, None),
  ("dev.imranr.obtainium", "Obtainium", "ImranR98", GH + "ImranR98/Obtainium",
   {"apkFilterRegEx": r"^app-arm64-v8a-release\.apk$"}, None),
  ("me.timschneeberger.rootlessjamesdsp", "JamesDSP", "timschneeb",
   "https://f-droid.org/packages/me.timschneeberger.rootlessjamesdsp/", {}, None),
]
out = []
for id_, name, author, url, settings, override in apps:
    e = {"id": id_, "url": url, "author": author, "name": name,
         "installedVersion": None, "latestVersion": "unknown",
         "additionalSettings": json.dumps(settings), "categories": ["Thor Setup"]}
    if override:
        e["overrideSource"] = override
    out.append(e)
OUT = pathlib.Path(__file__).with_name("thor-setup-apps.json")
with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    json.dump({"apps": out}, f, indent=2); f.write("\n")
print(f"{len(out)} apps written to {OUT}")
