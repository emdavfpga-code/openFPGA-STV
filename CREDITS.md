# EmDav Sega ST-V v0.1.1

EmDav adapted the Sega ST-V arcade board to Analogue Pocket in December 2026. The port starts from [defgenx's Sega Saturn for Analogue Pocket](https://github.com/defgenx/openfpga-Saturn) 0.1.11 and the ST-V support in [Saturn_MiSTer](https://github.com/MiSTer-devel/Saturn_MiSTer). Changes include the cartridge mapping in PSRAM, the ST-V game and mode loaders, ST-V inputs, the EEPROM slot, vertical game rotation, core settings and timing fixes.

## Upstream acknowledgments

- **srg320** and the Saturn_MiSTer contributors: the Saturn and ST-V FPGA core.
- **defgenx**: the Pocket port of the Saturn core, including the area-reduced SH-2, SCU, VDP1, VDP2, SCSP, 68000 and SMPC blocks, the Pocket memory system and the replacement firmware in `firmware/`.
- **Alexey Melnikov (Sorgelig) and the MiSTer project**: the framework this core came from.
- **Jorge Cwik (ijor)**: fx68k.
- **Olof Kindgren**: SERV, the bit-serial RISC-V core that runs the replacement SMPC firmware.
- **Analogue**: the Pocket and the openFPGA framework.

The core is distributed under GPLv3. See [LICENSE](LICENSE) and individual file headers. Saturn_MiSTer's sources are GPL-2.0-or-later. Analogue's APF and Intel/Altera components retain their original notices. The CPU microcode tables are components of fx68k.

The game layouts in `tools/games.json` follow the ST-V definitions in Saturn_MiSTer and MAME. The file holds chip names, sizes, checksums and offsets only.

Game software, the ST-V BIOS and Sega's CD block and SMPC firmware are not included. The upstream source references two such firmware images in code paths that this build does not compile. Screenshots illustrate gameplay and remain subject to the respective rights holders' rights.
