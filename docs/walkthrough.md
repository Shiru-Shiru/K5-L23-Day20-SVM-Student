# Hướng dẫn thực hành Day 20 — Nhóm S

Thời gian: 09:30–13:00 (210 phút). Yêu cầu bài theo `Lab_Day_20.html`; phân công bên dưới là của nhóm. Các lệnh chạy từ thư mục gốc repository. Báo cáo và XML lưu trong `submissions/`.

## 1. Phân vai & Chia 10 clip (200 frame)

### A. Phân vai Round 1 (Kickoff → Task 5)

| Thành viên | MSV | Vai trò | Clip gán | Số frame | Việc phụ trách |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Nguyễn Hồng Sơn | 2A202603098 | Annotator 1 / Data lead | c01, c02 | 40 | Chuẩn bị hai overlap clip; gom nguồn, ghép contact sheet, kiểm dữ liệu và trả lời coach lúc 10:05. |
| Vũ Minh Châu | 2A202603102 | Annotator 2 | c01, c02, c03, c04 | 80 | Chuẩn bị c03–c04; hỗ trợ tìm video Creative Commons; ghi ca khó. |
| Nguyễn Mạnh Dũng | 2A202603197 | Annotator 3 | c01, c02, c05, c06 | 80 | Chuẩn bị c05–c06; cùng Sơn chạy thử pre-label ở Task 2; ghi ca khó. |
| Phạm Hoàng Minh | 2A202603064 | Reviewer / QA | c07, c08 | 40 | Chuẩn bị c07–c08; kiểm chéo clip riêng của Châu và Dũng; chốt team-gold c01–c02. |
| Hoàng Bá Đạt | 2A202603100 | Guideline owner | c09, c10 | 40 | Chuẩn bị c09–c10; viết guideline, quản lý ca khó, form, changelog và Drive/Sheet nhóm. |

Mỗi người giữ video gốc trên máy, tự cắt hai clip bằng `code/cut_my_clips.py` và chia sẻ ảnh qua Drive nhóm. Sơn gom dữ liệu và kiểm tra chung.

Lưu ý khi gán overlap: Sơn, Châu và Dũng làm c01–c02 trên ba task riêng, không trao đổi kết quả đến Task 5. Nếu dùng CVAT local riêng, mỗi người tự tạo task với cùng ảnh, thứ tự frame và `labels.json`; Sơn kiểm tra cấu hình thống nhất. Đây là cách triển khai của nhóm.

### B. Đổi vai ở Round 2 (Task 6)
Đổi vai theo phân công sau:
- Châu → chuyển sang làm Reviewer (adjudicate `team-gold` sau cập nhật v1, chạy `gold_compare.py` & kiểm mẫu ≥ 60 nhãn + `QCD-25…27`).
- Dũng → chuyển sang làm Guideline Owner (rà soát `submissions/changelog.md`, viết `submissions/decision.md`, hoàn thiện slide).
- Sơn, Minh, Đạt → sửa lại các track bị ảnh hưởng trên `c01`, `c02` theo `submissions/guideline_v1.md` và hoàn tất kiểm tra chéo.

## 2. Chuẩn bị trước buổi học (Ở nhà)
1. Mỗi người chuẩn bị ít nhất hai video giao thông Việt Nam khác nhau; mỗi video lấy một đoạn 4 giây, 5 fps, 20 frame:
   - Nguồn hợp lệ: Tự quay (người quay không phải người lái, kẹp giá cố định, quay ngang ≥ 720p), hoặc camera hành trình của người thân (có đồng ý dùng nội bộ), hoặc link YouTube có giấy phép Creative Commons (`CC BY`).
   - Loại bỏ ngay nếu: Quay dọc, tua nhanh, cầm tay rung mạnh, chữ/logo che > 10% khung hình, cảnh tai nạn, video Standard YouTube License, TikTok/Facebook reup không rõ chủ.
   - Ghi sẵn thông tin nguồn (ai quay, ngày, quận/tỉnh, hoặc URL + giấy phép).
