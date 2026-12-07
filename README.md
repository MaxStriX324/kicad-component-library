# MaxStriX324 KiCad Component Library

Public version-controlled KiCad component library: **schematic symbols, PCB footprints, and 3D models**.

**Project page:** [KiCad Component Library](https://maxstrix324.github.io/project/kicad-component-library/) · [Lab automation tools](https://maxstrix324.github.io/project/lab-automation/).

> **Maturity:** the library includes preliminary footprints, draft transformer symbols and approximate generated 3D models. Check the component documentation and actual pinout, dimensions, fit and electrical clearances before fabrication. See [Hardware verification and safety](#hardware-verification-and-safety).

## Components

| Part | Symbol | Footprint | 3D |
|---|---|---|---|
| AVTOSTAR ESP-12F debug module, SMD | `MaxStriX324:AVTOSTAR_ESP12F_Debug_Module_SMD` | `MaxStriX324:AVTOSTAR_ESP12F_Debug_Module_SMD` | Assembly WRL |
| AVTOSTAR ESP-12F debug module, THT | `MaxStriX324:AVTOSTAR_ESP12F_Debug_Module_THT` | `MaxStriX324:AVTOSTAR_ESP12F_Debug_Module_THT` | Assembly WRL |
| Texas Instruments TL431AIDBZR, DBZ SOT-23-3 (**1=K, 2=REF, 3=A**) | `MaxStriX324:TL431AIDBZR` | `MaxStriX324:TL431AIDBZR_SOT23_DBZ` | Simplified generated WRL (linked); optional STEP generator |
| Texas Instruments UCC21750, wide SOIC-16 (DW) | `MaxStriX324:UCC21750` | `MaxStriX324:UCC21750_SOIC16W_P1.27mm` | Generated approximate STEP |
| TI AMC1301DWV isolated amplifier, wide DWV SOIC8 | `MaxStriX324:AMC1301DWV` | `MaxStriX324:AMC1301_DWV_SOIC8` | Linked generated STEP; WRL fallback |
| JST PH remote NTC 10k input (probe off-board) | `MaxStriX324:NTC_10K_JST_PH_2` | `Connector_JST:JST_PH_B2B-PH-K_1x02_P2.00mm_Vertical` | KiCad stock JST 3D |
| Remote NTC 10k (documentation-only) | `MaxStriX324:NTC_10K_Remote` | none (off-board) | none |
| MORNSUN B0505S-1WR3 5 V/5 V 1 W SIP4 isolated DC/DC (**PCB clearance unsuitable as-is for 400 V phase domains**) | `MaxStriX324:B0505S_1WR3` | `MaxStriX324:B0505S_1WR3_SIP4` | Linked generated STEP + WRL fallback |
| Nexperia PESD5V0S1BA,115 bidirectional TVS SOD323 | `MaxStriX324:PESD5V0S1BA_115` | `MaxStriX324:PESD5V0S1BA_115_SOD323` | Linked generated STEP; WRL fallback |
| Nexperia BAV199,215 (1=A1, 2=K2, 3=K1/A2) | `MaxStriX324:BAV199_215` | `MaxStriX324:BAV199_215_SOT23` | Linked 3D WRL; STEP generator |
| LEM LF1005-S cable exit, shielded 3×0.5 mm², direct PCB soldering | `MaxStriX324:LF1005S_CableExit` | `MaxStriX324:LF1005S_Cable_3x0.5_Shield_THT_Relief` | No 3D (cable) |
| TDK ETD39 measurement flyback (DRAFT, compact 16-pin bobbin, pin 8 NC) | `MaxStriX324:ETD39_Measurement_5SEC_16P_DRAFT` | `MaxStriX324:ETD39_B66364_Measurement_16P_DRAFT` | Shared approximate ETD39 STEP |
| TDK ETD39 measurement flyback (DRAFT, four separate insulated flying-lead pairs) | `MaxStriX324:ETD39_Measurement_5SEC_DRAFT` | `MaxStriX324:ETD39_B66364_Measurement_FlyingLeads_DRAFT` | Linked approximate STEP + WRL fallback |
| EC3503 measurement flyback (DRAFT, unified driver phase convention) | `MaxStriX324:EC3503_Measurement_5SEC_16P_DRAFT` | `MaxStriX324:EC3503_Measurement_16P_DRAFT` | Shared driver STEP |
| RUICHI EC3503, 16-pin THT transformer bobbin | `MaxStriX324:EC3503_Flyback_4CT_16P_DRAFT` (application-specific) | `MaxStriX324:EC3503_16P_THT` | Generated approximate STEP + WRL |

See [MORNSUN B0505S-1WR3 SIP4 pinout, footprints and HV-isolation warning](docs/B0505S_1WR3_SIP4.md).

See [EC3503 measurement transformer, unified flyback convention and migration](docs/EC3503_Measurement_16P_DRAFT.md).

See [Compact ETD39 measurement transformer, 16-pin winding map and release limitations](docs/ETD39_B66364_Measurement_16P_DRAFT.md).

See [ETD39 measurement transformer winding draft and isolation warnings](docs/ETD39_B66364_Measurement_FlyingLeads_DRAFT.md).

See [AMC1301 and remote NTC/JST PH documentation](docs/AMC1301_DWV_NTC_JST_PH.md) for isolation layout, pin mapping and cable assembly.

See [PESD5V0S1BA,115 ESD diode documentation](docs/PESD5V0S1BA_115_SOD323.md) for Nexperia pinout and reflow footprint.

See [BAV199,215 SOT23 documentation](docs/BAV199_215_SOT23.md) for pinout, pads and protection notes.

See [LF1005-S cable exit documentation](docs/LF1005S_cable_exit.md) for wiring, footprint dimensions and EMC notes.

The transformer footprint now labels winding starts, center taps and ends, with start dots on both the footprint and symbol. The primary START/END is unchanged; the auxiliary and all four secondary windings have reversed START/END markings and matching polarity dots for the flyback convention. These are **provisional** assignments and not a safe, manufacturer-approved pinout. The [EC3503 transformer symbol pinout and isolation warning](docs/EC3503_flyback_4CT_16P.md) must be read before using the draft symbol. The EC3503 footprint contains **16 pins with provisional numbering**. It is **not** a ready-made transformer winding schematic.

[AVTOSTAR ESP-12F: распиновка и посадочные места](docs/AVTOSTAR_ESP12F_Debug_Module.md).

## One-click installation on Windows (KiCad 8 / 9 / 10)

You do **not** need to manually copy symbols, footprints or 3D models into KiCad, or register the libraries through the UI.

1. Install KiCad, launch it once, and initialize the **default KiCad symbol and footprint library tables**. Then close all KiCad windows.
2. **Download [setup.bat](https://raw.githubusercontent.com/MaxStriX324/kicad-component-library/main/setup.bat)** (use **Save link as...** in your browser) and run it. It works without administrator rights.
3. Start KiCad again and find the **MaxStriX324** library in the symbol and footprint browsers.

If KiCad is running when you start the installer, it will ask you to **save and close KiCad**, then **press Enter in the same installer window**. It does not terminate KiCad automatically or lose unsaved edits. Typing `Q` cancels safely.

The installer retrieves the public source from GitHub and stores it in:

```text
%LOCALAPPDATA%\MaxStriX324\KiCadLibrary
```

If **Git for Windows** is available it uses a shallow `git clone`. Without Git it downloads and extracts a GitHub ZIP. Updates use `git pull --ff-only` when the installation is a Git checkout; otherwise they use a new ZIP with a backup of the previous version.

The installer registers the shared library **globally** using **absolute paths** to its symbol library and `.pretty` footprint folder, preserves default libraries, repairs old entries based on environment variables, and backs up the library tables before changing them. It also sets the Windows user environment variable `MAXSTRIX_KICAD_LIB` for **3D STEP paths**. If 3D models are missing immediately after first installation, sign out and sign in again so Windows desktop processes inherit the new user variable, or configure it in KiCad's **Preferences → Configure Paths**.

### Updating

Use the **external updater**, deliberately stored outside the library folder so ZIP installations can be replaced safely without locking any running batch file:

```text
%LOCALAPPDATA%\MaxStriX324\Update-MaxStriX324.bat
```

You can also [download the standalone updater](Update-MaxStriX324.bat) and run it from Downloads. It does not need Git. The installed library's `update.bat` simply opens the external updater in a new console window.

Or run your downloaded `setup.bat update`. If KiCad is open, the script asks you to close it and press Enter to continue.

### Checking

Run `check.bat` in the installed folder or use `setup.bat check`. The check verifies files and global table registration.

### Advanced installation from a clone

```powershell
git clone https://github.com/MaxStriX324/kicad-component-library.git
cd kicad-component-library
.\install.bat
```

This installs a **managed copy** to the same fixed location above instead of registering a transient Downloads directory. The `update.bat` script updates this managed copy; if it detects local Git modifications, it refuses to overwrite them. No administrator rights are required.

If KiCad has not been initialized yet, the installer will stop with an explanation rather than replace its stock library tables.

## Repository layout

```text
MaxStriX324.kicad_sym
MaxStriX324.pretty/
  UCC21750_SOIC16W_P1.27mm.kicad_mod
  EC3503_16P_THT.kicad_mod
MaxStriX324.3dshapes/
  UCC21750_SOIC16W_P1.27mm.step
  EC3503_16P_THT.step
  EC3503_16P_THT.wrl
scripts/
  install.ps1
  generate_3d_models.py
.github/workflows/
  generate-3d.yml
install.bat
update.bat
```

## Library integrity checks

Every change to the symbols/footprints is checked by `python scripts/validate_kicad_library.py`. On a Windows PC with KiCad installed, run `check.bat` for an additional check using the **native `kicad-cli` parser**, including SVG exports of the symbols and footprints. This catches unsupported KiCad syntax before PCB work.

## Reproducible 3D models

The STEP models are generated by [CadQuery](https://cadquery.readthedocs.io/) from approximate mechanical envelopes, **not from official manufacturer CAD**. They are useful for preliminary 3D composition only.

To regenerate locally:

```powershell
python -m pip install cadquery
python scripts/generate_3d_models.py
```

The GitHub Actions workflow can also regenerate, validate the STEP files, and commit them to `main` when its generator changes.

## Hardware verification and safety

- EC3503: 2 × 8 pins, 5.00 mm pin pitch, 35.00 mm between rows, nominal outline 42.8 × 39.8 mm. Pad numbering is **not provided by the supplier** and must be physically verified before fabrication.
- UCC21750: double-check exact orderable package, pad geometry, pin functions, and land pattern against the current TI datasheet.
- Generated models have no verified ferrite core or winding geometry and do not demonstrate adequate creepage or clearance for high-voltage isolation.
- Always inspect KiCad ERC/DRC, 3D Viewer, the real component fit, and isolation distances before ordering boards.

## License

MIT applies to original files created for this repository. Third-party vendor specifications and CAD data are not relicensed; see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
