# K5-L23-Day20-SVM-Student — Lab Ngày 20: Xưởng nhãn video Road/SVM

Repository hỗ trợ nhóm thực hành (4–5 thành viên) thực hiện quy trình gán nhãn video giao thông Việt Nam: thu thập & chuẩn hoá dữ liệu, pre-label, gán độc lập trên CVAT, đo đồng thuận (IAA), triage & cập nhật guideline, QA mẫu và ra quyết định `Release / Hold / Rework`.

> **Lưu ý bảo mật & quyền riêng tư:** Thư mục `raw/` và `frames/` đã được đưa vào `.gitignore`. Không push video gốc hoặc ảnh chưa làm mờ biển số, mặt người, toạ độ GPS lên GitHub công khai; dữ liệu hình ảnh chỉ lưu trên thư mục Drive của lớp.

## 1. Yêu cầu môi trường
- **Python 3.8+** (chỉ dùng thư viện chuẩn, không cần cài thêm package).
- **`ffmpeg`** (và `ffprobe` đi kèm) có sẵn trong `PATH`. Kiểm tra bằng `ffmpeg -version`.
- *(Tuỳ chọn)* `yt-dlp` nếu nhóm tải video Creative Commons từ YouTube.

## 2. Cấu trúc thư mục
```text
K5-L23-Day20-SVM-Student/
├── raw/                        # Video gốc v01.mp4 ... v10.mp4 (gitignored)
├── frames/                     # 10 clip × 20 frame JPG 1280px (gitignored)
├── labels.json                 # Bộ 5 nhãn Road v2.0 chuẩn cho CVAT (Raw JSON)
├── docs/                       # Tài liệu hướng dẫn dùng chung
│   └── walkthrough.md          # Hướng dẫn thực hành từng bước
├── code/                       # Code Python nhóm tự viết (Mục 11)
│   ├── cvat_utils.py
│   ├── cut_my_clips.py         # Script để từng thành viên tự cắt 2 video của mình
│   ├── make_clips.py           # Cắt toàn bộ hoặc ghép contact_sheet.jpg (--contact-sheet-only)
│   ├── check_dataset.py
│   ├── run_prelabel.py         # Chạy YOLO + SegFormer xuất CVAT video 1.1 XML
│   ├── prelabel_acceptance.py
│   ├── iaa_video.py
│   ├── check_tracks.py
│   ├── gold_compare.py
│   └── test_examples.py        # Test kiểm chứng F1 & flicker trên ví dụ tính tay
└── submissions/                # Toàn bộ file cần điền và nộp bài
    ├── cvat_export/            # File XML xuất từ CVAT (CVAT for video 1.1)
    ├── sources.csv             # Danh sách nguồn & giấy phép 10 clip
    ├── edge_cases.csv          # Nhật ký ca khó (≥ 5 ca)
    ├── qc2_sheet.csv           # Phiếu kiểm tra chất lượng QC 2 mở rộng
    ├── guideline_v0.md         # Bộ hướng dẫn v0 (1 trang)
    ├── guideline_v1.md         # Bộ hướng dẫn v1 sau triage
    ├── changelog.md            # Nhật ký thay đổi v0 → v1 (trỏ tới CR ID)
    ├── prelabel_report.md      # Báo cáo đánh giá pre-label (Task 2)
    ├── iaa_report.md           # Báo cáo đồng thuận v0 và v1 (Task 4 & 6)
    └── decision.md             # Memo quyết định Release / Hold / Rework (5 dòng)
```

[Hướng dẫn thực hành](docs/walkthrough.md). Các lệnh trong tài liệu chạy từ thư mục gốc repository. Sản phẩm nộp bài nằm trong `submissions/`.

## 3. Hướng dẫn chạy các script

### Kiểm chứng code trên ví dụ tính tay (Mục 11)
```bash
python code/test_examples.py
```

### Task 0: Từng thành viên tự cắt 2 clip & kiểm tra dữ liệu
```bash
# Cách 1 (khuyên dùng): Mỗi người tự cắt 2 clip của mình theo clip_id trong sources.csv
python code/cut_my_clips.py --clips c03 c04 --team teamA

# Cách 2: Cắt trực tiếp từ 1 file video trên máy (không cần đợi điền sources.csv)
python code/cut_my_clips.py --video raw/v03.mp4 --clip c03 --start 00:01:23 --team teamA

# Sau khi cả 5 người cắt xong đủ c01..c10, ghép contact_sheet.jpg từ frames/
python code/make_clips.py --contact-sheet-only --out-dir frames --contact-sheet contact_sheet.jpg

# Kiểm tra quy cách dữ liệu (QCD-25, QCD-27): đủ 10×20 frame, kích thước, tên, frame trùng, sources.csv
python code/check_dataset.py --sources submissions/sources.csv --frames-dir frames
```

### Task 2: Đánh giá Pre-label
```bash
# So sánh file pre-label với file đã sửa (CVAT for video 1.1 XML)
python code/prelabel_acceptance.py --prelabel submissions/cvat_export/prelabel_c01.xml --edited submissions/cvat_export/edited_c01.xml
```

### Task 3 & 6: Tự kiểm tra lỗi video (QCV-21…24)
```bash
# Kiểm tra ID switch, flicker, hình học giật > 10px, vòng đời track / occluded
python code/check_tracks.py --xml submissions/cvat_export/teamA_c01_ann1.xml
```

### Task 4 & 6: Đo đồng thuận giữa các annotator (IAA)
```bash
# Tính F1 (IoU >= 0.5), độ lệch polyline (px), Cohen's kappa, ID switch, flicker
python code/iaa_video.py --xmls submissions/cvat_export/teamA_c01_ann1.xml submissions/cvat_export/teamA_c01_ann2.xml submissions/cvat_export/teamA_c01_ann3.xml
```

### Task 6: So sánh với team-gold & gợi ý Release / Hold / Rework
```bash
python code/gold_compare.py --gold submissions/cvat_export/teamA_c01_gold.xml --ann submissions/cvat_export/teamA_c01_ann1.xml --qc-csv submissions/qc2_sheet.csv --samples 60
```
