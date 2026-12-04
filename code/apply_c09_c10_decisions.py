"""Apply confirmed EC-05/06 decisions to submitted XML; preserve original files locally."""
import hashlib
import json
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
EXP=ROOT/'submissions/cvat_export'
BACKUP=ROOT/'raw/c09_c10_before_edge_fixes'
BACKUP.mkdir(parents=True,exist_ok=True)
changes=[]
for name in ('label_c09.xml','label_c10.xml'):
    path=EXP/name
    original=BACKUP/name
    if not original.exists():
        original.write_bytes(path.read_bytes())
    tree=ET.parse(original)
    root=tree.getroot()
    if name=='label_c09.xml':
        target=next(t for t in root.findall('track') if t.get('id')=='3' and t.get('label')=='traffic_light')
        root.remove(target)
        action='EC-05: remove distant traffic_light track 3 (f4-f19), per team decision.'
    else:
        target=next(t for t in root.findall('track') if t.get('id')=='2' and t.get('label')=='lane')
        for shape in list(target):
            if shape.tag=='polyline' and int(shape.get('frame'))>6:
                target.remove(shape)
        end=next(s for s in target.findall('polyline') if s.get('frame')=='6')
        end.set('outside','1');end.set('keyframe','1');end.set('occluded','0')
        action='EC-06: right-side lane track 2 ends at f6 with outside=1; no visible observations after f5.'
    tree.write(path,encoding='utf-8',xml_declaration=True)
    changes.append({'file':str(path.relative_to(ROOT)), 'action':action,'before_sha256':hashlib.sha256(original.read_bytes()).hexdigest(),'after_sha256':hashlib.sha256(path.read_bytes()).hexdigest()})

c09=ET.parse(EXP/'label_c09.xml').getroot()
c10=ET.parse(EXP/'label_c10.xml').getroot()
assert not any(t.get('label')=='traffic_light' for t in c09.findall('track'))
lane=next(t for t in c10.findall('track') if t.get('id')=='2')
assert next(s for s in lane.findall('polyline') if s.get('frame')=='6').get('outside')=='1'
assert not any(int(s.get('frame'))>=6 and s.get('outside')=='0' for s in lane.findall('polyline'))
for name in ('label_c09.xml','label_c10.xml'):
    before=ET.parse(BACKUP/name).getroot()
    after=ET.parse(EXP/name).getroot()
    changed='3' if 'c09' in name else '2'
    for t in before.findall('track'):
        if t.get('id')!=changed:
            other=next(x for x in after.findall('track') if x.get('id')==t.get('id'))
            assert ET.tostring(t)==ET.tostring(other)
log=ROOT/'submissions/qc_fixes_c09_c10.json'
log.write_text(json.dumps({'date':'2026-12-04','basis':'Team decisions confirmed by NguyenManhDung; changes to local submission XML only, not imported to CVAT.','changes':changes},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('PASS: c09 track 3 removed; c10 track 2 outside at f6. Other tracks unchanged. CVAT not modified.')
