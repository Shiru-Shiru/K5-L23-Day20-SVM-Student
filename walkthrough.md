# Walkthrough Thực Hành Lab Ngày 20 (Nhóm 5 Thành Viên)

Tài liệu hướng dẫn chi tiết từng bước cho nhóm **5 người** thực hiện trọn vẹn quy trình **Xưởng nhãn video Road/SVM** (09:30–13:00, 210 phút), bám sát repo `K5-L23-Day20-SVM-Student`.

---

## 1. Phân vai & Chia 10 clip (200 frame)

### A. Phân vai Round 1 (Kickoff → Task 5)

| Thành viên | Vai trò (Round 1) | Clip tự cắt & tự gán (Task 0 & Task 3) | Tổng frame gán (Round 1) | Nhiệm vụ xuyên suốt |
| :--- | :--- | :--- | :--- | :--- |
| **Nguyễn Hồng Sơn** | **Annotator 1 + Data Lead** | Tự cắt & gán `c01`, `c02` (**2 overlap clip**) | **40 frame** (+ Data Lead) | Điều phối Task 0: tự cắt `c01–c02`, gom `submissions/sources.csv`, ghép `contact_sheet.jpg` (`make_clips.py --contact-sheet-only`), chạy `check_dataset.py`, tạo task CVAT cho cả nhóm, giải trình nguồn với coach lúc 10:05. |
| **Vũ Minh Châu** | **Annotator 2** | Tự cắt & tự gán `c03`, `c04` + gán overlap `c01`, `c02` | **80 frame** | Tự cắt & gán `c03–c04` trên máy mình; hỗ trợ tải video Creative Commons (nếu thiếu); gán độc lập `c01–c02`; ghi edge case. |
| **Nguyễn Mạnh Dũng** | **Annotator 3** | Tự cắt & tự gán `c05`, `c06` + gán overlap `c01`, `c02` | **80 frame** | Tự cắt & gán `c05–c06` trên máy mình; chạy pre-label thử nghiệm ở Task 2; gán độc lập `c01–c02`; ghi edge case. |
| **Phạm Hoàng Minh** | **Reviewer / QA** | Tự cắt & tự gán `c07`, `c08` | **40 frame** (+ QA) | Tự cắt & tự gán `c07–c08`; kiểm chéo clip riêng của Mem 2–3 (ghi `submissions/qc2_sheet.csv`); tổng hợp & chốt **team-gold** cho `c01`, `c02`. |
| **Hoàng Bá Đạt** | **Guideline Owner** | Tự cắt & tự gán `c09`, `c10` | **40 frame** (+ Guideline) | Tự cắt & tự gán `c09–c10`; soạn `guideline_v0.md` (1 trang), giữ `submissions/edge_cases.csv`, gửi Google Form đề xuất, cập nhật `guideline_v1.md` + `changelog.md`, quản lý Drive & Sheet nhóm. |

> **Ưu điểm của cách chia này:** **Không ai phải gửi file video gốc (`raw/*.mp4`) cho nhau.** Mỗi người giữ 2 video trên máy mình, tự cắt ra 2 thư mục ảnh JPG (`frames/cXX/`, rất nhẹ) bằng `code/cut_my_clips.py`, đẩy ảnh lên Drive/CVAT rồi **tự gán chính 2 clip của mình**. Riêng `c01`, `c02` (overlap) được Mem 1, 2, 3 gán độc lập trên 3 task CVAT riêng biệt để đo IAA.

> **Quy tắc bất di bất dịch ở Round 1:** Khi gán **2 overlap clip (`c01`, `c02`)**, Mem 1, 2, 3 làm trên **3 task CVAT riêng biệt** (ví dụ `teamA_c01_ann1`, `ann2`, `ann3`) và **tuyệt đối không trao đổi với nhau** cho đến Task 5.

### B. Đổi vai ở Round 2 (Task 6)
Để mọi thành viên nhìn dữ liệu từ góc độ khác:
- **Mem 2** → chuyển sang làm **Reviewer** (adjudicate `team-gold` sau cập nhật v1, chạy `gold_compare.py` & kiểm mẫu ≥ 60 nhãn + `QCD-25…27`).
- **Mem 3** → chuyển sang làm **Guideline Owner** (rà soát `changelog.md`, viết `decision.md`, hoàn thiện slide).
- **Mem 1, Mem 4, Mem 5** → sửa lại các track bị ảnh hưởng trên `c01`, `c02` theo `guideline_v1.md` và hoàn tất kiểm tra chéo.

