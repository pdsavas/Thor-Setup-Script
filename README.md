# Thor Setup Script

A setup helper for the **AYN Thor** and other Android gaming handhelds that runs on your PC. Plug
the handheld in over USB and use a menu (modelled on [KIAUH](https://github.com/dw-0/kiauh)) to:

- install, update and remove emulators and a few helper apps
- copy your games and BIOS files to the SD card
- apply emulator settings tuned for your handheld's chip and screen
- set the **iiSU** frontend as the home screen

It started as an automation of the TechDweeb "How to set up an Android handheld" guide, was written
for the AYN Thor Pro, and since 5.0 adapts to other handhelds. See
[Which handhelds work](#which-handhelds-work). It was built with the help of Claude, Anthropic's AI
assistant (see [Credits](#credits)).

> **Why not an APK?** Android won't let an ordinary app silently install or remove other apps, or
> edit their settings files. A PC connected with USB debugging (ADB) can, so a PC script can
> automate far more.

## Which handhelds work

Any gaming handheld that runs **64-bit Android** should work. Handhelds that run Linux or Windows
(such as the Steam Deck, or Anbernic's Linux models) don't.

There's no list of supported models. When you plug a handheld in, the script reads its processor,
graphics chip, memory, Android version and screens, and then:

- **picks the right download** of ARMSX2, ARMSX3 and Eden for that processor and Android version
- **skips apps that can't run**, and asks first about apps that would probably be too slow
- **sets Dolphin's resolution** from 1x to 3x, and only uses widescreen settings on a widescreen display
- **sets RetroArch's D-pad hotkeys** to match how the handheld reports its D-pad
- **makes the Obtainium list and the checklist** to suit, including one-screen or two-screen tips

What to expect, based on each app's own requirements:

| Graphics chip | Handhelds with this kind of chip | Installs without asking |
|---|---|---|
| Snapdragon 8 Gen 2 or newer | AYN Thor (Base, Pro, Max), Odin 2, Odin 3, Retroid Pocket 6, AYANEO Pocket DS | Everything |
| Snapdragon 865 | AYN Thor Lite, Retroid Pocket 5, Mangmi Pocket Max | Everything except PS3, Xbox 360 and DroidDeck |
| Dimensity 8300 | Anbernic RG 477M, RG 557 | Everything except the apps made for Snapdragon (Peanuts Native, hakuX, Xendroid+, DroidDeck) |
| Unisoc T820, Snapdragon G1 Gen 2 | Anbernic RG 406H and RG 556, Retroid Pocket Classic | Everything up to GameCube, 3DS and PS2 |
| Rockchip RK3568 | Anbernic RG DS | RetroArch and PPSSPP |

Helper apps (iiSU, Obtainium and JamesDSP) install on all of these. You can still install an app the
script advises against: choose it by number in *Install apps* and confirm.

> **Tested on:** earlier versions were used on an AYN Thor Pro. Support for other handhelds has been
> tested with simulated devices based on their published specs, not on the real hardware. If
> something is wrong on yours, please
> [open an issue](https://github.com/pdsavas/Thor-Setup-Script/issues) with the *Hardware* line from
> the menu.

## What it installs

| App | For | Downloaded from | Build it picks |
|---|---|---|---|
| [iiSU](https://github.com/iisu-network/iiSU) | Frontend / home screen | GitHub releases | latest APK |
| [RetroArch](https://www.retroarch.com) | NES to PS1, N64, GBA and more | buildbot.libretro.com | latest stable, 64-bit |
| [Dolphin](https://dolphin-emu.org) | GameCube / Wii | dolphin-emu.org | latest stable release |
| [PPSSPP](https://www.ppsspp.org) | PSP | ppsspp.org | latest |
| [Azahar](https://github.com/azahar-emu/azahar) | 3DS | GitHub releases | non-Play-Store ("vanilla") APK |
| [ARMSX2](https://github.com/ARMSX2/ARMSX2) | PS2 | GitHub releases | the build for your processor and Android version |
| [ARMSX3](https://github.com/ARMSX2/ARMSX3) | PS3 | GitHub releases | the build for your processor and Android version |
| [Eden](https://eden-emu.dev) | Switch | git.eden-emu.dev | latest stable: Standard APK, or Legacy for the Snapdragon 865 and older |
| [Peanuts Native](https://github.com/igawa6/peanuts-native) | Switch games rebuilt to run natively | GitHub releases | latest release (skips betas) |
| [hakuX](https://github.com/rfandango/hakuX) | Original Xbox | GitHub releases | latest APK |
| [Xendroid+](https://github.com/phforner0/Xendroid-Plus) | Xbox 360 (experimental) | GitHub releases | latest Stable release (skips Preview builds) |
| [DroidDeck](https://github.com/Droid-Deck/DroidDeck) | Steam / PC games, SteamOS-style | GitHub releases | latest APK (the plain one, not `-antutu`, `-ludashi` or `-pubg`) |
| [Obtainium](https://github.com/ImranR98/Obtainium) | Update alerts for apps, from their official pages | GitHub releases | latest 64-bit APK (not the `fdroid` flavour) |
| [JamesDSP](https://github.com/timschneeb/RootlessJamesDSP) | System-wide audio effects / EQ | F-Droid | RootlessJamesDSP, F-Droid's current build |

Every app is downloaded fresh from its official source when you install or update it. This
repository doesn't contain any APKs.

> **Look-alike warning:** the official Eden builds are only on eden-emu.dev, and the official
> hakuX builds are only on [rfandango/hakuX's releases](https://github.com/rfandango/hakuX/releases).
> DroidDeck's are only on [Droid-Deck/DroidDeck's releases](https://github.com/Droid-Deck/DroidDeck/releases)
> (its official website is droid-deck.dev; droiddeck.org, droid-deck.com and droiddeck.wiki are
> unofficial). Other GitHub repos with those names are forks, fakes or unrelated apps.

## Requirements

- A Windows or Mac computer with:
  - **Python 3** ([python.org](https://www.python.org/downloads/); on Windows, tick *Add python.exe to PATH*)
  - **Android Platform Tools** ([SDK Platform-Tools](https://developer.android.com/tools/releases/platform-tools)),
    with `adb` on your PATH
- The handheld with **USB debugging** on: Settings → About device → tap *Build number* 7 times, then
  Settings → System → Developer options → *USB debugging*
- A microSD card in the handheld (recommended)
- Your own BIOS files, Switch keys and firmware, and game dumps

## Quick start

1. Click **Code → Download ZIP** on this page and unzip it.
2. Put your files in the folders:

   ```
   apks/   optional: extra APKs to install (the script downloads the apps itself)
   bios/   BIOS files, PS2 BIOS (ARMSX2), PS3 firmware PS3UPDAT.PUP (ARMSX3),
           Switch prod.keys / title.keys (Eden) and firmware (Eden, Peanuts Native)
   roms/   one folder per system, named the way iiSU expects:
           nes snes n64 gb gbc gba nds n3ds gc wii switch
           psx ps2 ps3 psp genesis saturn dreamcast arcade pico8 xbox xbox360
   ```

3. Plug in the handheld and double-click **`Thor Setup.bat`** (Windows) or **`Thor Setup.command`**
   (Mac), or run `python thor_setup.py`.
4. The first time, choose **7) Full guided setup**.

**Mac:** the first time, right-click `Thor Setup.command` → **Open** → **Open**. If it says you
don't have permission, run `chmod +x "Thor Setup.command"` in Terminal once, or use
`python3 thor_setup.py` instead.

For full step-by-step instructions, see the
[setup guide (PDF)](docs/Android%20Handheld%20Setup%20Script%20Guide.pdf).

## The menu

```
╔════════════════════════════════════════════════════════════════════════╗
║                       Handheld Setup Helper 5.0                        ║
╠════════════════════════════════════════════════════════════════════════╣
║ Device        AYN Thor - Android 13                                    ║
║ Hardware      Snapdragon 8 Gen 2 - Adreno 740 - 12 GB - 2 screens      ║
║ SD card       /storage/1A2B-3C4D - 409.0 GB free of 476.7 GB           ║
║ Home screen   iiSU                                                     ║
║ Lock screen   off                                                      ║
╟────────────────────────────────────────────────────────────────────────╢
║ App        For               Installed         Latest                  ║
║ iiSU       Frontend / home   0.0.7.3           up to date              ║
║ RetroArch  Retro consoles    1.18.0            1.22.2  update          ║
║ hakuX      Original Xbox     1.3.0             up to date              ║
║ ...                                                                    ║
╠════════════════════════════════════════════════════════════════════════╣
║ Main menu                                                              ║
║   1) Install apps                 5) Configure emulators               ║
║   2) Update apps                  6) Device settings                   ║
║   3) Remove apps                  7) Full guided setup                 ║
║   4) Copy games & BIOS            8) Finish-up checklist               ║
║   R) Refresh                      Q) Quit                              ║
╚════════════════════════════════════════════════════════════════════════╝
```

| Option | What it does |
|---|---|
| 1) Install apps | Install apps by number (`1,4,6` or `2-5`), or **A** for everything missing that suits your handheld. **L** installs other APKs in `apks/` |
| 2) Update apps | Checks each app online, shows installed vs latest, and **A** updates everything out of date. Settings and saves are kept |
| 3) Remove apps | Removes any emulator, including pre-installed ones. **R** restores a removed app |
| 4) Copy games & BIOS | Copies only new or changed files, listing each one with progress |
| 5) Configure emulators | Applies the RetroArch settings and hotkeys, or the Dolphin settings, or runs iiSU's first-run setup |
| 6) Device settings | Choose the home screen app, turn the lock screen on or off, create the SD card folders, switch devices, or correct the number of screens |
| 7) Full guided setup | Everything above, start to finish, asking before each change |
| 8) Finish-up checklist | The steps Android only lets you do by hand on the device |

### Command-line mode

The original one-shot options still work, and passing any of them skips the menu:

| Option | What it does |
|---|---|
| `--download` | Full setup, start to finish, downloading the newest apps |
| `--only push` | Runs one step (repeatable). `--list-steps` shows them all |
| `--skip remove` | Skips a step |
| `--yes` | Accepts the defaults without asking (add `--remove-preinstalled` to also remove pre-installed emulators) |
| `--serial ID` | Picks a device when several are connected (works with the menu too) |
| `--adb PATH` | Uses an `adb` that isn't on your PATH |
| `--no-color` | Plain text output |

## What's automated and what isn't

| Step | Automated? |
|---|---|
| Remove pre-installed emulators | ✅ reversible |
| Download, install and update apps | ✅ with storage permission granted |
| SD card folders (ROMs per system, BIOS, iiSU, saves, states) | ✅ |
| Copy BIOS and games | ✅ only new or changed files |
| RetroArch: the guide's UI, input, hotkey and save settings | ✅ written to `retroarch.cfg` (original kept as `.bak`) |
| Dolphin: Vulkan, with resolution, shaders and widescreen to suit the handheld | ✅ |
| iiSU as the home screen, lock screen off | ✅ |
| iiSU first run (choose ROM and media folders) | ⚠️ guided; Android requires taps on the device |
| Cores, controller mapping, PS2 BIOS, PS3 firmware, Switch keys and firmware, Steam sign-in | ❌ printed as a checklist |

## Notes

- **iiSU** is alpha software. If it lists ARMSX2 as an Android app rather than an emulator
  ([iiSU #417](https://github.com/iisu-network/iiSU/issues/417)), choose it for PS2 by hand.
- **ARMSX3** emulates the PS3. It's an Android port of RPCS3 from the ARMSX2 team. It needs the
  official PS3 firmware, `PS3UPDAT.PUP`, which Sony offers free on its PS3 support site; pick it in
  ARMSX3's first-run setup. Put games in `roms/ps3` as ISO or CHD discs, PKG installers, or extracted
  game folders. iiSU 0.0.7.5 and newer can start PS3 games with ARMSX3, but it only lists `.iso` and
  `.ps3` files, so start the others from ARMSX3. PS3 is demanding, so don't expect every game to run well.
- **Peanuts Native** (shown as *Peanuts* in the menu) isn't an emulator. It rebuilds a Switch game
  from your own dump so it runs directly on the handheld, and it can show a map, your party or items on
  a second screen. Building takes about 5 to 40 minutes, once per game. Only the games on
  [its list](https://github.com/igawa6/peanuts-native#supported-games) work, often with one exact game
  update, so keep Eden for the rest. It needs your own `prod.keys` and firmware, and reads the same
  `roms/switch` folder as Eden. Start its games from Peanuts Native, because iiSU doesn't list it.
  **Don't uninstall it to fix a problem:** that deletes its saves and built games. Updating is safe.
- **hakuX** emulates the *original* Xbox, not the Xbox 360. It needs no BIOS. Games must be ISO or
  XISO files in `roms/xbox`. iiSU 0.0.7.5 lists original Xbox and can start those games with hakuX.
- **Xendroid+** emulates the Xbox 360. It's experimental: some games run well, others glitch or
  don't boot. It needs no BIOS. Put ISO disc images, ZAR archives or Games on Demand (GOD) folders
  in `roms/xbox360`, and choose that folder in Xendroid+'s first-run assistant. iiSU's
  Xbox 360 console only knows the original XenDroid, so start those games from Xendroid+.
  The script installs only Stable releases, not
  Preview builds. Xendroid+ has its own package name (`xendroid.compose.fork`), so it doesn't replace
  the original XenDroid if you have that.
- **DroidDeck** is another way to play Steam and PC games, with a SteamOS-style Gaming Mode and
  a Linux desktop. It replaces SteamDeck, which was renamed DroidDeck; if SteamDeck is still on your
  handheld, you can remove it in *Remove apps*. DroidDeck needs about 4 GB
  free. On Android 14 and newer, first turn on *Disable child process restrictions* in Developer
  options. Then open DroidDeck, install the Linux runtime, press *Play* and sign in to Steam.
- **Obtainium** lets the handheld update its apps without a PC. See
  [Updating on the handheld with Obtainium](#updating-on-the-handheld-with-obtainium).
- **JamesDSP** is [RootlessJamesDSP](https://github.com/timschneeb/RootlessJamesDSP), the version of
  JamesDSP for devices that aren't rooted.
  [james34602/JamesDSPManager](https://github.com/james34602/JamesDSPManager) needs root (it's a
  Magisk module), so the script doesn't install it. RootlessJamesDSP has no APK on GitHub, so the
  script gets it from [F-Droid](https://f-droid.org/packages/me.timschneeberger.rootlessjamesdsp/).
  The script grants the permissions it would otherwise ask you to set up with a computer. Apps that
  block audio capture, such as Spotify and Chrome, aren't affected by it, and it adds a little audio
  delay. On Android 15 and newer, turn on *Disable screen share protections* in Developer options.
  If you installed it from Google Play, the script offers to replace that copy with F-Droid's,
  because the two are signed differently.
- **Single-screen handhelds:** the only apps that use a second screen are Azahar, Peanuts Native and
  iiSU, and all three work with one. If the script counts your screens wrong, correct it in
  *Device settings*.
- **Eden** has a Standard and a Legacy build. The script installs Legacy on the Snapdragon 865 and
  older, as Eden recommends. They're separate apps with separate saves, so if Standard is already
  installed, the script keeps updating Standard.
- **Eden** needs your own `prod.keys` and firmware installed from inside Eden.
- If D-pad hotkeys still don't work in RetroArch, change `DPAD` near the top of `thor_setup.py` to
  `"19", "20", "21", "22"` and reapply the RetroArch settings.

## Updating on the handheld with Obtainium

After the first setup, you don't need the PC to keep apps up to date. The script installs
[Obtainium](https://github.com/ImranR98/Obtainium) and copies a ready-made list of the Setup
Helper's apps, `thor-setup-apps.json`, to its `Download` folder. In Obtainium, choose
**Import/export → Obtainium import** and pick that file. Obtainium then checks the same official
sources as the script and offers each update on the handheld.

The script makes the list for the handheld that's plugged in: it has the apps that suit it, and
tracks the same builds the script installs. It puts the apps in a "Thor Setup" category. The copy in
this repository, [`obtainium/thor-setup-apps.json`](obtainium/thor-setup-apps.json), is the full list
for the AYN Thor Pro.

- **Dolphin isn't in the list.** Its download page blocks Obtainium, so keep updating Dolphin with
  the Setup Helper's *Update apps*.
- **iiSU and Eden show one update right after importing.** Their apps report version names that
  don't match their release names, so Obtainium can't tell they're current. Install that update
  once, or open the app in Obtainium and choose *Mark updated*. After that they're tracked by
  release.
- Apps you installed with the Setup Helper update in place through Obtainium, because both use the
  same official builds. Settings and saves are kept.

## Legal

This project doesn't include or download any games, BIOS files, keys or firmware. Only use
files you've dumped from hardware and games you own. Each app it installs is a separate project
under its own license.

## Credits

This project was created by [pdsavas](https://github.com/pdsavas) with the assistance of
[Claude](https://claude.ai), Anthropic's AI assistant. That includes the script, this README and
the setup guide. It started from the TechDweeb Android handheld setup guide. Each version was
tested against simulated devices, and earlier versions were used on its author's AYN Thor Pro.

## License

[MIT](LICENSE)
