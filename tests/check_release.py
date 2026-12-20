"""Verify the saved sample workbook values using only the Python standard library."""
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as ET
from math import pi, isclose, ceil
import csv
root = Path(__file__).resolve().parent.parent
ns = {'s':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
names = ['Summary','Steel MTO','Paint MTO','Cost Estimate','Guide']
with ZipFile(root / 'SteelFab_Toolkit.xlsx') as z:
    sheets = {name: ET.fromstring(z.read(f'xl/worksheets/sheet{i}.xml')) for i,name in enumerate(names, 1)}
def value(sheet, cell):
    node = sheets[sheet].find(f'.//s:c[@r="{cell}"]/s:v', ns)
    assert node is not None, f'{sheet}:{cell} missing cached value'
    return float(node.text)
def check(sheet, cell, target):
    actual = value(sheet,cell)
    assert isclose(actual,target,rel_tol=1e-8,abs_tol=1e-8), (sheet,cell,actual,target)
mass = [1000*10*.00785*2*4, (150*100-138*88)*.00785*6*10, (2*200*12+(300-24)*8)*.00785*9*4, pi/4*(114.3**2-(114.3-2*6.3)**2)*.00785*6*8]
areas = [2*(1000+10)/1000*2*4,2*(150+100)/1000*6*10,(4*200+2*300-2*8)/1000*9*4,pi*114.3/1000*6*8]
for i,(m,a) in enumerate(zip(mass,areas),8):
    check('Steel MTO',f'M{i}',m)
    check('Steel MTO',f'N{i}',a)
litres = [sum(areas)*dft/1000/solids/.8 for dft,solids in [(80,.65),(150,.75),(60,.6)]]
packs = [ceil(l/20) for l in litres]
paintcost = sum(p*20*rate for p,rate in zip(packs,[18,22,24]))
directcost = sum(mass)/1000*(3200+1500)+paintcost+2*500+250
for i,(l,p) in enumerate(zip(litres,packs),8):
    check('Paint MTO',f'J{i}',l)
    check('Paint MTO',f'K{i}',p)
check('Summary','C12',sum(mass))
check('Summary','C13',sum(mass)/1000)
check('Summary','C14',sum(areas))
check('Summary','C15',sum(litres))
check('Summary','C16',sum(packs)*20)
check('Summary','C18',directcost*1.05)
assert not any(c.get('t')=='e' for tree in sheets.values() for c in tree.findall('.//s:c',ns)), 'Cached Excel formula error found'
print('Sample steel, paint, cost, summary and cached-error tests passed.')
