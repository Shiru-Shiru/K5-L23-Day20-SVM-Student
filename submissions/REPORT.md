# Báo Cáo Tổng Hợp Lab Ngày 20: Xưởng Nhãn Video Road/SVM — Nhóm S

> Báo cáo tổng hợp toàn bộ quy trình, số liệu thực nghiệm (Round 1 → Round 2) và quyết định bàn giao của **Nhóm S**.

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
- **Quy tắc cập nhật ở `guideline_v1.md`:** Thống nhất phân biệt `solid` vs `dashed` (`CR-NhomS-01`); dùng `occluded="1"` (giữ `outside="0"`) khi bị che tạm thời ≤ 5 frame (`CR-NhomS-02`); sửa lỗi chập điểm `f8` ở `c02` và gán `traffic_sign.group = chi_dan` khi nhìn rõ (`CR-NhomS-03`).

---

## 5. Đo đồng thuận IAA (`v0 → v1`)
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

## 6. Kiểm tra chất lượng (QA) & Memo Quyết định
- **So sánh với `team-gold` (`code/gold_compare.py`, `--samples 60`):**
  - `c01` (`c01_NguyenHongSon_v1.xml` vs `teamA_c01_gold.xml`): `F1 = 0.217`, `Polyline dev = 10.36 px`, `kappa style = 1.000, color = 1.000`, `ID switches = 0`.
  - `c02` (`c02_NguyenHongSon_v1.xml` vs `teamA_c02_gold.xml`): `F1 = 0.610`, `kappa group = 1.000`, `ID switches = 0`.
  - Kiểm tra `submissions/qc2_sheet.csv` (do **Vũ Minh Châu** thực hiện): **60/60** mẫu nhãn đạt (`0` lỗi nhãn nặng/chính/nhẹ), nhưng phát hiện **4 lỗi `QCD-25`** (`c01`, `c02`, `c07`, `c08` thiếu thông tin nguồn/URL) và **1 lỗi nặng `QCD-27`** (thiếu dữ liệu 20 frame của `c07`, `c08`).
- **Memo quyết định 5 dòng (`submissions/decision.md`):**
  ```text
  Nhóm: Nhóm S   Guideline: v1   Ngày: 2026-12-04   Dữ liệu: 10 clip / 200 frame (0 tự quay, 2 dashcam người thân, 8 Creative Commons)
  Mẫu kiểm: 60 nhãn (≥ 60) · lỗi nặng: 0 (nhãn) · lỗi chính: 0.00% · lỗi nhẹ: 0 · lỗi dữ liệu (QCD): 4 lỗi QCD-25 (c01, c02, c07, c08) và 1 lỗi nặng QCD-27 (thiếu frame c07, c08)
  Đồng thuận (2 overlap clip): F1 c01 0.205 → 0.217, c02 0.615 → 0.610; kappa style 0.000 → 1.000; ID switch 0 → 0
  Quyết định: Rework — lý do: Theo quy tắc QC2 có 1 lỗi nặng QCD-27 (thiếu thư mục 20 frame c07, c08) và 4 lỗi QCD-25 (thiếu nguồn/URL ở c01, c02, c07, c08); cần bổ sung đủ frame & nguồn trước khi bàn giao
  Rủi ro còn lại: F1 lớp lane giữa hai annotator còn thấp (0.217 và 0.000) do khác biệt số track; cần đồng bộ c07, c08 từ Phạm Hoàng Minh
  ```
