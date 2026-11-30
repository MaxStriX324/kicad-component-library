"""Generate approximate EC3503 and UCC21750 STEP models (not manufacturer CAD).
Requires: pip install cadquery
"""
from pathlib import Path
import cadquery as cq

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "MaxStriX324.3dshapes"
OUT.mkdir(exist_ok=True)

def ec3503():
    lower = cq.Workplane("XY").box(42.8, 39.8, 3, centered=(True, True, False))
    upper = cq.Workplane("XY").box(42.8, 39.8, 3, centered=(True, True, False)).translate((0, 0, 25.8))
    spool = cq.Workplane("XY").box(29, 30, 22.8, centered=(True, True, False)).translate((0, 0, 3))
    body = lower.union(upper).union(spool)
    bore = cq.Workplane("XY").box(17, 17, 36, centered=(True, True, False)).translate((0, 0, -2))
    body = body.cut(bore)
    pins = []
    for i in range(16):
        x = -17.5 if i < 8 else 17.5
        y = -17.5 + i * 5 if i < 8 else 17.5 - (i - 8) * 5
        pins.append(cq.Workplane("XY").box(1, 1, 7, centered=(True, True, False)).translate((x, y, -4)).val())
    cq.exporters.export(cq.Compound.makeCompound([body.val()] + pins), str(OUT / "EC3503_16P_THT.step"))

def ucc21750():
    body = cq.Workplane("XY").box(7.5, 10.3, 2.65, centered=(True, True, False)).translate((0, 0, 0.30))
    pins = []
    for x in (-4.64, 4.64):
        for i in range(8):
            y = -4.445 + i * 1.27
            pins.append(cq.Workplane("XY").box(2.06, 0.60, 0.25, centered=(True, True, False)).translate((x, y, 0)).val())
    cq.exporters.export(cq.Compound.makeCompound([body.val()] + pins), str(OUT / "UCC21750_SOIC16W_P1.27mm.step"))

def amc1301():
    """Approximate wide-body TI DWV SOIC-8: 7.5x5.85 body; lead rows 10.9mm apart."""
    body = cq.Workplane("XY").box(7.5, 5.85, 2.3, centered=(True, True, False)).translate((0, 0, 0.2)).val()
    pins = []
    for x in (-5.45, 5.45):
        for y in (-1.905, -0.635, 0.635, 1.905):
            pins.append(cq.Workplane("XY").box(1.8, 0.5, 0.25, centered=(True, True, False)).translate((x, y, 0)).val())
    cq.exporters.export(cq.Compound.makeCompound([body, *pins]), str(OUT / "AMC1301_DWV_SOIC8.step"))

def pesd5v0s1ba():
    """Original approximate Nexperia SOD323 package, 1.7 x 1.25 x 0.95 mm."""
    body = cq.Workplane("XY").box(1.7, 1.25, 0.95, centered=(True, True, False)).translate((0, 0, 0.15)).val()
    leads = [
        cq.Workplane("XY").box(0.8, 0.32, 0.16, centered=(True, True, False)).translate((x, 0, 0)).val()
        for x in (-1.1, 1.1)
    ]
    cq.exporters.export(cq.Compound.makeCompound([body, *leads]), str(OUT / "PESD5V0S1BA_115_SOD323.step"))

def b0505s_1wr3():
    """Approximate MORNSUN 1 W SIP4 module; dimensions from manufacturer mechanical drawing."""
    body = cq.Workplane("XY").box(11.6, 6.0, 10.16, centered=(True,True,False)).translate((0,0,2.0)).val()
    pins = []
    for x in (-3.81,-1.27,1.27,3.81):
        pins.append(cq.Workplane("XY").box(0.5, 0.3, 4.0, centered=(True,True,False)).translate((x,-2.1,-2.0)).val())
    dot = cq.Workplane("XY").sphere(0.27).translate((-4.7,-2.1,12.16)).val()
    cq.exporters.export(cq.Compound.makeCompound([body, *pins, dot]), str(OUT / "B0505S_1WR3_SIP4.step"))

def update_footprint_models():
    pretty = ROOT / "MaxStriX324.pretty"
    ec = pretty / "EC3503_16P_THT.kicad_mod"
    src = ec.read_text(encoding="utf-8")
    src = src.replace("EC3503_16P_THT.wrl", "EC3503_16P_THT.step")
    ec.write_text(src, encoding="utf-8")
    ucc = pretty / "UCC21750_SOIC16W_P1.27mm.kicad_mod"
    src = ucc.read_text(encoding="utf-8")
    mdl = '  (model "${MAXSTRIX_KICAD_LIB}/MaxStriX324.3dshapes/UCC21750_SOIC16W_P1.27mm.step" (offset (xyz 0 0 0)) (scale (xyz 1 1 1)) (rotate (xyz 0 0 0)))\n'
    if "UCC21750_SOIC16W_P1.27mm.step" not in src:
        src = src.rstrip()[:-1] + mdl + ")\n"
        ucc.write_text(src, encoding="utf-8")

ec3503()
ucc21750()
amc1301()
pesd5v0s1ba()
b0505s_1wr3()
for name in ("EC3503_16P_THT.step", "UCC21750_SOIC16W_P1.27mm.step", "AMC1301_DWV_SOIC8.step", "PESD5V0S1BA_115_SOD323.step", "B0505S_1WR3_SIP4.step"):
    path = OUT / name
    solids = cq.importers.importStep(str(path)).solids().vals()
    expected = 6 if name == "B0505S_1WR3_SIP4.step" else (3 if name == "PESD5V0S1BA_115_SOD323.step" else (9 if name == "AMC1301_DWV_SOIC8.step" else 17))
    assert len(solids) == expected, (name, len(solids), expected)
    print(f"Validated {path.name}: {len(solids)} solids, {path.stat().st_size} bytes")
update_footprint_models()

# Separate, colored mechanical model for the measurement transformer.
from generate_etd39_measurement import build_model
build_model(OUT / "ETD39_B66364_Measurement_FlyingLeads_DRAFT.step")
