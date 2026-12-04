"""Build Day20 submission PDFs and reproduce pre-label evidence from stored XML."""
from __future__ import annotations

import csv
import hashlib
import html
import json
import re
import subprocess
import sys
from pathlib import Path

import fitz
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

ROOT = Path(__file__).resolve().parents[1]
SUB = ROOT / 'submissions'
TMP = ROOT / 'raw/document_build'
TMP.mkdir(parents=True, exist_ok=True)
pdfmetrics.registerFont(TTFont('Arial', 'C:/Windows/Fonts/arial.ttf'))
pdfmetrics.registerFont(TTFont('Arial-Bold', 'C:/Windows/Fonts/arialbd.ttf'))
pdfmetrics.registerFontFamily('Arial', normal='Arial', bold='Arial-Bold', italic='Arial', boldItalic='Arial-Bold')

V1 = '''# Guideline v1 - Nhóm S

Ngày: 04/12/2026. Nhóm tự thảo luận và thống nhất nội bộ; chưa gửi form đề xuất hoặc có bản duyệt coach. Giữ 5 lớp và thuộc tính của Road v2.0 trong labels.json.

## 1. Lớp và thuộc tính
- traffic_light: rectangle; color = red / yellow / green / off / unknown, mutable.
- traffic_sign: rectangle; group = cam / nguy_hiem / hieu_lenh / chi_dan / phu / unknown, immutable.
- lane: polyline; style = solid / dashed / double_solid / double_dashed / unknown; color = white / yellow / unknown, mutable.
- stop_line: polyline. crosswalk: polygon. Hai lớp này không có thuộc tính phụ.

## 2. Hình học và thuộc tính
- Lane và stop_line: đặt đường giữa vạch sơn, kiểm từng keyframe và frame nội suy; mục tiêu độ lệch không quá 5 px. Không lấy bóng hoặc ánh phản chiếu làm vạch.
- Nét đứt dùng dashed, nét liền dùng solid; không đổi thành solid chỉ vì một phần bị xe che. Nếu không đủ căn cứ, dùng unknown và ghi ca khó.
- Crosswalk: polygon theo ranh giới vùng vạch qua đường. Box đèn/biển ôm sát đối tượng nhìn thấy; không gán vật quay lưng hoặc quá mờ để nhận diện.
- Biển chỉ chọn chi_dan khi nhận ra biển chỉ dẫn; giữ unknown nếu chưa xác định được. Không thay unknown hàng loạt chỉ để tăng kappa.

## 3. Năm quy tắc video
1. Dùng Track và keyframe nội suy. Giữ ID cho cùng đối tượng vật lý xuyên suốt clip; không xoá rồi tạo lại ID để sửa hình.
2. EC-03 c02: bỏ phần lane bị che, không nội suy vẽ xuyên vùng không nhìn thấy. Với đối tượng khác bị che tạm: giữ ID và bật occluded; kiểm hình nội suy, không tạo polyline có hai điểm trùng nhau.
3. Đối tượng ra khỏi khung hoặc biến mất đến hết clip: bật outside tại frame đầu tiên biến mất. EC-06 c10: lane bị che đến hết clip, đặt outside từ frame 6.
4. EC-01: lane tách theo từng đoạn vạch vật lý, mỗi đoạn có track riêng và giữ ID qua thời gian. EC-04: tách crosswalk bị che thành các mảnh nhìn thấy. EC-05: bỏ đèn quá xa tại c09 f14. Quy tắc nhóm đã chốt; reviewer chưa xác nhận c01 và còn lỗi QA.
5. Thuộc tính mutable chỉ đổi khi đối tượng thay đổi thật. Kiểm lại mẫu A-B-A; dùng unknown khi không đọc được, không đoán màu đèn.

## 4. Không gán và kiểm tra cuối
Không gán xe, người, chữ in trên video, GPS, logo, capo, kính bẩn hoặc phản chiếu. Ảnh minh chứng phải che mặt, biển số và GPS. Kiểm đủ frame, track ngắn, ID, occluded/outside và thuộc tính trước khi xuất XML. c02 gold được Châu xác nhận; c01 là bản tham chiếu Dũng, chưa được reviewer chốt.

## 5. Phạm vi áp dụng
Thay đổi chi tiết nằm trong changelog.md. Nhóm đã chốt quy tắc cho cả 6 ca EC-01 đến EC-06; ưu tiên review Châu: c01 chưa xác nhận, còn lỗi QA chưa xử lý. Chưa gửi form coach. QA 60 mẫu c03-c10 có 1 lỗi chính và 4 ghi nhận nhẹ theo Châu; kết quả này không xoá bất đồng IAA ở c01/c02.
'''

