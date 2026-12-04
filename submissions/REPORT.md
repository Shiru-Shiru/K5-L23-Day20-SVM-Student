# Báo Cáo Tổng Hợp Lab Ngày 20: Xưởng Nhãn Video Road/SVM — Nhóm S

> Bản tổng hợp chưa hoàn tất. Quyết định hiện tại là Hold: cần kiểm mẫu clip riêng, xác nhận nguồn và kết quả duyệt guideline. Các số liệu IAA bên dưới mới được báo cáo cho cặp Sơn–Dũng.

---

## 1. Phân vai & Quy trình thực hiện (5 thành viên)

| Thành viên | Vai trò Round 1 | Clip tự cắt & tự gán | Vai trò Round 2 |
| :--- | :--- | :--- | :--- |
| **Nguyễn Hồng Sơn** | Annotator 1 + Data Lead | `c01`, `c02` (overlap) | Sửa nhãn theo `guideline_v1` + điều phối dữ liệu |
| **Vũ Minh Châu** | Annotator 2 | `c03`, `c04` + overlap `c01`, `c02` | Reviewer mới (chốt `team-gold` & QA mẫu) |
| **Nguyễn Mạnh Dũng** | Annotator 3 | `c05`, `c06` + overlap `c01`, `c02` | Guideline Owner mới (chốt `decision.md` & report) |
| **Phạm Hoàng Minh** | Reviewer / QA | `c07`, `c08` | Sửa nhãn theo `guideline_v1` |
| **Hoàng Bá Đạt** | Guideline Owner | `c09`, `c10` | Sửa nhãn theo `guideline_v1` |

---

## 2. Dữ liệu thu thập (`submissions/sources.csv`)

Bảng nguồn bên dưới cần đối chiếu bản CSV mới: c07–c08 đã có URL/mốc cắt nhưng giấy phép chưa xác minh, source_type=unknown. Tổng 200 frame là quy mô dự kiến; việc thiếu frame trên máy kiểm cần đối chiếu Drive, không coi là mất dữ liệu toàn nhóm.
Tổng số: **10 clip × 20 frame (4 giây, 5 fps, rộng 1280 px) = 200 frame** (2 overlap clip `c01`, `c02` + 8 clip riêng `c03`–`c10`).

| Clip | Nguồn (`source_type`) | Địa điểm | Cảnh (`scene`) | Điều kiện | Overlap | Trạng thái nguồn (`QCD-25`) |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| `c01` | `creative_commons` | TP.HCM | `vach_ro` | `chieu_toi` | `yes` | Thiếu URL YouTube |
| `c02` | `creative_commons` | TP.HCM | `vach_ro` | `ngay` | `yes` | Thiếu URL YouTube |
| `c03` | `dashcam_nguoi_than` | Hà Nội | `giao_lo_den` | `dem` | `no` | Đủ (`dong_y_noi_bo`) |
| `c04` | `dashcam_nguoi_than` | Hà Nội | `duong_vach_ro` | `chieu_toi` | `no` | Đủ (`dong_y_noi_bo`) |
| `c05` | `creative_commons` | Hà Nội | `giao_lo_den` | `ngay` | `no` | Chờ xác nhận bằng chứng nguồn |
| `c06` | `creative_commons` | Hà Nội | `duong_do_thi_bien_chi_dan` | `dem` | `no` | Chờ xác nhận bằng chứng nguồn |
| `c07` | `creative_commons` | *(trống)* | *(trống)* | *(trống)* | `no` | Thiếu thông tin nguồn |
| `c08` | `creative_commons` | *(trống)* | *(trống)* | *(trống)* | `no` | Thiếu thông tin nguồn |
| `c09` | `creative_commons` | TP.HCM | `giao_lo_den` | `chieu_dong_xe` | `no` | Đủ (`CC-BY`) |
| `c10` | `creative_commons` | Hà Nội | `vach_ro` | `ban_dem` | `no` | Đủ (`CC-BY`) |

