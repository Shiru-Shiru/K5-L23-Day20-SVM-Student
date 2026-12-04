# Walkthrough Thực Hành Lab Ngày 20 (Nhóm 5 Thành Viên)

Tài liệu hướng dẫn từng bước cho nhóm **5 người** thực hiện trọn vẹn quy trình **Xưởng nhãn video Road/SVM** (09:30–13:00, 210 phút), bám sát repo `K5-L23-Day20-SVM-Student`.

---

## 1. Phân vai & Chia 10 clip (200 frame)

### A. Phân vai Round 1 (Kickoff → Task 5)

| Thành viên | Vai trò (Round 1) | Clip phụ trách | Nhiệm vụ xuyên suốt |
| :--- | :--- | :--- | :--- |
| **Mem 1** | **Annotator 1 + Data Lead** | `c01`, `c02` (overlap) + `c03`, `c04` (riêng) = **80 frame** | Điều phối Task 0: tự cắt `c01–c02`, giữ `sources.csv`, ghép `contact_sheet.jpg` (`make_clips.py --contact-sheet-only`) & chạy `check_dataset.py`, tạo task CVAT, giải trình nguồn với coach lúc 10:05. Gán độc lập 4 clip. |
| **Mem 2** | **Annotator 2** | `c01`, `c02` (overlap) + `c05`, `c06` (riêng) = **80 frame** | Hỗ trợ lọc/tải video Creative Commons (nếu thiếu) ở Task 0; gán độc lập 4 clip; ghi nhận edge case. |
| **Mem 3** | **Annotator 3** | `c01`, `c02` (overlap) + `c07`, `c08` (riêng) = **80 frame** | Hỗ trợ kiểm tra chất lượng frame & chạy pre-label thử nghiệm ở Task 2; gán độc lập 4 clip; ghi nhận edge case. |
| **Mem 4** | **Reviewer / QA** | `c09` (riêng) = **20 frame** | Gán `c09`; kiểm chéo clip riêng của các Annotator (ghi mã lỗi QC); chốt **team-gold** cho `c01`, `c02`; chủ trì kiểm mẫu ≥ 60 nhãn & `QCD-25…27` ở Task 6. |
| **Mem 5** | **Guideline Owner** | `c10` (riêng) = **20 frame** | Gán `c10`; soạn `guideline_v0.md` (1 trang), quản lý `edge_cases.csv`, gửi Google Form đề xuất, cập nhật `guideline_v1.md` + `changelog.md`, quản lý thư mục Drive & Sheet nhóm. |

> **Quy tắc bất di bất dịch:** Khi gán **2 overlap clip (`c01`, `c02`)** ở Round 1, Mem 1, 2, 3 làm trên **3 task CVAT riêng biệt** (ví dụ `teamA_c01_ann1`, `ann2`, `ann3`) và **tuyệt đối không trao đổi với nhau** cho đến Task 5.

### B. Đổi vai ở Round 2 (Task 6)
Để mọi thành viên nhìn dữ liệu từ góc độ khác:
- **Mem 2** → chuyển sang làm **Reviewer** (adjudicate `team-gold` sau cập nhật v1, chạy `gold_compare.py` & kiểm mẫu QA).
- **Mem 3** → chuyển sang làm **Guideline Owner** (rà soát `changelog.md`, chốt `decision.md`, hoàn thiện slide).
- **Mem 1, Mem 4, Mem 5** → đảm nhận việc sửa lại các track bị ảnh hưởng trên `c01`, `c02` theo `guideline_v1.md` và hoàn tất kiểm tra chéo.

---

## 2. Chuẩn bị trước buổi học (Ở nhà)
1. **Mỗi thành viên mang sẵn ≥ 2 video giao thông VN** đạt chuẩn:
   - Tự quay (**người quay không phải người lái**, kẹp giá cố định, quay ngang ≥ 720p), hoặc camera hành trình của người thân (có đồng ý dùng nội bộ), hoặc link YouTube giấy phép **Creative Commons**.
   - Ghi sẵn thông tin nguồn (ai quay, ngày, quận/tỉnh, hoặc URL + giấy phép).
2. Cài sẵn `ffmpeg` (kiểm tra `ffmpeg -version`) và `yt-dlp` (nếu tải video CC).
3. Test đăng nhập CVAT của lớp và thư mục Google Drive của nhóm.

---

## 3. Quy trình chi tiết từng giai đoạn (09:30–13:00)

