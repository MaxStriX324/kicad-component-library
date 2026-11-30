"""Approximate ETD39 mechanical assembly, TDK B66364, not manufacturer CAD."""
from pathlib import Path
import cadquery as cq
NAME = 'ETD39_B66364_Measurement_FlyingLeads_DRAFT'

def build_model(path):
    assembly = cq.Assembly(name=NAME)
    ferrite = cq.Color(0.20,0.21,0.23)
    plastic = cq.Color(0.11,0.11,0.12)
    copper = cq.Color(0.65,0.32,0.11)
    metal = cq.Color(0.75,0.76,0.78)
    def box(x,y,z,at):
        return cq.Workplane('XY').box(x,y,z,centered=(True,True,True)).translate(at)
    assembly.add(box(46.8,44.6,4,(0,0,2)),name='base',color=plastic)
    for i,x in enumerate((-20.5,20.5)):
        assembly.add(box(7,43,34,(x,0,21)),name=f'yoke_{i}',color=ferrite)
    for i,y in enumerate((-18.0,18.0)):
        assembly.add(box(34,7,30,(0,y,21)),name=f'outer_leg_{i}',color=ferrite)
    assembly.add(cq.Workplane('YZ').circle(12.8).extrude(25.7/2,both=True).translate((0,0,20)),name='winding_envelope',color=copper)
    for i,x in enumerate((-14,14)):
        assembly.add(cq.Workplane('YZ').circle(14.55).extrude(1.2/2,both=True).translate((x,0,20)),name=f'flange_{i}',color=plastic)
    for row,x in enumerate((-15.24,15.24)):
        for col in range(8):
            y=round(-17.78+col*5.08,2)
            assembly.add(box(.8,.8,6.5,(x,y,-1.25)),name=f'pin_{row}_{col}',color=metal)
    assembly.save(str(path),exportType='STEP')
    solids=cq.importers.importStep(str(path)).solids().vals()
    assert len(solids)==24, (len(solids),path)
    print(f'{path}: {len(solids)} solids, {Path(path).stat().st_size} bytes')