---

## 2. Chuẩn bị trước buổi học (Ở nhà)
1. **Mỗi thành viên mang sẵn ≥ 2 video giao thông VN** đạt chuẩn:
   - **Nguồn hợp lệ:** Tự quay (**người quay không phải người lái**, kẹp giá cố định, quay ngang ≥ 720p), hoặc camera hành trình của người thân (có đồng ý dùng nội bộ), hoặc link YouTube có giấy phép **Creative Commons** (`CC BY`).
   - **Loại bỏ ngay nếu:** Quay dọc, tua nhanh, cầm tay rung mạnh, chữ/logo che > 10% khung hình, cảnh tai nạn, video Standard YouTube License, TikTok/Facebook reup không rõ chủ.
   - Ghi sẵn thông tin nguồn (ai quay, ngày, quận/tỉnh, hoặc URL + giấy phép).
2. Cài sẵn `ffmpeg` (kiểm tra `ffmpeg -version`) và `yt-dlp` (nếu tải video CC).
3. Clone sẵn repo nhóm và test chạy `python code/test_examples.py` (phải ra `[PASS]` cả 3 test).
4. Test đăng nhập CVAT của lớp và thư mục Google Drive của nhóm.

---

## 3. Quy trình chi tiết từng giai đoạn (09:30–13:00)

### 09:30–09:40 (10′) · Kickoff
- **Cả nhóm:** Chốt 5 vai như bảng 1A; đặt tên nhóm (ví dụ `teamA`).
- **Mem 1 (Data lead):** Mở `submissions/sources.csv` và thư mục `raw/` để điều phối.
- **Coach:** Xem nhanh video mỗi người mang theo (loại ngay video quay dọc hoặc quay khi đang lái xe — vi phạm bị **0/10đ** thu thập).

---

### 09:40–10:05 (25′) · Task 0: Thu thập và chuẩn hoá dữ liệu
> **Mốc chốt sổ 10:05:** Coach kiểm tra trực tiếp `submissions/sources.csv` và `frames/`. Đủ ≥ 8 clip hợp lệ được làm tiếp; dưới 8 clip phải nhận gói dự phòng (tối đa 3/10 điểm phần thu thập).

- **Phút 0–7 (Gom & lọc):**
  - Mỗi người chép 2 video đạt chuẩn của mình vào `raw/` (`v01.mp4`…`v10.mp4`).
  - Nếu thiếu video hoặc thiếu loại cảnh, **Mem 2** tải bổ sung video Creative Commons bằng `yt-dlp` (ghi nguồn vào `submissions/sources.csv` **trước** khi tải):
    ```bash
    yt-dlp -f "bv*[height<=1080]" -o raw/v07.mp4 "<URL>"
    ```
- **Phút 7–13 (Chọn đoạn & phủ đủ 4 loại cảnh):**
  - Cả nhóm rà soát để 10 clip (mỗi clip 4 giây) phủ đủ **4 loại cảnh bắt buộc**: `≥ 2` giao lộ có đèn, `≥ 2` đường vạch rõ, `≥ 2` hẻm/vạch mờ/không vạch, `≥ 2` đoạn nhiều biển báo (khuyến khích `≥ 1` clip đêm/mưa).
  - Chọn **2 clip khó nhất** (`≥ 1` giao lộ có đèn, `≥ 1` đoạn vạch mờ hoặc xe máy che nhiều) làm `c01`, `c02` (`overlap = yes` trong `submissions/sources.csv`).