### 09:30–09:40 (10′) · Kickoff
- **Cả nhóm:** Chốt 5 vai như bảng trên; đặt tên nhóm (ví dụ `teamA`).
- **Mem 1 (Data lead):** Mở `sources.csv` và thư mục `raw/` để chuẩn bị gom video.
- **Coach:** Xem nhanh video mỗi người mang theo (loại ngay video quay dọc hoặc quay khi đang lái xe).

---

### 09:40–10:05 (25′) · Task 0: Thu thập và chuẩn hoá dữ liệu
> **Mốc chốt sổ 10:05:** Coach kiểm tra trực tiếp `sources.csv` và `frames/`. Đủ ≥ 8 clip hợp lệ được làm tiếp; dưới 8 clip phải nhận gói dự phòng (tối đa 3/10 điểm phần thu thập).

- **Phút 0–7 (Gom & lọc):**
  - Cả nhóm chép video đạt chuẩn vào `raw/` (`v01.mp4`…`v10.mp4`).
  - Nếu thiếu video hoặc thiếu loại cảnh, **Mem 2** tải bổ sung video Creative Commons bằng `yt-dlp` (ghi nguồn vào `sources.csv` **trước** khi tải):
    ```bash
    yt-dlp -f "bv*[height<=1080]" -o raw/v07.mp4 "<URL>"
    ```
- **Phút 7–13 (Chọn đoạn & phủ đủ 4 loại cảnh):**
  - **Mem 1 + Mem 3** chọn mỗi video **1 đoạn 4 giây** rõ mặt đường, đảm bảo 10 clip có đủ: ≥ 2 giao lộ có đèn, ≥ 2 đường vạch rõ, ≥ 2 hẻm/vạch mờ/không vạch, ≥ 2 đoạn nhiều biển báo.
  - Chọn **2 clip khó nhất** (≥ 1 giao lộ có đèn, ≥ 1 đoạn vạch mờ hoặc xe máy che nhiều) làm `c01`, `c02` (`overlap = yes`).
- **Phút 13–20 (Mỗi người tự hoàn thành trọn vẹn 2 clip của mình rồi mới đi tiếp):**
  - **Nguyên tắc:** Không dồn việc cho Data lead. **Từng thành viên (5/5 người) phải tự làm xong 2 clip của mình** (chọn đoạn 4s → chạy `cut_my_clips.py` xuất 20 frame/clip → điền đủ 2 dòng của mình vào `sources.csv` → tự kiểm tra không mờ/chói/trùng frame):
    - **Mem 1:** `c01`, `c02`
    - **Mem 2:** `c03`, `c04`
    - **Mem 3:** `c05`, `c06`
    - **Mem 4:** `c07`, `c08`
    - **Mem 5:** `c09`, `c10`
    ```bash
    # Ví dụ Mem 2 tự cắt c03 và c04 (hoặc dùng --video raw/v03.mp4 --clip c03 --start 00:01:23)
    python code/cut_my_clips.py --clips c03 c04 --team teamA
    ```
  - **Điều kiện qua bước (bắt buộc):** Chỉ sau khi **cả 5 người đều hoàn thành đủ 2 clip** (tổng 10 clip = 200 frame) và cập nhật `sources.csv`, **Mem 1 (Data lead)** mới ghép `contact_sheet.jpg` và chạy kiểm tra tổng:
    ```bash
    python code/make_clips.py --contact-sheet-only --out-dir frames --contact-sheet contact_sheet.jpg
    python code/check_dataset.py --sources sources.csv --frames-dir frames
    ```
  - Khi `check_dataset.py` báo `[PASS]` và cả nhóm duyệt nhanh `contact_sheet.jpg` xong mới chuyển sang **Task 1**.
- **Phút 20–25 (Tạo task CVAT):**
  - **Mem 1** tạo 1 task CVAT cho mỗi clip riêng (`c03`–`c10`), và **3 task riêng biệt** cho mỗi overlap clip (`teamA_c01_ann1`, `ann2`, `ann3`; tương tự `c02`).

---

### 10:05–10:20 (15′) · Task 1: Viết Guideline v0
- **Cả nhóm (5′):** Xem `contact_sheet.jpg`, liệt kê các phần tử đường và thống nhất chọn **4–5 lớp cốt lõi** từ Road v2.0 (ghi rõ lý do).
- **Mem 5 (Guideline owner):** Soạn `guideline_v0.md` (gói gọn 1 trang) gồm:
  - Lớp đã chọn & thuộc tính bắt buộc (`color`, `group`…).
  - 5 quy tắc video: giữ ID, xử lý bị xe máy che (`occluded`), kết thúc track, mở track mới, đổi thuộc tính theo thời gian.
  - **Vùng không gán:** chữ giờ, tốc độ, GPS in trên hình, nắp capo, vết bẩn trên kính.
