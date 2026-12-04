"""Import team frame ZIPs without overwriting differences; build a private contact sheet."""
from pathlib import Path, PurePosixPath
import hashlib
import json
import zipfile
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = Path(__file__).resolve().parents[1]
LAB = ROOT.parent
manifest = []
for package, clips in [('frames (1)-châu.zip', {'c03','c04'}), ('frames (1)-minh.zip', {'c07','c08'}), ('frames_c09_c10.zip', {'c09','c10'})]:
    with zipfile.ZipFile(LAB / package) as archive:
        entries = {}
        for member in archive.namelist():
            p = PurePosixPath(member)
            if len(p.parts) != 3 or p.parts[0] != 'frames' or p.parts[1] not in clips or p.suffix.lower() != '.jpg' or p.name.startswith('._'):
                continue
            entries.setdefault(p.parts[1], []).append(member)
        assert set(entries) == clips
        for clip, members in entries.items():
            assert len(members) == 20
            target = ROOT / 'frames' / clip
            target.mkdir(parents=True, exist_ok=True)
            for i, member in enumerate(sorted(members), 1):
                assert PurePosixPath(member).stem.endswith(f'{i:03d}')
                data = archive.read(member)
                path = target / f'teamA_{clip}_{i:03d}.jpg'
                if path.exists():
                    assert path.read_bytes() == data, f'Conflicting existing frame: {path}'
                else:
                    path.write_bytes(data)
                manifest.append({'zip': package, 'member': member, 'frame': path.relative_to(ROOT).as_posix(), 'sha256': hashlib.sha256(data).hexdigest()})

files = []
for i in range(1,11):
    clip = f'c{i:02d}'
    group = sorted((ROOT / 'frames' / clip).glob('*.jpg'))
    assert len(group) == 20, (clip, len(group))
    assert all(Image.open(p).width == 1280 for p in group)
    files.extend((clip,j,p) for j,p in enumerate(group))

width, height = 2440, 3330
sheet = Image.new('RGB', (width, height), '#f5f7fa')
draw = ImageDraw.Draw(sheet)
font = ImageFont.truetype('C:/Windows/Fonts/arial.ttf', 18)
title = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', 32)
draw.text((22,14),'NHÓM S - 10 CLIP / 200 FRAME / 5 FPS',font=title,fill='#172d45')
draw.text((22,56),'Frame CVAT: f00-f19. Ảnh thu nhỏ được làm mờ toàn ảnh để hạn chế lộ mặt/biển số/GPS.',font=font,fill='#172d45')
for idx,(clip,frame,path) in enumerate(files):
    x=20+(idx%10)*242
    y=95+(idx//10)*160
    with Image.open(path) as im:
        tile=im.convert('RGB').resize((236,133)).filter(ImageFilter.GaussianBlur(3))
    sheet.paste(tile,(x,y))
    draw.text((x,y+135),f'{clip}  f{frame:02d}  ({frame+1:03d})',font=font,fill='#172d45')
sheet.save(ROOT / 'contact_sheet.jpg',quality=92)
output=ROOT / 'raw/frame_import_manifest.json'
output.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
preview=sheet.copy()
preview.thumbnail((1220,1700))
preview.save(ROOT/'raw/contact_sheet_preview.jpg')
print('Imported/verified 120 missing frames; all 200 frames present. Contact sheet: 2440 x 3330.')