CHANGELOG = '''# Changelog v0 - v1, Nhóm S

Ngày: 04/12/2026. Cơ sở: nhóm tự bàn guideline, XML v0/v1 và kết quả IAA. Đây là thống nhất nội bộ, không phải bản duyệt coach qua form. Nhóm chưa gửi các form đề xuất mà HTML yêu cầu; không dùng các mã CR trong script làm mã form thật.

| Mục | Ca đối chiếu | Nội dung v1 | Ảnh hưởng thực tế | Form / duyệt |
| --- | --- | --- | --- | --- |
| 01 | EC-02, c01 f5 | Giữ style theo vạch thật; vạch đứt dùng dashed, thiếu căn cứ dùng unknown | Bản cuối c01 Sơn-Dũng có kappa style 1,000 so với 0,000 ở v0 | Chưa gửi form; thống nhất nội bộ |
| 02 | EC-01/03, c01 f6/f8 và c02 f8/f9 | Phân biệt occluded với outside; tránh polyline suy biến; kiểm frame nội suy | c01 Sơn-Dũng lệch 10,49 thành 10,36 px, vẫn trên mục tiêu 5 px; c02 chưa ghép được lane | Chưa gửi form; thống nhất nội bộ |
| 03 | c02, traffic_sign.group | Chỉ chọn chi_dan khi đủ căn cứ; giữ unknown nếu chưa rõ | Bản cuối Sơn-Dũng vẫn kappa group 0,000; chưa giải quyết bất đồng này | Chưa gửi form; thống nhất nội bộ |

| 04 | EC-01/03 | Lane tách từng đoạn; bỏ phần lane bị che tại c02 | Reviewer chưa chốt c01; chưa có phép đo IAA mới | Chưa gửi form; thống nhất nội bộ |
| 05 | EC-04/05 | Tách mảnh crosswalk; bỏ đèn quá xa c09 f14 | EC-05 đã xoá track đèn 3; EC-04 theo kết luận nhóm; không thay thế review QA | Chưa gửi form; thống nhất nội bộ |
| 06 | EC-06 | Lane c10 bị che đến hết clip: outside từ frame 6 | Đã đặt outside=1 tại f6 của track 2, bỏ các hình f7-f19 | Chưa gửi form; thống nhất nội bộ |

Không thay đổi Round 1 XML gốc. Bản v1 và team-gold nằm trong cvat_export/. Đã sửa XML EC-05/06, ghi log tại qc_fixes_c09_c10.json. Ưu tiên review Châu: c01 chưa chốt gold, còn lỗi QA. Quy tắc nhóm và số đo IAA được giữ để đối chiếu. Không tự ghi approved của coach.
'''


def para(text, size=10, leading=None, bold=False, color='#172D45'):
    return Paragraph(text, ParagraphStyle('p', fontName='Arial-Bold' if bold else 'Arial', fontSize=size, leading=leading or size*1.35, textColor=colors.HexColor(color), spaceAfter=5, alignment=TA_LEFT))


def markdown_pdf(source, destination, font_size=9):
    story = []
    for line in source.splitlines():
        if not line.strip():
            continue
        level = len(line) - len(line.lstrip('#'))
        line = line.lstrip('#').strip() if level else line
        line = html.escape(line)
        line = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', line)
        line = re.sub(r'\*([^*]+)\*', r'\1', line)
        line = line.replace('`', '')
        story.append(para(line, 15 if level == 1 else 10.5 if level else font_size, bold=bool(level)))
    doc = SimpleDocTemplate(str(destination), pagesize=A4, leftMargin=32, rightMargin=32, topMargin=25, bottomMargin=25)
    doc.build(story)