- **Mem 1, 2, 3, 4:** Mỗi người gán thử 1 frame khó trên CVAT theo v0; ghi ít nhất **3 dòng** còn phân vân vào `edge_cases.csv`.

---

### 10:20–10:35 (15′) · Task 2: Chọn và đánh giá Pre-label
- **Mem 3 + Mem 1:** Chọn 1 model pre-label chạy trên **1 clip riêng có giao lộ** (20 frame), import vào CVAT. Nếu model không chạy được, đổi sang model nhẹ hơn chạy được trên CPU (ví dụ YOLO bản nhỏ nhất) hoặc gán tay clip đó và ghi rõ trong báo cáo.
- **Cả nhóm:** Review **10 track đầu tiên**, sửa xong export XML và chạy:
  ```bash
  python code/prelabel_acceptance.py --prelabel cvat_export/prelabel.xml --edited cvat_export/edited.xml --limit 10
  ```
- **Mem 5:** Ghi kết quả giữ / sửa / xoá / bỏ sót, số ID switch trước khi sửa và **3 chỗ model bỏ sót trên cảnh Việt Nam** vào `prelabel_report.md`. Chốt dùng model hay gán tay cho Round 1.

---

### 10:35–11:05 (30′) · Task 3: Round 1 gán nhãn độc lập
- **Mem 1, 2, 3 (Annotators):**
  1. Gán **2 overlap clip (`c01`, `c02`) trước** trên task riêng của mình (không trao đổi).
  2. Gán tiếp 2 clip riêng được giao.
  3. Dùng **keyframe + nội suy (interpolation)** của CVAT, chỉ sửa frame lệch; đánh dấu `occluded` khi bị che; đổi `color` đèn đúng tại frame đổi thật.
  4. Export định dạng **CVAT for video 1.1** vào `cvat_export/` (ví dụ `teamA_c01_ann1.xml`) và tự kiểm bằng:
     ```bash
     python code/check_tracks.py --xml cvat_export/teamA_c01_ann1.xml
     ```
- **Mem 4 (Reviewer) & Mem 5 (Guideline owner):** Gán xong clip riêng của mình (`c09`, `c10`), sau đó **Mem 4** kiểm chéo các clip riêng đã xong của Mem 1–3 và ghi lỗi vào `qc2_sheet.csv`.

---

### 11:05–11:20 (15′) · Task 4: Đo đồng thuận v0 (IAA)
- **Mem 4 + Mem 1:** Chạy `iaa_video.py` trên 2 overlap clip:
  ```bash
  python code/iaa_video.py --xmls cvat_export/teamA_c01_ann1.xml cvat_export/teamA_c01_ann2.xml cvat_export/teamA_c01_ann3.xml
  python code/iaa_video.py --xmls cvat_export/teamA_c02_ann1.xml cvat_export/teamA_c02_ann2.xml cvat_export/teamA_c02_ann3.xml
  ```
