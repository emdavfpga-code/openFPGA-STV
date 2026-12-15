![EmDav Sega ST-V](banner.svg)

# EmDav Sega ST-V v0.1.0

Open **Arcade Multi > Sega ST-V** for 23 game entries from Sega's Saturn-based arcade board, including Radiant Silvergun, Die Hard Arcade, Guardian Force and Final Fight Revenge.

[**Download the Pocket ZIP**](https://github.com/emdavfpga-code/openFPGA-STV/releases/download/v0.1.0/EmDav-Sega-ST-V-v0.1.0.zip) | [Release notes](https://github.com/emdavfpga-code/openFPGA-STV/releases/tag/v0.1.0)

This EmDav port builds on [defgenx's Saturn core for Analogue Pocket](https://github.com/defgenx/openfpga-Saturn) and the MiSTer [Saturn core by srg320](https://github.com/MiSTer-devel/Saturn_MiSTer). All 23 entries have been run on Pocket hardware.

## Install

1. Extract **EmDav-Sega-ST-V-v0.1.0.zip** on your computer. The package contains no game ROMs or BIOS files.
2. Put your own packed images, their `.stvcfg` mode files and the BIOS images in `Assets/stv/common/`. Use the exact names in the table below. Renaming a MAME ZIP will not convert it. Check sizes and SHA-256 values against [games.json](games.json).
3. Merge **Assets**, **Cores** and **Platforms** into the microSD root. Keep existing unrelated folders.
4. Safely eject the card, open **openFPGA** and choose **Arcade Multi > Sega ST-V**. Enable platform grouping on your Pocket to see the category. Select a game you installed.

## Game files

| Game | Pocket image | Mode file | BIOS image |
|---|---|---|---|
| Baku Baku Animal | `bakubaku.stv` | `bakubaku.stvcfg` | `stvbios-epr-23603.bin` |
| Columns 97 | `colmns97.stv` | `colmns97.stvcfg` | `stvbios-epr-17954a-epr-23603.bin` |
| Cotton Boomerang | `cottonbm.stv` | `cottonbm.stvcfg` | `stvbios-epr-17952a-epr-23603.bin` |
| Danchi de Quiz | `danchiq.stv` | `danchiq.stvcfg` | `stvbios-epr-23603.bin` |
| Die Hard Arcade | `diehard.stv` | `diehard.stvcfg` | `stvbios-epr-17952a.bin` |
| Dynamite Deka | `dnmtdeka.stv` | `dnmtdeka.stvcfg` | `stvbios-epr-23603.bin` |
| Ejihon Tantei Jimusyo | `ejihon.stv` | `ejihon.stvcfg` | `stvbios-epr-23603.bin` |
| Final Arch | `finlarch.stv` | `finlarch.stvcfg` | `stvbios-epr-23603.bin` |
| Final Fight Revenge (V1.000) | `ffrevng10.stv` | `ffrevng10.stvcfg` | `stvbios-epr-17952a-epr-23603.bin` |
| Final Fight Revenge | `ffreveng.stv` | `ffreveng.stvcfg` | `stvbios-epr-17952a-epr-23603.bin` |
| Guardian Force | `grdforce.stv` | `grdforce.stvcfg` | `stvbios-epr-17952a-epr-23603.bin` |
| Othello Shiyouyo | `othellos.stv` | `othellos.stvcfg` | `stvbios-epr-23603.bin` |
| Pebble Beach | `pblbeach.stv` | `pblbeach.stvcfg` | `stvbios-epr-17952a-epr-23603.bin` |
| Princess Clara Daisakusen | `prikura.stv` | `prikura.stvcfg` | `stvbios-epr-23603.bin` |
| Puzzle and Action Treasure Hunt | `thunt.stv` | `thunt.stvcfg` | `stvbios-epr-17952a-epr-23603.bin` |
| Radiant Silvergun | `rsgun.stv` | `rsgun.stvcfg` | `stvbios-epr-17952a-epr-23603.bin` |
| Shanghai The Great Wall | `shanhigw.stv` | `shanhigw.stvcfg` | `stvbios-epr-17952a-epr-23603.bin` |
| Shienryu | `shienryu.stv` | `shienryu.stvcfg` | `stvbios-epr-17952a-epr-23603.bin` |
| Soukyugurentai | `sokyugrt.stv` | `sokyugrt.stvcfg` | `stvbios-epr-17952a-epr-23603.bin` |
| Steep Slope Sliders | `sss.stv` | `sss.stvcfg` | `stvbios-epr-17952a-epr-23603.bin` |
| Tecmo World Cup 98 | `twcup98.stv` | `twcup98.stvcfg` | `stvbios-epr-17952a-epr-23603.bin` |
| Tecmo World Soccer 98 | `twsoc98.stv` | `twsoc98.stvcfg` | `stvbios-epr-17952a-epr-23603.bin` |
| Virtua Fighter Remix | `vfremix.stv` | `vfremix.stvcfg` | `stvbios-epr-17952a-epr-23603.bin` |

## Controls

| Pocket | Function |
|---|---|
| Select / Start | Insert credit / start |
| D-pad | Move |
| B / A / R | Buttons 1 / 2 / 3 |
| Y / X / L | Buttons 4 / 5 / 6 |
| Select + R / Select + L | Service / test |

The core reads a second controller on Dock.

## Core settings

Press the Analogue button and open **Core Settings**.

- **BIOS.** Default or Alternative. Games that list a two-part BIOS image support both. Changing it resets the game.
- **VDP1 Mesh.** Normal keeps the original dither pattern. Blurred blends it.
- **Rotate Vertical.** On shows vertical games such as Shienryu upright. Off keeps the original sideways picture.

## Early release

- **Cabinet settings are not kept.** The core writes an EEPROM save, but this version does not read it back correctly, so test menu changes return to defaults at the next launch.
- **High scores are not saved.** The board's battery-backed memory is lost when the Pocket powers off.
- Games that need the 315-5838 or RAX chips, or a cartridge over 27.5 MB, are unsupported.
- Sleep is disabled.

![Sega ST-V collection card](Sega-ST-V.png)

## Pocket screenshots

| | |
|---|---|
| ![Radiant Silvergun title](screenshots/rsgun_title.png) | ![Radiant Silvergun](screenshots/rsgun.png) |
| ![Cotton Boomerang title](screenshots/cottonbm_title.png) | ![Cotton Boomerang](screenshots/cottonbm.png) |
| ![Soukyugurentai title](screenshots/sokyugrt_title.png) | ![Soukyugurentai](screenshots/sokyugrt.png) |
| ![Princess Clara Daisakusen title](screenshots/prikura_title.png) | ![Princess Clara Daisakusen](screenshots/prikura.png) |
| ![Shienryu title](screenshots/shienryu_title.png) | ![Shienryu](screenshots/shienryu.png) |

## Build and credits

Built with Quartus Prime Lite 23.1 for the 5CEBA4F23C8. The released bitstream uses 18,020 of 18,480 ALMs and 281 of 308 memory blocks. Worst constrained setup and hold slack across four timing corners were +0.123 ns and +0.049 ns.

To build from source, run `./Build.ps1` in PowerShell, then `./Package.ps1` to create the Pocket ZIP under `dist/`. Quartus timestamps each build, so rebuilds may differ. See [CREDITS.md](CREDITS.md) for attribution and [LICENSE](LICENSE) for GPLv3.

Released bitstream SHA-256

`a920dcf7e62fbcfe87e3e370cf171b8c2fb50cadbc2ef5762a6ab18e77c99f29`