---

## 3. Đánh giá Pre-label (`submissions/prelabel_report.md`)

Chưa kiểm chứng lại các số liệu dưới đây: XML prelabel_c01/c02 đã bị xoá khỏi cây hiện tại. Cần khôi phục từ lịch sử Git hoặc cung cấp log gốc; không dùng bản ghi nhận chạy model để thay thế dữ liệu đo thực tế.
- **Model thử nghiệm:** `yolo11n.pt` (COCO) + `nvidia/segformer-b0-finetuned-cityscapes-512-1024` (qua `code/run_prelabel.py`) trên `c01` và `c02`.
- **Kết quả đo trên `c01` (`prelabel_c01.xml` vs `c01_NguyenHongSon.xml`):**
  - **Accept (Giữ):** `0` (0%) · **Edit (Sửa):** `0` (0%) · **Delete (Xoá):** `5` (**100%**) · **Missed (Bỏ sót):** `2` (với bản Dũng: Delete `5/5`, Missed `8`) · **ID switch:** `0`.
  - *(Trên `c02`: xoá `7/7` = 100%, bỏ sót `3` track thật).*
- **3 hạn chế chính trên cảnh Việt Nam:**
  1. Bỏ sót hoàn toàn vạch kẻ đường (`lane`, `crosswalk`, `stop_line`) vì COCO không có các lớp này.
  2. Không nhận diện được biển báo giao thông Việt Nam (`traffic_sign`, COCO chỉ có `stop sign` kiểu Mỹ).
  3. Nhiễu đèn cửa hàng thành `traffic_light` và mask `SegFormer` (Cityscapes) bị vỡ khi xe máy che dày đặc.
- **Quyết định Round 1:** Không dùng pre-label tự động; gán tay trên CVAT bằng chế độ **Track + nội suy (interpolation)**.

---

## 4. Guideline v0 → v1 & Xử lý ca khó (`submissions/edge_cases.csv`)
- **5 lớp cốt lõi (`labels.json`):** `traffic_light` (`color`), `traffic_sign` (`group`), `crosswalk`, `stop_line`, `lane` (`style`, `color`). Không gán phương tiện và người đi bộ.
- **6 ca khó thực tế đã ghi nhận:**
  - `EC-01` (`c01`, f0): Vạch `lane` đứt nét bị xe máy che → bất đồng nối 1 track hay tách nhiều track (`Type B`).
  - `EC-02` (`c01`, f5): Không đồng thuận `lane.style` (`dashed` vs `solid`/`unknown`) ở đoạn vạch mờ (`Type B`).
  - `EC-03` (`c02`, f0): Vạch `lane` bị ô tô/xe máy che gần hết → một người gán, một người bỏ qua (`Type B`).
  - `EC-04` (`c09`, f4): `crosswalk` bị che > 50% diện tích → giữ 1 polygon + `occluded=1` hay tách 2 mảnh (`Type B`).
  - `EC-05` (`c09`, f14): Đèn giao thông ở rất xa (`< 15 px`) khó xác định màu → gán hay bỏ qua (`Type C`).
  - `EC-06` (`c10`, f10): Vạch `lane` lề phải ban đêm bị che kín từ f6–f19 → giữ `occluded=1` hay đặt `outside=1` (`Type B`).
- `code/apply_round2.py` tham chiếu CR-NhomS-01…03 và tạo XML v1 bằng thay chuỗi. Tuy nhiên guideline v1/changelog vẫn là mẫu, các ca còn open và chưa có mã form hay bằng chứng coach duyệt. Chưa được coi các quy tắc này là đã duyệt.

---

> Latest CVAT re-export: c01 F1=0.217, polyline=10.36 px, kappa style/color=1; c02 F1=0.610, no lane matches, kappa group=0. See final table in iaa_report.md; older group=1 values below are historical, not current.

