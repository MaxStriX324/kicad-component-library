# EC3503 measurement flyback — unified driver convention (DRAFT)

This symbol/footprint pair uses exactly the pad geometry and existing approximate STEP of the driver's EC3503_16P_THT, not the TDK B66364 geometry. Driver and earlier measurement library components remain untouched. Compatibility with an actual ETD39/FWB3901-S bobbin must be physically confirmed.

- Symbol: `MaxStriX324:EC3503_Measurement_5SEC_16P_DRAFT`
- Footprint: `MaxStriX324:EC3503_Measurement_16P_DRAFT`
- Model: `EC3503_16P_THT.step` (shared, approximate)
- 5.00 mm pitch, 35.00 mm row spacing, 2.5 mm pads, drill 1.3 mm, provisional body 42.8 x 39.8 mm. Top view left row 1..8, right row 16..9. Verify actual pin 1.

## Winding convention

Every START is dotted; dots denote the same instantaneous winding polarity. Primary starts at input VIN. All other windings have END at the top of the schematic and START at the bottom, as in the driver flyback. When the MOSFET is on, positive rectifiers are reverse-biased; when it is off, the undotted ends become positive relative to dotted ends. With a center tap, the dotted end goes negative relative to CT during the off interval.

| New pin | Winding terminal | Connection | Old compact pin (same electrical role) |
|---|---|---|---|
| 1 | P_START (dot) | VIN | 1 |
| 2 | P_END | MOSFET drain | 2 |
| 3 | AUX_END | Positive AUX rectifier anode | 4 |
| 4 | AUX_START (dot) | Primary GND | 3 |
| 5 | SENS_END | Positive raw rail rectifier anode | 5 |
| 6 | SENS_CT | 0V_SENS | 6 |
| 7 | SENS_START (dot) | Negative raw rail rectifier cathode | 7 |
| 8 | NC | No connection | 8 |
| 9 | U_END | U rectifier anode | 15 |
| 10 | U_START (dot) | GND_ISO_U | 16 |
| 11 | V_END | V rectifier anode | 13 |
| 12 | V_START (dot) | GND_ISO_V | 14 |
| 13 | W_END | W rectifier anode | 11 |
| 14 | W_START (dot) | GND_ISO_W | 12 |
| 15 | DC_END | DC rectifier anode | 9 |
| 16 | DC_START (dot) | GND_ISO_DC | 10 |

Winding turns unchanged from previous calculation: PRI 5T, AUX 7T, SENS 15+15T (START 7 → CT 6 → END 5), four isolated secondaries 4T each. These are preliminary design values, not verified by this library change.

## Migration

Replace the complete T2 symbol and its footprint together. Do NOT merely update the old footprint, as winding roles/positions and geometry differ. Reconnect AUX and the four isolated windings using the table. Check actual winding polarity with a low-voltage isolated current-limited test before fitting rectifiers or applying operating voltage. On the old schematic AUX top was GND and bottom was diode; the new symbol reverses those *roles at the graphic positions*. Isolated winding ends are also swapped in the graphic and renumbered.

## Release blockers

Not qualified for high-voltage use. Adjacent pad edge clearance is nominally 2.5 mm; exposed terminals, solder and internal winding exits can reduce separation. Need validated creepage/clearance and interwinding insulation for all domains (including phase-to-phase), adequate conductor/terminal current rating, winding space, actual pin dimensions, and thermal qualification. NC8 remains a physical pin and is not an insulating barrier. If the compact arrangement cannot meet the requirements, use a different insulation-rated bobbin or separated insulated flying leads. No safety claims are derived from the shared STEP. Do not apply high voltage until these checks pass.
