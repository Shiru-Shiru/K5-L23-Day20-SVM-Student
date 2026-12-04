# Guideline v0 (1 trang) — Nhóm: Nhóm S

> **Guideline Owner (Round 1):** Hoàng Bá Đạt · **Schema:** Road v2.0 (`labels.json`) · **Không gán:** xe máy, ô tô, người đi bộ.

## 1. Lớp nhãn cốt lõi đã chọn (5 lớp từ Road v2.0) & Lý do
- `traffic_light` *(rectangle)*: Đèn tín hiệu giao thông — xuất hiện dày ở các giao lộ Việt Nam, ảnh hưởng trực tiếp quyết định dừng/đi và dễ kiểm tra thuộc tính đổi màu theo thời gian.
- `traffic_sign` *(rectangle)*: Biển báo giao thông — mật độ cao trên đường phố VN, cần phân nhóm rõ để đánh giá độ đồng thuận (Cohen's kappa).
- `crosswalk` *(polygon)*: Vạch kẻ qua đường dành cho người đi bộ — đặc trưng vùng giao lộ, dễ bị xe máy che khuất nên phù hợp kiểm tra quy tắc `occluded`.
- `stop_line` *(polyline)*: Vạch dừng trước giao lộ — đi kèm `traffic_light` và `crosswalk`, giúp đo độ lệch đường vạch (`≤ 5 px`).
- `lane` *(polyline)*: Vạch chia làn đường — phần tử xuyên suốt mọi loại cảnh (vạch rõ, vạch mờ, giao lộ), kiểm tra độ ổn định hình học giữa các frame.

## 2. Thuộc tính bắt buộc theo lớp *(khớp `labels.json`)*
- `traffic_light` → `color` *(mutable)*: `red` | `yellow` | `green` | `off` | `unknown` *(mặc định `unknown` khi chói/ngược sáng/quá mờ không đọc được màu)*.
- `traffic_sign` → `group` *(immutable)*: `cam` (biển cấm) | `nguy_hiem` (nguy hiểm) | `hieu_lenh` (hiệu lệnh) | `chi_dan` (chỉ dẫn) | `phu` (biển phụ) | `unknown` *(khi quá nhỏ/mờ)*.
- `lane` → 2 thuộc tính *(mutable)*:
  - `style`: `solid` | `dashed` | `double_solid` | `double_dashed` | `unknown`
  - `color`: `white` | `yellow` | `unknown`
- `crosswalk`, `stop_line`: không yêu cầu thuộc tính phụ.

## 3. 5 quy tắc cốt lõi cho video
1. **Giữ ID ổn định:** Mỗi đối tượng vật lý dùng **1 Track duy nhất** xuyên suốt clip (dùng chế độ Track + keyframe nội suy, không tạo Shape rời từng frame); không tự ý xoá rồi tạo lại track để tránh ID switch.
2. **Xử lý khi bị xe máy/vật cản che (`occluded`):** Khi đối tượng bị che khuất tạm thời nhưng vẫn nằm trong khung hình (bị xe máy, ô tô che một phần lớn hoặc che tạm 1–3 frame), bật cờ `occluded = true` và giữ nguyên ID track; khi xuất hiện lại thì tắt `occluded`.
3. **Khi nào kết thúc một track:** Khi đối tượng đi hẳn ra khỏi khung hình (hoặc khuất hoàn toàn và không xuất hiện lại trong các frame còn lại), đánh dấu **`outside = true`** ngay tại frame đầu tiên đối tượng biến mất.
4. **Khi nào mở track mới:** Mở track mới khi một đối tượng mới bắt đầu nhìn rõ hình dạng/vị trí trong khung hình (kích thước tối thiểu đủ phân biệt, không quá nhỏ/nhòe ở cuối chân trời); hoặc một đoạn vạch `lane` mới tách biệt hẳn về mặt hình học sau ngã tư.
5. **Đổi thuộc tính theo thời gian (tránh flicker):** Với thuộc tính `mutable` (`traffic_light.color`, `lane.style`, `lane.color`), chỉ đổi giá trị **đúng tại frame xảy ra thay đổi thật** trên video (ví dụ đèn xanh → vàng → đỏ). Tuyệt đối không đổi qua lại liên tục trong 1–2 frame (`A → B → A`) do chói hoặc mờ tạm thời — giữ nguyên giá trị cũ nếu chỉ nhiễu 1 frame.

## 4. Vùng không gán
- Chữ ngày giờ, tốc độ, toạ độ GPS, logo in trên khung hình camera hành trình.
- Nắp capo xe, taplo phản chiếu, vết bẩn/vệt gạt mưa cố định trên kính chắn gió.
- Đèn/biển báo ở làn đường đối diện (quay lưng lại camera) hoặc quá xa/mờ không nhận diện được nhóm/màu.
- Phương tiện (xe máy, ô tô, xe buýt) và người đi bộ.

## 5. Danh sách ca còn chưa rõ *(ghi tiếp vào `submissions/edge_cases.csv`)*
- Cụm nhiều đèn giao thông gắn liền trên cùng 1 cột (đèn chính + đèn rẽ phải + bộ đếm giây): gán 1 box chung hay tách từng đèn?
- Vạch `lane` bị mờ/bong sơn hơn 50% hoặc bị dòng xe máy che kéo dài nhiều frame: tiếp tục nội suy hay ngắt track?
- Biển báo phụ gắn ngay dưới biển báo chính: tách thành 2 box (`cam` + `phu`) hay gộp chung?
- Đèn giao thông nhấp nháy hoặc bị lóa nắng 1–2 frame: giữ màu trước đó hay đổi sang `unknown`?