# ETD39 measurement flyback — compact 16-pin draft

Replacement option for the flying-lead design; old symbol, footprint and model remain unchanged.

- Symbol: `MaxStriX324:ETD39_Measurement_5SEC_16P_DRAFT`
- Footprint: `MaxStriX324:ETD39_B66364_Measurement_16P_DRAFT`
- 3D: reuses existing approximate 24-solid ETD39 assembly STEP `ETD39_B66364_Measurement_FlyingLeads_DRAFT.step`; same physical 16-pin grid, no remote lands in the new footprint.
- TDK B66364B1016T001 / B66364W1016T001, 16 contacts, 5.08 mm pitch, 30.48 mm row separation, drill 1.6 mm per [TDK drawing p.4](https://www.tdk-electronics.tdk.com/inf/80/db/fer/etd_39_20_13.pdf); 2.5 mm copper pads are a design choice.
- Top view: pin 1 at (-15.24,-17.78); left row 1..8 top to bottom; right row 16..9 top to bottom. Confirm pin-1 marking and physical fit on actual bobbin. Not verified for FWB3901-S.

| Pins | Function | Preliminary turns | Dot / rectifier convention |
|---|---|---:|---|
| 1, 2 | Primary | 5 | 1 dot/VIN, 2 switch drain |
| 3, 4 | AUX | 7 | 3 dot/primary return, 4 diode anode |
| 5, 6, 7 | +/- sensor supply | 15+15 | 7 dot; 6 center; 5 positive rectifier anode; 7 negative rectifier cathode |
| 8 | NC | — | No winding or PCB net; physical pin retained |
| 16, 15 | U | 4 | 16 dot/local return; 15 diode anode |
| 14, 13 | V | 4 | 14 dot/local return; 13 diode anode |
| 12, 11 | W | 4 | 12 dot/local return; 11 diode anode |
| 10, 9 | DC | 4 | 10 dot/local return; 9 diode anode |

Winding numbers are custom assignments, not manufacturer pin numbering. Electrical and magnetic calculation is unchanged from the [prior draft](ETD39_B66364_Measurement_FlyingLeads_DRAFT.md). This revision changes terminal layout, not the transformer power design. Migration: replace symbol and footprint together, verify every net especially pins 9..16; never just swap footprints.

## Safety / release blockers

**NOT released for inverter high-voltage service.** Adjacent pad nominal edge clearance = 5.08 - 2.5 = 2.58 mm, including between distinct floating domains and AUX/sensor domains. This is not a validated insulation distance. Solder, exposed terminals, winding leads, pollution degree, working/impulse voltage, material group and altitude must be considered. PCB slots do not automatically improve clearance through air. Verify the complete interwinding insulation system and use suitable insulated wire, barriers and termination. Do not rely on ordinary enamel alone. If necessary revert to physically separated insulated flying leads or a different bobbin.

Primary pins now have one physical terminal per net rather than duplicated terminals. The prior calculated peak current ~12–15 A and RMS current ~7 A require terminal, solder joint and PCB current/temperature verification; no manufacturer ampacity has been established. Check winding fit and actual inductance before low-voltage prototype testing. Never energize from HV before insulation and thermal qualification.