- **Phút 13–20 (Mỗi người tự hoàn thành trọn vẹn 2 clip của mình rồi mới đi tiếp):**
  - **Nguyên tắc:** Không dồn việc cho Data lead. **Từng thành viên (5/5 người) phải tự làm xong 2 clip của mình** (chọn đoạn 4s → chạy `cut_my_clips.py` xuất 20 frame/clip rộng 1280 px → điền đủ 2 dòng của mình vào `submissions/sources.csv` → tự kiểm tra không mờ/chói/trùng frame):
    - **Mem 1:** `c01`, `c02`
    - **Mem 2:** `c03`, `c04`
    - **Mem 3:** `c05`, `c06`
    - **Mem 4:** `c07`, `c08`
    - **Mem 5:** `c09`, `c10`
    ```bash
    # Cách 1 (đã điền submissions/sources.csv):
    python code/cut_my_clips.py --clips c03 c04 --team teamA

    # Cách 2 (cắt trực tiếp từ file video trên máy):
    python code/cut_my_clips.py --video raw/v03.mp4 --clip c03 --start 00:01:23 --team teamA
    ```
  - **Điều kiện qua bước (bắt buộc):** Chỉ sau khi **cả 5 người đều hoàn thành đủ 2 clip** (tổng 10 clip = 200 frame) và cập nhật `submissions/sources.csv`, **Mem 1 (Data lead)** mới ghép `contact_sheet.jpg` và chạy kiểm tra tổng:
    ```bash
    python code/make_clips.py --contact-sheet-only --out-dir frames --contact-sheet contact_sheet.jpg
    python code/check_dataset.py --sources submissions/sources.csv --frames-dir frames
    ```
  - Khi `check_dataset.py` báo `[PASS]` (đạt `QCD-25` & `QCD-27`) và cả nhóm duyệt nhanh `contact_sheet.jpg` xong mới chuyển sang bước tạo task CVAT.
- **Phút 20–25 (Tạo task CVAT):**
  - **Mem 1** tạo 1 task CVAT cho mỗi clip riêng (`c03`–`c10`), và **3 task riêng biệt** cho mỗi overlap clip (`teamA_c01_ann1`, `teamA_c01_ann2`, `teamA_c01_ann3`; tương tự `c02`).

---

### 10:05–10:20 (15′) · Task 1: Viết Guideline v0
- **Cả nhóm (5′):** Xem `contact_sheet.jpg`, liệt kê các phần tử đường xuất hiện và thống nhất chọn **4–5 lớp cốt lõi** từ Road v2.0 (`lane`, `road_curb`, `crosswalk`, `drivable`, `traffic_light`, `traffic_sign`, `stop_line`, `road_arrow`, `road_text`). **Không gán** xe máy, ô tô, người đi bộ.
- **Mem 5 (Guideline owner):** Soạn `guideline_v0.md` (gói gọn 1 trang) gồm:
  - Lớp đã chọn, lý do chọn & thuộc tính bắt buộc (`color`, `group`…).
  - 5 quy tắc video: giữ ID thế nào, xử lý khi bị xe máy che (`occluded`), khi nào kết thúc track, khi nào mở track mới, đổi thuộc tính theo thời gian ra sao.
  - **Vùng không gán:** chữ giờ, tốc độ, GPS in trên hình, nắp capo, vết bẩn trên kính.
- **Mem 1, 2, 3, 4:** Mỗi người gán thử 1 frame khó trên CVAT theo v0; ghi ít nhất **3 dòng** còn phân vân vào `submissions/edge_cases.csv`.

---

### 10:20–10:35 (15′) · Task 2: Chọn và đánh giá Pre-label
- **Mem 3 + Mem 1:** Chọn 1 model pre-label chạy trên **1 clip riêng có giao lộ** (20 frame), import vào CVAT. Nếu model nặng không chạy được (thiếu GPU/thư viện), đổi sang model nhẹ chạy trên CPU (như YOLO bản nhỏ nhất) hoặc gán tay clip đó và ghi rõ trong `prelabel_report.md`.
- **Cả nhóm:** Review **10 track đầu tiên**, sửa xong export XML và chạy:
  ```bash
  python code/prelabel_acceptance.py --prelabel submissions/cvat_export/prelabel.xml --edited submissions/cvat_export/edited.xml --limit 10
  ```
- **Mem 5:** Điền `prelabel_report.md` gồm: model đã dùng, số lượng & tỉ lệ giữ / sửa / xoá / bỏ sót, số ID switch trước khi sửa và **3 chỗ model bỏ sót trên cảnh Việt Nam**. Chốt phương án dùng pre-label hay gán tay cho Round 1.

---

