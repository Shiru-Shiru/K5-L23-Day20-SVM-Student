# Báo cáo đồng thuận (IAA v0 → v1) — Nhóm S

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