2. Cài sẵn `ffmpeg` (kiểm tra `ffmpeg -version`) và `yt-dlp` (nếu tải video CC).
3. Clone sẵn repo nhóm và test chạy `python code/test_examples.py` (phải ra `[PASS]` cả 3 test).
4. Test đăng nhập CVAT của lớp và thư mục Google Drive của nhóm.

## 3. Các bước thực hiện (09:30–13:00)

### 09:30–09:40 (10′) · Kickoff
- Cả nhóm: Chốt 5 vai như bảng 1A; đặt tên nhóm (ví dụ `teamA`).
- Sơn (Data lead): Mở `submissions/sources.csv` và thư mục `raw/` để điều phối.
- Coach: Xem nhanh video mỗi người mang theo (loại ngay video quay dọc hoặc quay khi đang lái xe — vi phạm bị 0/10đ thu thập).

### 09:40–10:05 (25′) · Task 0: Thu thập và chuẩn hoá dữ liệu
> Mốc chốt sổ 10:05: Coach kiểm tra trực tiếp `submissions/sources.csv` và `frames/`. Đủ ≥ 8 clip hợp lệ được làm tiếp; dưới 8 clip phải nhận gói dự phòng (tối đa 3/10 điểm phần thu thập).

- Phút 0–7 (Gom & lọc):
  - Mỗi người chép 2 video đạt chuẩn của mình vào `raw/` (`v01.mp4`…`v10.mp4`).
  - Nếu thiếu video hoặc thiếu loại cảnh, Châu tải bổ sung video Creative Commons bằng `yt-dlp` (ghi nguồn vào `submissions/sources.csv` trước khi tải):
    ```bash
    yt-dlp -f "bv*[height<=1080]" -o raw/v07.mp4 "<URL>"
    ```
- Phút 7–13 (Chọn đoạn & phủ đủ 4 loại cảnh):
  - Cả nhóm rà soát để 10 clip (mỗi clip 4 giây) phủ đủ 4 loại cảnh bắt buộc: `≥ 2` giao lộ có đèn, `≥ 2` đường vạch rõ, `≥ 2` hẻm/vạch mờ/không vạch, `≥ 2` đoạn nhiều biển báo (khuyến khích `≥ 1` clip đêm/mưa).
  - Chọn 2 clip khó nhất (`≥ 1` giao lộ có đèn, `≥ 1` đoạn vạch mờ hoặc xe máy che nhiều) làm `c01`, `c02` (`overlap = yes` trong `submissions/sources.csv`).
- Phút 13–20 (Cắt và kiểm tra):
  - Mỗi người cắt hai clip, mỗi clip 4 giây, 5 fps, 20 frame rộng 1280 px. Điền hai dòng nguồn trong `submissions/sources.csv`; kiểm ảnh mờ, chói và trùng frame. Phân công:
    - Sơn: `c01`, `c02`
    - Châu: `c03`, `c04`
    - Dũng: `c05`, `c06`
    - Minh: `c07`, `c08`
    - Đạt: `c09`, `c10`
    ```bash
    # Cách 1 (đã điền submissions/sources.csv):
    python code/cut_my_clips.py --clips c03 c04 --team teamA

    # Cách 2 (cắt trực tiếp từ file video trên máy):
    python code/cut_my_clips.py --video raw/v03.mp4 --clip c03 --start 00:01:23 --team teamA
    ```
  - Sơn gom ảnh và thông tin nguồn, ghép contact sheet rồi kiểm tra dữ liệu. Mục tiêu là 10 clip, 200 frame; nếu thiếu đến 10:05, xử lý theo mốc chốt ở trên, không chờ đủ 10 clip:
    ```bash
    python code/make_clips.py --contact-sheet-only --out-dir frames --contact-sheet contact_sheet.jpg
    python code/check_dataset.py --sources submissions/sources.csv --frames-dir frames
    ```
  - Cả nhóm xem contact sheet và kết quả kiểm tra. Nguồn, giấy phép và nội dung cần được kiểm trực tiếp; kết quả script không thay thế bước này. Clip chưa có nguồn hợp lệ chưa đưa vào CVAT.
- Phút 20–25 (Tạo task CVAT):
  - Mỗi clip riêng có một task; mỗi overlap clip có ba task ann1, ann2, ann3. Dùng CVAT chung thì Sơn tạo task; dùng local riêng thì mỗi người tự tạo theo cấu hình đã thống nhất.