## 5. Đo đồng thuận IAA (`v0 → v1`)

Các bản v1 là đầu ra script, chưa có bằng chứng duyệt guideline hoặc xác nhận adjudication team-gold. Cần thêm so sánh các cặp với Châu. Kết quả 0 từ script không chứng minh không có ID switch hoặc flicker về ngữ nghĩa.
Nguồn đo: `code/iaa_video.py` trên cặp **Nguyễn Hồng Sơn** vs **Nguyễn Mạnh Dũng** (`c01`, `c02`).

| Chỉ số | `c01` (`v0 → v1`) | `c02` (`v0 → v1`) | Ngưỡng đạt |
| :--- | :---: | :---: | :--- |
| **F1 tổng thể** (`IoU ≥ 0,5`) | `0.205` → **`0.217`** | `0.615` → **`0.610`** | Càng gần `1.0` càng tốt |
| **Độ lệch polyline (px)** | `10.49 px` → **`10.36 px`** | `0.00 px` *(chưa khớp lane)* | `≤ 5 px` |
| **Cohen's kappa** | `style`: `0.000` → **`1.000`** · `color`: **`1.000`** | `group`: **`1.000`** *(đã gán `chi_dan`)* | `≥ 0.8` tốt; `< 0.6` cần sửa |
| **ID switch** | `0` → **`0`** | `0` → **`0`** | `0` |
| **Flicker** | `0` → **`0`** | `0` → **`0`** | `0` |

**Nhận xét:** Sau Round 2 (`v1`), thuộc tính `lane.style` ở `c01` tăng từ `kappa = 0.000` lên **`1.000`**, `F1` tăng nhẹ (`0.205 → 0.217`) và độ lệch giảm (`10.49 → 10.36 px`). Tuy nhiên `F1` của `lane` vẫn thấp vì 2 bản vẫn khác nhau về số lượng track tách/nối (`2` vs `8` ở `c01` và vị trí vạch ở `c02`), trong khi `traffic_sign` ở `c02` đạt **`0.970`**.

---


## 6. QA

- 60 dòng kiểm c01 được giữ nguyên trong `qc_overlap_review.csv`. Đây là overlap, không phải mẫu ≥60 nhãn từ clip riêng theo HTML.
- `qc2_sheet.csv` giữ các vấn đề dữ liệu chờ xử lý. Chưa có đủ bản ghi kiểm nhãn clip riêng để kết luận tỷ lệ lỗi 0%.
- QCD-27 có mức nhẹ. Frame c07/c08 chưa có trên máy kiểm cần được đối chiếu Drive; không suy ra nhóm đã mất dữ liệu.
- QCD-25 thiếu thông tin nguồn dẫn đến Hold chờ bổ sung. c01/c02 thiếu URL; c07/c08 chưa xác minh giấy phép; c05/c06 còn chờ bằng chứng và xác nhận mốc cắt.
- Quyết định tạm thời: **Hold — kiểm thêm mẫu, bổ sung nguồn và kết quả duyệt**. Không kết luận Rework từ QCD-27 mức nhẹ. Memo cập nhật tại `decision.md`.

## 7. Việc còn thiếu

1. Châu: QA ≥60 nhãn từ clip riêng, ghi mã và mức lỗi theo thực tế.
2. Sơn, Châu, Minh: bổ sung IAA các cặp có Châu; xác nhận team-gold và sửa v1.
3. Đạt: hoàn thiện guideline v1/changelog theo form thật; cung cấp mã CR và kết quả coach duyệt.
4. Chủ từng nguồn: xác nhận giấy phép và dữ liệu; đồng bộ frame qua Drive.
5. Nhóm: bổ sung XML/log pre-label c01/c02 để kiểm chứng báo cáo.
6. Dũng: chốt quyết định và slide sau khi đủ đầu vào. Còn thiếu PDF guideline v0/v1 và present.pdf.
