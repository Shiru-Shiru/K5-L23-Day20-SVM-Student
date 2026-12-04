# Báo cáo đồng thuận (IAA v0 → v1) — Nhóm S

> Đã chạy đủ ba cặp Round 1 trên hai clip, xem bảng cuối file. Phần so v0 → v1 bên dưới vẫn chỉ là cặp Sơn–Dũng. `c02` team-gold đã được cập nhật theo đồng thuận Châu v0–Dũng v1; `c01` chưa được adjudicate. XML v1 do script tạo, chưa có bằng chứng CR được coach duyệt. Các số 0 từ script không chứng minh không có ID switch/flicker thực tế.

- **2 Overlap clip:**
  - `c01` (loại cảnh: `vach_ro`, chiều tối, TP.HCM — xe máy che vạch nhiều)
  - `c02` (loại cảnh: `vach_ro`, ban ngày, TP.HCM — xe máy và ô tô che vạch nhiều)
- **Nguồn tính toán:** `code/iaa_video.py` trên cặp **Nguyễn Hồng Sơn** và **Nguyễn Mạnh Dũng** (Round 1 `v0` vs Round 2 `v1`).

## Bảng so sánh chỉ số (`v0 → v1`)

| Chỉ số | `c01` (`v0 → v1`) | `c02` (`v0 → v1`) | Ghi chú / Nhận xét |
| :--- | :---: | :---: | :--- |
| **F1 tổng thể** (`IoU ≥ 0,5`) | `0.205` → **`0.217`** | `0.615` → **`0.610`** | `c01` tăng nhẹ nhờ bật `occluded=1`; `c02` giữ `traffic_sign=0.970`, `lane=0.000` |
| **Độ lệch đường vạch (px)** | `10.49 px` → **`10.36 px`** | `0.00 px` *(chưa khớp lane)* | Vẫn > 5 px do khác biệt tách/nối số lượng track `lane` (2 vs 8 ở `c01`) |
| **Cohen's kappa thuộc tính** | `style`: `0.000` → **`1.000`**<br>`color`: `1.000` → **`1.000`** | `group`: `1.000` → **`1.000`** *(đã gán `chi_dan`)* | Khắc phục triệt để bất đồng `lane.style` (`solid` vs `dashed`) |
| **ID switch** | `0` → **`0`** | `0` → **`0`** | Không nhảy ID |
| **Flicker** | `0` → **`0`** | `0` → **`0`** | Không có thuộc tính nhấp nháy |

## 3 điểm đồng thuận thấp nhất ở v0 & kết quả xử lý ở v1
1. **`lane.style` trên `c01` (`kappa = 0.000` → `1.000`):** Đã thống nhất theo `CR-NhomS-01`, đưa kappa từ `0.000` lên `1.000`.
2. **Độ lệch hình học & số lượng track `lane` (`c01`: `10.49 → 10.36 px`, `F1: 0.205 → 0.217`):** Đã sửa `outside=1` → `occluded=1` (`CR-NhomS-02`); tuy nhiên vẫn còn chênh lệch do số lượng track vẽ khác nhau (2 track vs 8 track), cần thống nhất lại trực tiếp trên CVAT.
3. **`traffic_sign.group` trên `c02` (`F1 = 0.970`, `kappa = 1.000`):** Đã chuyển từ `unknown` sang `chi_dan` (`CR-NhomS-03`).


## Round 1 — đủ ba cặp trên hai clip

| Clip | Pair | F1 | Polyline px | Kappa | ID switches | Class F1 |
| --- | --- | ---: | ---: | --- | ---: | --- |
| c01 | Son-Chau | 0.038 | 13.84 | style=1.000; color=1.000 | 0 | lane=0.038 |
| c01 | Son-Dung | 0.205 | 10.49 | style=0.000; color=1.000 | 0 | lane=0.205 |
| c01 | Chau-Dung | 0.012 | 14.78 | style=0.000; color=1.000 | 0 | lane=0.012 |
| c02 | Son-Chau | 0.615 | N/A | group=1.000 | 0 | lane=0.000; traffic_sign=0.970 |
| c02 | Son-Dung | 0.615 | N/A | group=1.000 | 0 | lane=0.000; traffic_sign=0.970 |
| c02 | Chau-Dung | 1.000 | 0.00 | style=0.000; color=1.000; group=1.000 | 0 | lane=1.000; traffic_sign=1.000 |

Đo bằng `code/iaa_video.py`; log và SHA256 của XML đầu vào lưu tại `iaa_round1/`. Đã có đủ sáu phép so Round 1. Round 2 cần xác nhận phiên bản của Châu. Script ghép polyline trong ngưỡng 15 px, còn mục tiêu bài là ≤5 px. N/A nghĩa là không ghép được lane, không phải lệch 0 px. Flicker chỉ đếm mẫu A–B–A; các số đếm chưa thay thế kiểm tra hình thực tế. ID số giữa hai annotator có thể khác nhau mà không phải lỗi.


## Bản CVAT vừa lưu — Sơn/Dũng

| Clip | F1 | Polyline px (0 when unmatched) | Kappa | ID switches |
| --- | ---: | ---: | --- | ---: |
| c01 | 0.217 | 10.36 | color=1.000; style=1.000 | 0 |
| c02 | 0.610 | 0.00 | group=0.000 | 0 |

Đầu vào: bản Sơn `_v1` trên repo, bản Dũng `_v1` xuất từ task 52/53 sau khi sửa style. Bảng này thay thế các số v1 Sơn–Dũng cũ ở trên. `c02` không có lane khớp với bản Sơn nên độ lệch `0` từ script phải đọc là `N/A`. Kappa `group` `c02` của cặp Sơn–Dũng hiện là `0`: bản Dũng vẫn `unknown`, bản Sơn đã đổi `chi_dan`. Đây là bất đồng còn lại với Sơn; gold `c02` đã được adjudicate theo Châu–Dũng.

- **Xác nhận bản `c01`–`c02` vòng 2 của Châu (Mem 2):** Giữ nguyên bản vòng 1 (`c01_VuMinhChau.xml`, `c02_VuMinhChau.xml`), không xuất file XML `_v1` mới (do Mem 2 chuyển sang vai Reviewer ở Round 2).

## Review team-gold (04/12/2026)

- **c02 — consensus content confirmed:** `teamA_c02_gold.xml` now matches exactly, frame-by-frame, both `c02_VuMinhChau.xml` and `NhomS_c02_NguyenManhDung_v1.xml`. Updated `lane.style` on track 1, frames 0–7, from `solid` to `dashed`. IAA vs both consensus files: F1=1.000, polyline deviation=0 px, kappa style/color/group=1.000. `c02_NguyenHongSon_v1.xml` remains different (F1=0.610; no lane matches; group kappa=0). This is an in-repo reviewer update; coach approval/CVAT re-export is not yet recorded.
- **c01 — not confirmed:** the existing `teamA_c01_gold.xml` is byte-identical to Dung Round 1, not an adjudicated consensus. It scores F1=0.012 against Chau v0 and F1=0.217 against Son v1; lane geometry and style require frame-by-frame adjudication before approving gold.
