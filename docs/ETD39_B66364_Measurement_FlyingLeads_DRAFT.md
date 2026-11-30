# ETD39 Measurement flyback — DRAFT / Rev A

**Not released for high-voltage service.** This is a preliminary magnetic calculation and schematic/assembly footprint. An insulation system, creepage/clearance, winding layout, transient behavior, and control loop must be qualified before connecting to the inverter.

## Physical component

- TDK N87 ETD39/20/13, gapped core B66363G0500X187, nominal AL 326 nH/turn² per assembled set; Ae 125 mm². Verify paired core arrangement and measure inductance.
- TDK bobbin B66364B1016T001 or B66364W1016T001: 2x8 physical terminals, pitch 5.08 mm, rows 30.48 mm, nominal winding area 178 mm², mean turn length 69 mm.
- **Not the existing EC3503 footprint** (different 5.0 mm pitch and 35 mm row spacing); Ferriwo FWB3901-S dimensional compatibility is unverified.
- Symbol `MaxStriX324:ETD39_Measurement_5SEC_DRAFT`; footprint `MaxStriX324:ETD39_B66364_Measurement_FlyingLeads_DRAFT`; approximate STEP assembly linked (24 solids verified; WRL fallback retained). The footprint includes four separate landing-pad pairs for flying leads at x=±36 mm, y near ±20..25 mm. These locations are engineering choices, not manufacturer pins. No wires are rendered in the 3D model.
- Bobbin row A physical positions (top-to-bottom): logical 1,1,2,2,3,4, unused, unused. Row B: 5,5,6,6,7,7, unused, unused. Duplicate pads are intentional: terminate the high-current winding bundle across the two physical terminals. Four unused locations are NPTH holes, not nets. Confirm physical pin-1 orientation against the purchased component. Mechanical fit and PCB isolation must be checked on the actual assembly.
- **Do not terminate the four phase/DC floating windings on adjacent bobbin contacts.** Use individually appropriately insulated leads and a qualified transformer insulation system. The remote pad spacing alone is not an insulation rating.

## Electrical starting point

10–30 V input, 126 kHz, UC3843 current-mode flyback, design output power 40 W before linear regulators. Preliminary CCM calculation uses approximately 10.1 V reflected primary voltage, efficiency assumption 80%, 5 turns primary, Lp=8.15 µH. At 10 V: duty ~0.50, peak ~12.4 A, RMS ~7.1 A. Peak flux ~0.16 T. Use measured inductance and leakage; duty/current limits and slope compensation required. Not a verified operating point.

| Logical pins | Winding | Turns | Bare copper diameter / strands | Polarity |
|---|---|---:|---|---|
| 1–2 | Primary | 5 | 24 x 0.30 mm | dot 1; input + at 1 |
| 3–4 | AUX | 7 | 1 x 0.30 mm | dot 3; primary ground at 3, diode at 4 |
| 5–6–7 | Sensor ±30V raw | 15+15 | 6 x 0.30 mm per half | dot 7; CT 6; positive rectifier anode 5, negative rectifier cathode 7 |
| 8–9 | U | 4 | 1 x 0.30 mm electrical equivalent | dot 8, local return 8 |
| 10–11 | V | 4 | 1 x 0.30 mm electrical equivalent | dot 10 |
| 12–13 | W | 4 | 1 x 0.30 mm electrical equivalent | dot 12 |
| 14–15 | DC | 4 | 1 x 0.30 mm electrical equivalent | dot 14 |

Dot convention denotes equal instantaneous voltage polarity. Check with a low voltage pulse test before fitting rectifiers. Ordinary enamelled 0.3-mm wire alone is NOT accepted as interdomain insulation; use suitable insulation system or qualified triple-insulated winding wire. Approximate copper length using 70–80 mm mean turn and allowance for ends: primary 11–12 m, sensor two halves 14–16 m, AUX 0.7 m, 4 isolated windings ~2 m total. Buy ~35–40 m equivalent copper for one prototype; actual lengths depend on layer build, terminals and insulation.

Separate raw ±30 V rails feed linear regulators +24 V and -24 V; four ~8 V raw outputs feed +5 V regulators. Cross-regulation under asymmetric loads and rail overvoltage must be measured and controlled; never assume turns ratio regulates all rails. The IRFB4115PbF 150 V MOSFET is a candidate, not qualified; verify gate drive, current-sense threshold, RCD clamp, thermal and transient limits.

Sources: TDK ETD39 datasheet / B66364 drawing (https://www.mouser.com/catalog/specsheets/EPCOS_ETD_39_20_13_DG.pdf), TDK AL (https://product.tdk.com/en/search/ferrite/ferrite/ferrite-core/info?part_no=B66363G0500X187), LEM LF1005-S (https://www.lem.com/sites/default/files/products_datasheets/lf_1005-s.pdf), TI UC3843 (https://www.ti.com/product/UC3843).