### 10:05–10:20 (15′) · Task 1: Viết Guideline v0
- Cả nhóm (5′): Xem `contact_sheet.jpg`, liệt kê các phần tử đường xuất hiện và thống nhất chọn 4–5 lớp cốt lõi từ Road v2.0 (`lane`, `road_curb`, `crosswalk`, `drivable`, `traffic_light`, `traffic_sign`, `stop_line`, `road_arrow`, `road_text`). Không gán xe máy, ô tô, người đi bộ.
- Đạt (Guideline owner): Soạn `submissions/guideline_v0.md` (gói gọn 1 trang) gồm:
  - Lớp đã chọn, lý do chọn & thuộc tính bắt buộc (`color`, `group`…).
  - 5 quy tắc video: giữ ID thế nào, xử lý khi bị xe máy che (`occluded`), khi nào kết thúc track, khi nào mở track mới, đổi thuộc tính theo thời gian ra sao.
  - Vùng không gán: chữ giờ, tốc độ, GPS in trên hình, nắp capo, vết bẩn trên kính.
- Cả nhóm: Gán thử ba frame khác nhau theo v0; ghi ít nhất ba dòng còn phân vân vào `submissions/edge_cases.csv`.

### 10:20–10:35 (15′) · Task 2: Chọn và đánh giá Pre-label
- Dũng + Sơn: Chọn 1 model pre-label chạy trên 1 clip riêng có giao lộ (20 frame), import vào CVAT. Nếu model nặng không chạy được (thiếu GPU/thư viện), đổi sang model nhẹ chạy trên CPU (như YOLO bản nhỏ nhất) hoặc gán tay clip đó và ghi rõ trong `submissions/prelabel_report.md`.
- Cả nhóm: Review 10 track đầu tiên, sửa xong export XML và chạy:
  ```bash
  python code/prelabel_acceptance.py --prelabel submissions/cvat_export/prelabel.xml --edited submissions/cvat_export/edited.xml --limit 10
  ```
- Đạt: Điền `submissions/prelabel_report.md` gồm: model đã dùng, số lượng & tỉ lệ giữ / sửa / xoá / bỏ sót, số ID switch trước khi sửa và 3 chỗ model bỏ sót trên cảnh Việt Nam. Chốt phương án dùng pre-label hay gán tay cho Round 1.

Ghi hai dòng lý do chọn phương án Round 1. Khi dùng `--limit 10`, kiểm phạm vi hai XML: script chỉ giới hạn phía pre-label, nên không lấy số missed toàn bộ bản sửa làm số bỏ sót của riêng 10 track.

### 10:35–11:05 (30′) · Task 3: Round 1 gán nhãn độc lập
- Sơn, Châu, Dũng (Annotators):
  1. Gán 2 overlap clip (`c01`, `c02`) trước trên task riêng của mình (tuyệt đối không trao đổi).
  2. Châu tự gán tiếp `c03`, `c04`; Dũng tự gán tiếp `c05`, `c06`.
  3. Dùng keyframe + nội suy (interpolation) của CVAT, chỉ sửa frame lệch; đánh dấu `occluded` khi bị che; đổi `color` đèn đúng tại frame đổi thật (tránh flicker).
  4. Export định dạng CVAT for video 1.1 vào `submissions/cvat_export/` theo mẫu `teamA_c01_ann1.xml` và tự kiểm tra bằng:
     ```bash
     python code/check_tracks.py --xml submissions/cvat_export/teamA_c01_ann1.xml
     ```
- Minh (Reviewer) & Đạt (Guideline owner): Tự gán xong 2 clip của mình (`Minh: c07, c08`; `Đạt: c09, c10`), sau đó Minh kiểm chéo các clip riêng đã xong của Châu, Dũng và ghi lỗi vào `submissions/qc2_sheet.csv`.