def restore_and_measure():
    logdir = SUB / 'prelabel_logs'
    logdir.mkdir(exist_ok=True)
    manifest = {'restored_from_commit': '907a983', 'note': 'Recomputed from restored XML; not a new model inference run.', 'inputs_sha256': {}}
    for clip in ('c01', 'c02'):
        pre = SUB / f'cvat_export/prelabel_{clip}.xml'
        historical = subprocess.check_output(['git', 'show', f'907a983:submissions/cvat_export/prelabel_{clip}.xml'], cwd=ROOT)
        assert pre.read_bytes() == historical
        edited = SUB / f'cvat_export/{clip}_NguyenHongSon.xml'
        command = [sys.executable, '-X', 'utf8', str(ROOT / 'code/prelabel_acceptance.py'), '--prelabel', str(pre), '--edited', str(edited)]
        result = subprocess.run(command, capture_output=True, text=True, encoding='utf-8', check=True)
        (logdir / f'{clip}_acceptance.txt').write_text(result.stdout, encoding='utf-8')
        for path in (pre, edited):
            manifest['inputs_sha256'][path.relative_to(ROOT).as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
    (logdir / 'manifest.json').write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')
    p = SUB / 'prelabel_report.md'
    text = p.read_text(encoding='utf-8')
    text = text.split('\n## Khôi phục và kiểm chứng')[0]
    text += '\n## Khôi phục và kiểm chứng ngày 04/12/2026\n\nHai XML pre-label được khôi phục nguyên byte từ commit `907a983`. Đã chạy lại `code/prelabel_acceptance.py` so với Round 1 của Sơn: c01 Accept/Edit/Delete/Missed = 0/0/5/2; c02 = 0/0/7/3. Log tái tính và SHA256 ở `prelabel_logs/`. Đây là phép đối chiếu XML, không phải chạy lại model; không có log inference gốc. Các track không ghép được không đủ để kết luận mọi đối tượng đều là nhận diện giả. Tổng 12 track pre-label, thấp hơn yêu cầu kiểm 10 track trên một clip.\n'
    p.write_text(text, encoding='utf-8')


def slide(c, number, title, subtitle):
    c.setFillColor(colors.HexColor('#F5F7FA'))
    c.rect(0, 0, 960, 540, fill=1, stroke=0)
    c.setFillColor(colors.HexColor('#172D45'))
    c.setFont('Arial-Bold', 27)
    c.drawString(42, 485, title)
    c.setFont('Arial', 13)
    c.drawString(42, 456, subtitle)
    c.setFillColor(colors.HexColor('#617183'))
    c.setFont('Arial', 10)
    c.drawString(42, 20, 'Nhóm S / Lab Day 20 / 04.12.2026')
    c.drawRightString(918, 20, f'{number}/5')


def put(c, text, x, y, width=870, size=17, bold=False, color='#172D45'):
    p = para(text, size, bold=bold, color=color)
    w, h = p.wrap(width, 450)
    assert y-h >= 42, (text, y, h)
    p.drawOn(c, x, y-h)
    return y-h-12


def slides():
    c = canvas.Canvas(str(SUB / 'present.pdf'), pagesize=(960, 540))
    c.setTitle('Lab Day 20 - Nhóm S')
    slide(c, 1, 'Dữ liệu và thử nghiệm pre-label', '10 clip, 4 giây/clip, 5 fps, 20 frame/clip, rộng 1280 px')
    y = put(c, '200 frame theo kế hoạch nhóm. c01/c02 là overlap, c03-c10 là clip riêng. Cảnh ngày, đêm, giao lộ và vạch bị che.', 42, 418)
    y = put(c, 'Nguồn: YouTube và dashcam người thân. c05/c06 có ghi nhận CC Attribution. c01/c02 không có giấy phép, chưa đủ điều kiện Release.', 42, y)
    y = put(c, 'Pre-label: YOLO11n + SegFormer theo báo cáo chạy. Đã khôi phục XML và tái tính phép đối chiếu với bản Round 1 của Sơn.', 42, y)
    table = Table([[para(x, 15, bold=True) for x in ['Clip', 'Track pre-label', 'Giữ / sửa / xoá', 'Bỏ sót']], *[[para(x, 15) for x in row] for row in [('c01', '5', '0 / 0 / 5', '2'), ('c02', '7', '0 / 0 / 7', '3')]]], colWidths=[140, 200, 270, 250])
    table.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#DEE7F0')),('BOTTOMPADDING',(0,0),(-1,-1),8),('TOPPADDING',(0,0),(-1,-1),8)]))
    _, h = table.wrap(870, 200)
    table.drawOn(c, 42, y-h)
    put(c, 'Nguồn: sources.csv, prelabel_logs/. Số liệu theo track, chưa đo thời gian sửa.', 42, y-h-12, size=11)
    c.showPage()
    slide(c, 2, 'Quy trình và phân vai', 'Mỗi người gán clip riêng, ba annotator gán độc lập c01/c02')
    y = 418
    for text in ['Sơn: Data Lead và annotator 1. Châu: annotator 2, c03/c04. Dũng: annotator 3, c05/c06.', 'Minh: QA Round 1 và c07/c08. Đạt: guideline Round 1 và c09/c10.', 'Round 1: chuẩn bị nguồn, thử pre-label, gán độc lập và ghi ca khó. Giữ XML gốc để đo IAA.', 'Round 2: nhóm thống nhất quy tắc, sửa nhãn và xuất v1. Châu xác nhận c02 gold. c01 chưa được reviewer chốt.', 'Châu kiểm 60 mẫu c03-c10: 1 lỗi chính, 4 ghi nhận nhẹ. Dũng tổng hợp quyết định và báo cáo. Các XML hiện có được nhóm xác nhận là bản cuối.']:
        y = put(c, text, 42, y)
    c.showPage()
    slide(c, 3, 'Đồng thuận v0 và v1', 'So sánh đủ ba cặp trên c01/c02; bảng dưới là cặp Sơn-Dũng')
    rows = [['Chỉ số', 'c01 v0 / v1', 'c02 v0 / v1'], ['F1 tổng', '0,205 / 0,217', '0,615 / 0,610'], ['Lệch lane (px)', '10,49 / 10,36', 'N/A / N/A'], ['Kappa style', '0,000 / 1,000', 'N/A / N/A'], ['Kappa group', 'N/A / N/A', '1,000 / 0,000']]
    t = Table([[para(x, 17, bold=i==0) for x in row] for i,row in enumerate(rows)], colWidths=[310, 275, 275])
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#DEE7F0')),('TOPPADDING',(0,0),(-1,-1),9),('BOTTOMPADDING',(0,0),(-1,-1),9)]))
    _,h=t.wrap(860,350); t.drawOn(c,42,418-h)
    y=put(c,'Lane vẫn chưa đạt mục tiêu ≤5 px. N/A: không có lane ghép được, không phải lệch 0 px. Kappa style cải thiện nhưng bất đồng hình học còn lớn.',42,418-h-16,size=16)
    put(c,'Nguồn: iaa_report.md, iaa_round1/, iaa_round2/. Ghép polyline trong 15 px; IoU ≥0,5.',42,y,size=11)
    c.showPage()
    slide(c,4,'Hai ca khó và cách nhóm xử lý','Nhóm tự bàn guideline, chưa gửi form đề xuất hoặc có duyệt coach qua form')
    y=put(c,'EC-02 / c01 f5: vạch đứt bị che gây khác style',42,418,bold=True)
    y=put(c,'Thống nhất đọc style từ vạch thật, không đổi dashed thành solid vì xe che. Kappa style Sơn-Dũng tăng từ 0 lên 1.',42,y)
    y=put(c,'EC-01/03 / c01-c02: che tạm và tách/nối lane',42,y,bold=True)
    y=put(c,'Nhóm chốt tách lane theo từng đoạn và bỏ phần lane bị che tại c02. c01 hiện lệch 10,36 px là số đo trước kết luận mới; reviewer chưa chốt c01 gold. Giữ nguyên số đo IAA, không suy ra đã đạt hình học.',42,y)
    y=put(c,'Đã chốt 6 ca: crosswalk tách mảnh, bỏ đèn quá xa, lane c10 outside từ f6. Quy tắc nhóm đã chốt; reviewer chưa xác nhận c01 và còn lỗi QA. Chưa gửi ≥3 form theo HTML.',42,y,color='#A62D25',size=16)
    put(c,'Nguồn: edge_cases.csv, changelog.md và XML v0/v1. Không dùng ảnh frame có mặt/biển số.',42,y,size=11)
    c.showPage()
    slide(c,5,'Quyết định hiện tại: Hold','Theo review Châu: còn lỗi QA, c01 chưa chốt gold và c01/c02 thiếu giấy phép')
    y=put(c,'QA Châu: 60 mẫu c03-c10. Lỗi chính 1/60 = 1,67%: c08 crosswalk sai kiểu hình. Có thêm 4 ghi nhận nhẹ về track, hình học và thuộc tính.',42,418)
    y=put(c,'Hold: c01/c02 không có giấy phép; c01 gold chưa chốt và các lỗi QA chưa xử lý. c02 gold được Châu xác nhận. Nhóm dùng thảo luận nội bộ thay form.',42,y,bold=True)
    y=put(c,'Tiếp theo: sửa crosswalk c08, xử lý 4 ghi nhận nhẹ, chốt c01 với Châu và kiểm lại mẫu sau sửa c09/c10.',42,y)
    y=put(c,'Bài học: thống nhất cách tách/nối đoạn vạch trước khi gán. Kappa thuộc tính cao chưa bảo đảm hình học đồng thuận.',42,y)
    put(c,'Nguồn: qc2_sheet.csv, decision.md, sources.csv. Số liệu và mức lỗi giữ theo reviewer, chưa tái kiểm sau sửa.',42,y,size=11)
    c.save()


def main():
    (SUB / 'guideline_v1.md').write_text(V1, encoding='utf-8')
    (SUB / 'changelog.md').write_text(CHANGELOG, encoding='utf-8')
    restore_and_measure()
    markdown_pdf((SUB / 'guideline_v0.md').read_text(encoding='utf-8'), SUB / 'guideline_v0.pdf', 8.2)
    markdown_pdf(V1, SUB / 'guideline_v1.pdf', 8.2)
    slides()
    for filename in ('guideline_v0.pdf', 'guideline_v1.pdf', 'present.pdf'):
        doc=fitz.open(SUB / filename)
        print(filename, len(doc), 'pages')
        assert len(doc) == (5 if filename=='present.pdf' else 1)
        for i,page in enumerate(doc):
            assert len(page.get_text()) > 300
            page.get_pixmap(matrix=fitz.Matrix(1.15,1.15)).save(TMP / f'{Path(filename).stem}_{i+1}.png')


if __name__ == '__main__':
    main()
