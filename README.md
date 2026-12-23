![EmDav Sega ST-V](banner.svg)

# EmDav Sega ST-V v0.1.1

Open **Arcade Multi > Sega ST-V** for 23 game entries from Sega's Saturn-based arcade board, including Radiant Silvergun, Die Hard Arcade, Guardian Force and Final Fight Revenge.

[**Download the Pocket ZIP**](https://github.com/emdavfpga-code/openFPGA-STV/releases/download/v0.1.1/EmDav-Sega-ST-V-v0.1.1.zip) | [Release notes](https://github.com/emdavfpga-code/openFPGA-STV/releases/tag/v0.1.1)

This EmDav port builds on [defgenx's Saturn core for Analogue Pocket](https://github.com/defgenx/openfpga-Saturn) and the MiSTer [Saturn core by srg320](https://github.com/MiSTer-devel/Saturn_MiSTer). All 23 entries have been run on Pocket hardware.

## Install

1. Extract **EmDav-Sega-ST-V-v0.1.1.zip** on your computer. The package contains no game ROMs or BIOS files.
2. **Already have packed images?** Put the `.stv`, `.stvcfg` and BIOS files in `Assets/stv/common/` and skip to step 4.
3. **Starting with game ZIPs?** Put your own MAME archives and `stvbios.zip` in a folder called `roms` inside the extracted package. Keep them zipped. From the extracted directory run `py -3 tools/build_roms.py roms` on Windows or `python3 tools/build_roms.py roms` on macOS or Linux with Python 3.10 or later. The offline builder checks every image and writes the games, their mode files and the BIOS images to `Assets/stv/common/`. Use `--game rsgun` to build only Radiant Silvergun.
4. Merge **Assets**, **Cores** and **Platforms** into the microSD root. Keep existing unrelated folders.
5. Safely eject the card, open **openFPGA** and choose **Arcade Multi > Sega ST-V**. Enable platform grouping on your Pocket to see the category. Select a game you installed.

## Game files

| Game | Suggested input | Pocket image | BIOS image |
|---|---|---|---|
| Baku Baku Animal | `bakubaku.zip` | `bakubaku.stv` | `stvbios-epr-23603.bin` |
| Columns 97 | `colmns97.zip` | `colmns97.stv` | `stvbios-epr-17954a-epr-23603.bin` |
| Cotton Boomerang | `cottonbm.zip` | `cottonbm.stv` | `stvbios-epr-17952a-epr-23603.bin` |
| Danchi de Quiz | `danchiq.zip` | `danchiq.stv` | `stvbios-epr-23603.bin` |
| Die Hard Arcade | `diehard.zip` | `diehard.stv` | `stvbios-epr-17952a.bin` |
| Dynamite Deka | `dnmtdeka.zip`, `diehard.zip` | `dnmtdeka.stv` | `stvbios-epr-23603.bin` |
| Ejihon Tantei Jimusyo | `ejihon.zip` | `ejihon.stv` | `stvbios-epr-23603.bin` |
| Final Arch | `finlarch.zip` | `finlarch.stv` | `stvbios-epr-23603.bin` |
| Final Fight Revenge (V1.000) | `ffrevng10.zip`, `ffreveng.zip` | `ffrevng10.stv` | `stvbios-epr-17952a-epr-23603.bin` |
| Final Fight Revenge | `ffreveng.zip` | `ffreveng.stv` | `stvbios-epr-17952a-epr-23603.bin` |
| Guardian Force | `grdforce.zip` | `grdforce.stv` | `stvbios-epr-17952a-epr-23603.bin` |
| Othello Shiyouyo | `othellos.zip` | `othellos.stv` | `stvbios-epr-23603.bin` |
| Pebble Beach | `pblbeach.zip` | `pblbeach.stv` | `stvbios-epr-17952a-epr-23603.bin` |
| Princess Clara Daisakusen | `prikura.zip` | `prikura.stv` | `stvbios-epr-23603.bin` |
| Puzzle and Action Treasure Hunt | `thunt.zip` | `thunt.stv` | `stvbios-epr-17952a-epr-23603.bin` |
| Radiant Silvergun | `rsgun.zip` | `rsgun.stv` | `stvbios-epr-17952a-epr-23603.bin` |
| Shanghai The Great Wall | `shanhigw.zip` | `shanhigw.stv` | `stvbios-epr-17952a-epr-23603.bin` |
| Shienryu | `shienryu.zip` | `shienryu.stv` | `stvbios-epr-17952a-epr-23603.bin` |
| Soukyugurentai | `sokyugrt.zip` | `sokyugrt.stv` | `stvbios-epr-17952a-epr-23603.bin` |
| Steep Slope Sliders | `sss.zip` | `sss.stv` | `stvbios-epr-17952a-epr-23603.bin` |
| Tecmo World Cup 98 | `twcup98.zip` | `twcup98.stv` | `stvbios-epr-17952a-epr-23603.bin` |
| Tecmo World Soccer 98 | `twsoc98.zip`, `twcup98.zip` | `twsoc98.stv` | `stvbios-epr-17952a-epr-23603.bin` |
| Virtua Fighter Remix | `vfremix.zip` | `vfremix.stv` | `stvbios-epr-17952a-epr-23603.bin` |

Each game also needs its small `.stvcfg` mode file, which the builder writes. The second archive shown for some games is the parent set, needed when your sets are split. `stvbios.zip` must include `epr-23603.ic8` and, for some games, `epr-17952a.ic8` or `epr-17954a.ic8`. The builder identifies chips by byte count and CRC32. See [games.json](tools/games.json) for chip names, CRCs and the final SHA-256 for each image. Renaming a ZIP to .stv will not work.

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

## Support

This core is free and always will be. If you'd like to support my Pocket porting work, you can [buy me a coffee](https://buymeacoffee.com/emdavfpgav).

<a href="https://buymeacoffee.com/emdavfpgav"><img src="https://raw.githubusercontent.com/emdavfpga-code/openFPGA-Battletoads/1a2ee0d9f5565688d263b91995d32ef1c2679331/docs/images/buy-me-a-coffee-qr.png" alt="Buy Me a Coffee QR code" width="180"></a>