### 11:05–11:20 (15′) · Task 4: Đo đồng thuận v0 (IAA)
- Minh + Sơn: Chạy `iaa_video.py` trên 2 overlap clip:
  ```bash
  python code/iaa_video.py --xmls submissions/cvat_export/teamA_c01_ann1.xml submissions/cvat_export/teamA_c01_ann2.xml submissions/cvat_export/teamA_c01_ann3.xml
  python code/iaa_video.py --xmls submissions/cvat_export/teamA_c02_ann1.xml submissions/cvat_export/teamA_c02_ann2.xml submissions/cvat_export/teamA_c02_ann3.xml
  ```
- Đạt: Điền số liệu v0 vào tab *Bảng đồng thuận* trên Google Sheet lớp (kèm loại cảnh của `c01`, `c02`) và `submissions/iaa_report.md`:
  - F1 theo lớp (`IoU ≥ 0.5`), độ lệch đường vạch (đạt khi `≤ 5 px`), Cohen's kappa (`≥ 0.8` tốt, `< 0.6` cần sửa quy tắc), ID switch, Flicker.
- Cả nhóm: Chọn 3 điểm đồng thuận thấp nhất làm đầu vào cho Task 5. *(Lưu ý: nếu F1 > 0.95 bất thường do giữ nguyên pre-label không sửa, cần rà lại ngay).*

Nếu code chưa chạy kịp, tính tay trên 10 frame cách đều (năm frame mỗi clip) và ghi rõ. So v0–v1 trên cùng clip; chỉ so nhóm khác khi cùng loại cảnh.

### 11:20–11:30 (10′) · Nghỉ giải lao

### 11:30–11:50 (20′) · Task 5: Triage bất đồng & Cập nhật Guideline
- Cả nhóm (8′ Triage): Mở từng điểm bất đồng trên `c01`, `c02`, phân loại vào 4 nhóm:
  - (A) Một người gán sai → nhắc rút kinh nghiệm, không đổi guideline.
  - (B) Quy tắc mơ hồ, đọc ra 2 cách → sửa guideline.
  - (C) Hình quá mờ/khó → quy ước "không gán" trong guideline.
  - (D) Lỗi dữ liệu (chữ in, chói nắng, kính bẩn, frame trùng) → ghi vào cột `note` của `submissions/sources.csv` và thêm vào vùng không gán (không đổi clip sau 10:05).
- Đạt + Sơn:
  - Hoàn thiện `submissions/edge_cases.csv` (đủ ≥ 5 ca có clip, frame, mô tả, lựa chọn từng người, phân loại A–D).
  - Nộp ≥ 3 Google Form đề xuất sửa guideline (bắt buộc có bằng chứng clip + frame, quy tắc hiện hành, quy tắc đề xuất, ảnh hưởng số track; ảnh đính kèm phải làm mờ biển số xe, mặt người và che GPS).
- Coach duyệt live (8′): Khi coach trả kết quả (`Approve / Reject / Need info`) trên Sheet, Đạt cập nhật `submissions/guideline_v1.md` và ghi `submissions/changelog.md` (mỗi dòng trỏ đúng mã `cr_id`; tuyệt đối không sửa guideline miệng mà không qua form để tránh bị trừ 5đ).

Cần ít nhất một form được duyệt theo tiêu chí chấm điểm. Ca được duyệt vào Edge Case Registry chung do coach quản lý.

### 11:50–12:10 (20′) · Task 6: Round 2, QA mẫu & Quyết định
- Đổi vai theo bảng 1B.
- Round 2 (8′):
  - Sơn, Minh, Đạt: Sửa lại các track bị ảnh hưởng bởi `submissions/guideline_v1.md` trên `c01`, `c02`.
  - Châu (Reviewer mới): So sánh các bản sửa và chốt 2 file team-gold (`teamA_c01_gold.xml`, `teamA_c02_gold.xml`). Chạy lại `iaa_video.py` để ghi chỉ số v0 → v1 vào `submissions/iaa_report.md`.
- QA mẫu & Kiểm tra dữ liệu (8′):
  - Châu: Lấy mẫu ≥ 60 nhãn từ các clip riêng, chấm theo Phiếu QC 2 mở rộng (`QC1-01…12`, `QC2-13…20`, `QCV-21…24`), ghi vào `submissions/qc2_sheet.csv`.
  - Sơn + Châu: Kiểm tra toàn bộ `submissions/sources.csv`, `frames/` theo `QCD-25…27` và so với team-gold:
    ```bash
    python code/check_dataset.py --sources submissions/sources.csv --frames-dir frames
    python code/gold_compare.py --gold submissions/cvat_export/teamA_c01_gold.xml --ann submissions/cvat_export/teamA_c01_ann1.xml --qc-csv submissions/qc2_sheet.csv --samples 60
    ```