### 10:35–11:05 (30′) · Task 3: Round 1 gán nhãn độc lập
- **Mem 1, 2, 3 (Annotators):**
  1. Gán **2 overlap clip (`c01`, `c02`) trước** trên task riêng của mình (tuyệt đối không trao đổi).
  2. Mem 2 tự gán tiếp `c03`, `c04`; Mem 3 tự gán tiếp `c05`, `c06`.
  3. Dùng **keyframe + nội suy (interpolation)** của CVAT, chỉ sửa frame lệch; đánh dấu `occluded` khi bị che; đổi `color` đèn đúng tại frame đổi thật (tránh flicker).
  4. Export định dạng **CVAT for video 1.1** vào `submissions/cvat_export/` theo mẫu `teamA_c01_ann1.xml` và tự kiểm tra bằng:
     ```bash
     python code/check_tracks.py --xml submissions/cvat_export/teamA_c01_ann1.xml
     ```
- **Mem 4 (Reviewer) & Mem 5 (Guideline owner):** Tự gán xong 2 clip của mình (`Mem 4: c07, c08`; `Mem 5: c09, c10`), sau đó **Mem 4** kiểm chéo các clip riêng đã xong của Mem 2–3 và ghi lỗi vào `submissions/qc2_sheet.csv`.

---

### 11:05–11:20 (15′) · Task 4: Đo đồng thuận v0 (IAA)
- **Mem 4 + Mem 1:** Chạy `iaa_video.py` trên 2 overlap clip:
  ```bash
  python code/iaa_video.py --xmls submissions/cvat_export/teamA_c01_ann1.xml submissions/cvat_export/teamA_c01_ann2.xml submissions/cvat_export/teamA_c01_ann3.xml
  python code/iaa_video.py --xmls submissions/cvat_export/teamA_c02_ann1.xml submissions/cvat_export/teamA_c02_ann2.xml submissions/cvat_export/teamA_c02_ann3.xml
  ```
- **Mem 5:** Điền số liệu v0 vào tab *Bảng đồng thuận* trên Google Sheet lớp (kèm loại cảnh của `c01`, `c02`) và `iaa_report.md`:
  - **F1 theo lớp** (`IoU ≥ 0.5`), **độ lệch đường vạch** (đạt khi `≤ 5 px`), **Cohen's kappa** (`≥ 0.8` tốt, `< 0.6` cần sửa quy tắc), **ID switch**, **Flicker**.
- **Cả nhóm:** Chọn **3 điểm đồng thuận thấp nhất** làm đầu vào cho Task 5. *(Lưu ý: nếu F1 > 0.95 bất thường do giữ nguyên pre-label không sửa, cần rà lại ngay).*

---

### 11:20–11:30 (10′) · Nghỉ giải lao

---

### 11:30–11:50 (20′) · Task 5: Triage bất đồng & Cập nhật Guideline
- **Cả nhóm (8′ Triage):** Mở từng điểm bất đồng trên `c01`, `c02`, phân loại vào 4 nhóm:
  - **(A)** Một người gán sai → nhắc rút kinh nghiệm, **không** đổi guideline.
  - **(B)** Quy tắc mơ hồ, đọc ra 2 cách → sửa guideline.
  - **(C)** Hình quá mờ/khó → quy ước "không gán" trong guideline.
  - **(D)** Lỗi dữ liệu (chữ in, chói nắng, kính bẩn, frame trùng) → ghi vào cột `note` của `submissions/sources.csv` và thêm vào vùng không gán (**không đổi clip** sau 10:05).
- **Mem 5 + Mem 1:**
  - Hoàn thiện `submissions/edge_cases.csv` (đủ **≥ 5 ca** có clip, frame, mô tả, lựa chọn từng người, phân loại A–D).
  - Nộp **≥ 3 Google Form** đề xuất sửa guideline (bắt buộc có bằng chứng clip + frame, quy tắc hiện hành, quy tắc đề xuất, ảnh hưởng số track; **ảnh đính kèm phải làm mờ biển số xe, mặt người và che GPS**).
- **Coach duyệt live (8′):** Khi coach trả kết quả (`Approve / Reject / Need info`) trên Sheet, **Mem 5** cập nhật `guideline_v1.md` và ghi `changelog.md` (mỗi dòng trỏ đúng mã `cr_id`; tuyệt đối không sửa guideline miệng mà không qua form để tránh bị trừ 5đ).

---

