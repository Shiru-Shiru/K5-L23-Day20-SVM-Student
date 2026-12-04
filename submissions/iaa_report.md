# Báo cáo đồng thuận (IAA v0 → v1) — Nhóm S

- **2 Overlap clip:**
  - `c01` (loại cảnh: `vach_ro`, chiều tối, TP.HCM — xe máy che vạch nhiều)
  - `c02` (loại cảnh: `vach_ro`, ban ngày, TP.HCM — xe máy và ô tô che vạch nhiều)
- **Nguồn tính toán Round 1 (v0):** Chạy `code/iaa_video.py` trên cặp XML đã nộp của **Nguyễn Hồng Sơn** và **Nguyễn Mạnh Dũng** (`c01_NguyenHongSon.xml` vs `NhomS_c01_NguyenManhDung.xml`; `c02_NguyenHongSon.xml` vs `NhomS_c02_NguyenManhDung.xml`). *(Sẽ chạy cập nhật thêm cặp với Vũ Minh Châu ngay khi Châu push XML `c01`, `c02`.)*

## Bảng so sánh chỉ số

| Chỉ số | Round 1 (v0) — `c01` | Round 1 (v0) — `c02` | Round 2 (v1) | Ghi chú / Nhận xét |
| :--- | :---: | :---: | :---: | :--- |
| F1 tổng thể (IoU ≥ 0,5) | `0.205` | `0.615` | *(chờ Round 2)* | `c01`: `lane=0.205`; `c02`: `traffic_sign=0.970`, `lane=0.000` |
| Độ lệch đường vạch (px) | `10.49 px` | `0.00 px` *(chưa khớp lane)* | *(chờ Round 2)* | Đạt khi ≤ 5 px (`c01` đang vượt ngưỡng) |
| Cohen's kappa thuộc tính | `style=0.000`, `color=1.000` | `group=1.000` | *(chờ Round 2)* | ≥ 0,8 tốt; `lane.style` ở `c01` = 0,000 cần sửa quy tắc |
| ID switch | `0` | `0` | *(chờ Round 2)* | Tốt, không bị nhảy ID |
| Flicker | `0` | `0` | *(chờ Round 2)* | Tốt, không đổi thuộc tính A→B→A |

## 3 điểm đồng thuận thấp nhất ở v0 (đầu vào Task 5)
1. **Độ lệch hình học & số lượng track `lane` trên `c01` (`F1 = 0.205`, lệch `10.49 px > 5 px`):** Sơn gán 2 track `lane` chính, còn Dũng gán tới 8 track (tách nhỏ từng đoạn vạch đứt và gán cả các đoạn mờ xa), khiến nhiều track không khớp nhau và độ lệch polyline vượt ngưỡng 5 px.
2. **Thuộc tính `lane.style` trên `c01` có `Cohen's kappa = 0.000`:** Dù `lane.color` đồng thuận tuyệt đối (`1.000`), hai người lại chọn khác nhau cho `style` (`dashed` vs `solid`/`unknown`) ở đoạn vạch bị xe máy che nhiều.
3. **Đồng thuận `lane` trên `c02` bằng `0.000` (dù `traffic_sign` đạt `F1 = 0.970`, `kappa = 1.000`):** Một người gán vạch làn bị ô tô/xe máy che gần hết, người còn lại bỏ qua hoặc vẽ khác điểm bắt đầu/kết thúc, cần quy ước rõ trong `guideline_v1.md` ngưỡng che khuất tối thiểu để gán `lane`.