- Quyết định (4′): Dũng (Guideline owner mới) áp quy tắc (`< 60` nhãn → kiểm thêm; `≥ 1` lỗi nặng → Rework trừ `QCD-25` thiếu nguồn → Hold; lỗi chính `> 5%` → Rework; còn ca chờ duyệt → Hold; còn lại → Release) và viết memo 5 dòng vào `submissions/decision.md`.

### 12:10–12:20 (10′) · Task 7: Chuẩn bị Present
- Dũng + cả nhóm: Điền khuôn 5 slide (mỗi slide vài dòng + bảng/biểu đồ; ảnh frame bắt buộc làm mờ biển số, mặt người, che GPS):
  1. Dữ liệu & pre-label (nguồn 10 clip, loại cảnh, clip loại; model & tỉ lệ giữ/sửa/xoá).
  2. Quy trình & phân vai (Round 1 → Round 2).
  3. Đồng thuận v0 → v1 (số liệu cụ thể).
  4. 2 edge case tiêu biểu & kết quả duyệt form.
  5. Quyết định Release / Hold / Rework & 1 bài học.
- Xuất ra `submissions/present.pdf`.

### 12:20–13:00 (40′) · Present, Nộp bài & Cuối buổi
- 12:20–12:50 (30′) Present: Nhóm chủ động giơ tay xung phong trình bày (4′ nói + 1′ hỏi đáp) để nhận +4 điểm cộng (tối đa 6 suất).
- 12:50–13:00 (10′) Kết thúc:
  - Nộp đủ 9 hạng mục lên Google Drive của nhóm (xem checklist dưới).
  - Mỗi cá nhân tự làm Exit ticket (3 câu, 7đ) trên form lớp và Retro (3 câu, 3đ).

## 4. Checklist nộp bài cuối buổi (Google Drive nhóm)
- [ ] `submissions/sources.csv`, `contact_sheet.jpg`, thư mục `frames/` (10 clip × 20 frame; không gửi video gốc qua email)
- [ ] `submissions/guideline_v0.pdf`, `submissions/guideline_v1.pdf` (xuất từ `.md`), `submissions/changelog.md`
- [ ] `submissions/cvat_export/` (đủ XML từng clip + bản từng annotator cho `c01`, `c02` + `team-gold`)
- [ ] `submissions/iaa_report.md` (đủ cả v0 và v1)
- [ ] `submissions/prelabel_report.md`
- [ ] `submissions/edge_cases.csv` (≥ 5 ca) + mã các form đã gửi (≥ 3)
- [ ] `submissions/qc2_sheet.csv` (mẫu ≥ 60 nhãn + mã QCD) + `submissions/decision.md` (memo 5 dòng)
- [ ] `submissions/present.pdf` (đủ 5 slide, ảnh đã làm mờ biển số/mặt người/GPS)
- [ ] `code/` (toàn bộ code trong thư mục `code/`, đã test `python code/test_examples.py`)

## 5. Khi trễ giờ hoặc thiếu dữ liệu
- 10:05 chưa đủ 10 clip: Có ≥ 8 clip hợp lệ (đủ 2 overlap clip) thì làm tiếp và ghi rõ vào `submissions/decision.md`; dưới 8 clip phải nhận gói dự phòng của coach (tối đa 3/10đ thu thập).
- Sau 10:05 không thu thập thêm hoặc thay clip.
- Trễ > 5′ ở Task 3 (Round 1): Bớt số clip riêng, tuyệt đối không cắt 2 overlap clip, Task 4 (IAA) và Task 5 (Triage).
- Kết luận thiếu số liệu / sửa guideline miệng: Mỗi kết luận không kèm số liệu bị trừ 5đ (tối đa −10đ); sửa quy tắc không gửi form bị trừ 5đ.