### 11:50–12:10 (20′) · Task 6: Round 2, QA mẫu & Quyết định
- **Đổi vai** theo bảng 1B.
- **Round 2 (8′):**
  - **Mem 1, 4, 5:** Sửa lại các track bị ảnh hưởng bởi `guideline_v1.md` trên `c01`, `c02`.
  - **Mem 2 (Reviewer mới):** So sánh các bản sửa và chốt 2 file **team-gold** (`teamA_c01_gold.xml`, `teamA_c02_gold.xml`). Chạy lại `iaa_video.py` để ghi chỉ số **v0 → v1** vào `iaa_report.md`.
- **QA mẫu & Kiểm tra dữ liệu (8′):**
  - **Mem 2:** Lấy mẫu **≥ 60 nhãn** từ các clip riêng, chấm theo Phiếu QC 2 mở rộng (`QC1-01…12`, `QC2-13…20`, `QCV-21…24`), ghi vào `submissions/qc2_sheet.csv`.
  - **Mem 1 + Mem 2:** Kiểm tra toàn bộ `submissions/sources.csv`, `frames/` theo `QCD-25…27` và so với team-gold:
    ```bash
    python code/check_dataset.py --sources submissions/sources.csv --frames-dir frames
    python code/gold_compare.py --gold submissions/cvat_export/teamA_c01_gold.xml --ann submissions/cvat_export/teamA_c01_ann1.xml --qc-csv submissions/qc2_sheet.csv --samples 60
    ```
- **Quyết định (4′):** **Mem 3 (Guideline owner mới)** áp quy tắc (`< 60` nhãn → kiểm thêm; `≥ 1` lỗi nặng → **Rework** trừ `QCD-25` thiếu nguồn → **Hold**; lỗi chính `> 5%` → **Rework**; còn ca chờ duyệt → **Hold**; còn lại → **Release**) và viết memo 5 dòng vào `decision.md`.

---

### 12:10–12:20 (10′) · Task 7: Chuẩn bị Present
- **Mem 3 + cả nhóm:** Điền khuôn **5 slide** (mỗi slide vài dòng + bảng/biểu đồ; **ảnh frame bắt buộc làm mờ biển số, mặt người, che GPS**):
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
  - Mỗi cá nhân tự làm **Exit ticket (3 câu, 7đ)** trên form lớp và **Retro (3 câu, 3đ)**.

---

## 4. Checklist nộp bài cuối buổi (Google Drive nhóm)
- [ ] `submissions/sources.csv`, `contact_sheet.jpg`, thư mục `frames/` (10 clip × 20 frame; **không** gửi video gốc qua email)
- [ ] `guideline_v0.pdf`, `guideline_v1.pdf` (xuất từ `.md`), `changelog.md`
- [ ] `submissions/cvat_export/` (đủ XML từng clip + bản từng annotator cho `c01`, `c02` + `team-gold`)
- [ ] `iaa_report.md` (đủ cả v0 và v1)
- [ ] `prelabel_report.md`
- [ ] `submissions/edge_cases.csv` (≥ 5 ca) + mã các form đã gửi (≥ 3)
- [ ] `submissions/qc2_sheet.csv` (mẫu ≥ 60 nhãn + mã QCD) + `decision.md` (memo 5 dòng)
- [ ] `present.pdf` (đủ 5 slide, ảnh đã làm mờ biển số/mặt người/GPS)
- [ ] `code/` (toàn bộ code trong thư mục `code/`, đã test `python code/test_examples.py`)

---

## 5. Xử lý sự cố nhanh để không mất điểm
- **10:05 chưa đủ 10 clip:** Có ≥ 8 clip hợp lệ (đủ 2 overlap clip) thì làm tiếp và ghi rõ vào `decision.md`; dưới 8 clip phải nhận gói dự phòng của coach (tối đa 3/10đ thu thập).
- **Trễ > 5′ ở Task 3 (Round 1):** Bớt số clip riêng, **tuyệt đối không cắt** 2 overlap clip, Task 4 (IAA) và Task 5 (Triage).
- **Kết luận thiếu số liệu / sửa guideline miệng:** Mỗi kết luận không kèm số liệu bị trừ 5đ (tối đa −10đ); sửa quy tắc không gửi form bị trừ 5đ.