- **Mem 5:** Điền số liệu v0 (F1, độ lệch polyline, Cohen's kappa, ID switch, flicker) vào tab *Bảng đồng thuận* trên Google Sheet lớp và `iaa_report.md`.
- **Cả nhóm:** Chọn **3 điểm đồng thuận thấp nhất** làm đầu vào cho Task 5.

---

### 11:20–11:30 (10′) · Nghỉ giải lao

---

### 11:30–11:50 (20′) · Task 5: Triage bất đồng & Cập nhật Guideline
- **Cả nhóm (8′ Triage):** Mở từng điểm bất đồng trên `c01`, `c02`, phân loại vào 4 nhóm:
  - **(A)** Một người gán sai → nhắc rút kinh nghiệm, không đổi guideline.
  - **(B)** Quy tắc mơ hồ → cần sửa guideline.
  - **(C)** Hình quá mờ/khó → quy ước "không gán" trong guideline.
  - **(D)** Lỗi dữ liệu (chữ in, chói nắng, kính bẩn, frame trùng) → ghi vào cột `note` của `sources.csv` và thêm vào vùng không gán (**không đổi clip** sau 10:05).
- **Mem 5 + Mem 1:**
  - Hoàn thiện `edge_cases.csv` (đủ **≥ 5 ca**).
  - Nộp **≥ 3 Google Form** đề xuất sửa guideline (nhớ **làm mờ biển số xe, mặt người và che GPS** trên ảnh bằng chứng đính kèm).
- **Coach duyệt live (8′):** Khi coach trả kết quả (`Approve / Reject / Need info`) trên Sheet, **Mem 5** cập nhật `guideline_v1.md` và ghi `changelog.md` (mỗi dòng trỏ đúng mã `cr_id`).

---

### 11:50–12:10 (20′) · Task 6: Round 2, QA mẫu & Quyết định
- **Đổi vai** theo bảng mục 1B.
- **Round 2 (8′):**
  - **Mem 1, 4, 5:** Sửa lại các track bị ảnh hưởng bởi `guideline_v1.md` trên `c01`, `c02`.
  - **Mem 2 (Reviewer mới):** So sánh các bản sửa và chốt 2 file **team-gold** (`teamA_c01_gold.xml`, `teamA_c02_gold.xml`). Chạy lại `iaa_video.py` để ghi chỉ số **v0 → v1** vào `iaa_report.md`.
- **QA mẫu & Kiểm tra dữ liệu (8′):**
  - **Mem 2:** Lấy mẫu **≥ 60 nhãn** từ các clip riêng, chấm theo Phiếu QC 2 mở rộng (`QC1-01…12`, `QC2-13…20`, `QCV-21…24`), ghi vào `qc2_sheet.csv`.
  - **Mem 1 + Mem 2:** Kiểm tra toàn bộ `sources.csv`, `frames/` theo `QCD-25…27` và so với team-gold:
    ```bash
    python code/check_dataset.py --sources sources.csv --frames-dir frames
    python code/gold_compare.py --gold cvat_export/teamA_c01_gold.xml --ann cvat_export/teamA_c01_ann1.xml --qc-csv qc2_sheet.csv --samples 60
    ```
- **Quyết định (4′):** **Mem 3 (Guideline owner mới)** tổng hợp số liệu và viết memo 5 dòng vào `decision.md` (`Release / Hold / Rework`).

---

### 12:10–12:20 (10′) · Task 7: Chuẩn bị Present
- **Mem 3 + cả nhóm:** Điền khuôn **5 slide** (ngắn gọn, ưu tiên bảng/số liệu; **ảnh frame bắt buộc làm mờ biển số, mặt người, che GPS**):
  1. Dữ liệu & pre-label (nguồn 10 clip, loại cảnh, clip loại; model & tỉ lệ giữ/sửa/xoá).
  2. Quy trình & phân vai (Round 1 → Round 2).
  3. Đồng thuận v0 → v1 (số liệu cụ thể).
  4. 2 edge case tiêu biểu & kết quả duyệt form.
  5. Quyết định Release / Hold / Rework & 1 bài học.
- Xuất ra `present.pdf`.

---

### 12:20–13:00 (40′) · Present, Nộp bài & Cuối buổi
- **12:20–12:50 (30′) Present:** Nhóm chủ động giơ tay xung phong trình bày (4′ nói + 1′ hỏi đáp) để nhận **+4 điểm cộng** (tối đa 6 suất).
- **12:50–13:00 (10′) Kết thúc:**
  - Nộp đủ 9 hạng mục lên **Google Drive của nhóm** (xem checklist dưới).
  - Mỗi cá nhân tự làm **Exit ticket (3 câu)** trên form lớp và **Retro (3 câu)**.

---

## 4. Checklist nộp bài cuối buổi (Google Drive nhóm)
- [ ] `sources.csv`, `contact_sheet.jpg`, thư mục `frames/` (10 clip × 20 frame; **không** gửi video gốc qua email)
- [ ] `guideline_v0.pdf`, `guideline_v1.pdf` (xuất từ `.md`), `changelog.md`
- [ ] `cvat_export/` (đủ XML từng clip + bản từng annotator cho `c01`, `c02` + `team-gold`)
- [ ] `iaa_report.md` (đủ cả v0 và v1)
- [ ] `prelabel_report.md`
- [ ] `edge_cases.csv` (≥ 5 ca) + mã các form đã gửi (≥ 3)
- [ ] `qc2_sheet.csv` (mẫu ≥ 60 nhãn + mã QCD) + `decision.md` (memo 5 dòng)
- [ ] `present.pdf` (đủ 5 slide, ảnh đã làm mờ biển số/mặt người/GPS)
- [ ] `code/` (toàn bộ code trong thư mục `code/`, đã test `python code/test_examples.py`)
