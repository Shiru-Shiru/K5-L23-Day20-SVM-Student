# Báo cáo Pre-label (Task 2) — Nhóm S

- **Clip thử nghiệm:** `c01` (20 frame, TP.HCM giờ cao điểm) — đối chiếu thêm `c02` (20 frame)
- **Model sử dụng:** `yolo11n.pt` (COCO) + `nvidia/segformer-b0-finetuned-cityscapes-512-1024` (qua `code/run_prelabel.py`)
- **Số track kiểm tra:** Toàn bộ 5 track pre-label đầu tiên trên `c01` (và 7 track trên `c02`), so với bản sửa chuẩn của Sơn (`c01_NguyenHongSon.xml`, `c02_NguyenHongSon.xml`) bằng `code/prelabel_acceptance.py`

| Chỉ số (`c01` — `prelabel_c01.xml` vs `c01_NguyenHongSon.xml`) | Số lượng | Tỉ lệ (%) |
| :--- | :---: | :---: |
| Giữ nguyên (Accept) | 0 | 0% |
| Sửa (Edit) | 0 | 0% |
| Xoá (Delete) | 5 | 100% |
| Bỏ sót (Missed) | 2 | — |
| ID switch trước khi sửa | 0 | — |

*(Kiểm tra chéo trên `c02`: 7 track pre-label đều phải xoá 100%, bỏ sót 3 track thật; so với bản Dũng trên `c01` cũng cho kết quả tương tự: Delete 5/5 = 100%, Missed 8 track.)*

## 3 chỗ model bỏ sót / sai trên cảnh Việt Nam
1. **Bỏ sót hoàn toàn vạch kẻ đường (`lane`, `crosswalk`, `stop_line`):** Model YOLO11n huấn luyện trên tập COCO không có các lớp vạch kẻ mặt đường nên không tạo được bất kỳ polyline/polygon nào cho `lane`, `crosswalk`, `stop_line`.
2. **Bỏ sót biển báo giao thông Việt Nam (`traffic_sign`):** COCO chỉ có lớp `stop sign` (biển bát giác kiểu Mỹ), không nhận diện được biển tròn cấm, biển tam giác nguy hiểm hay biển xanh hiệu lệnh/chỉ dẫn đặc thù tại Việt Nam.
3. **Nhận diện nhiễu / lệch schema trên nền giao thông đông xe máy:** Pre-label sinh ra track nhiễu (đèn cửa hàng bị nhận nhầm thành `traffic_light`, hoặc lớp `drivable`/`road_curb` từ SegFormer không nằm trong 5 lớp cốt lõi của `labels.json`), đồng thời mật độ xe máy dày làm đứt gãy vùng nhận diện mặt đường.

## Quyết định cho Round 1
- **Không sử dụng pre-label tự động** cho Round 1 (vì tỉ lệ Accept = 0%, Delete = 100%, sửa pre-label tốn thời gian hơn gán mới).
- Chuyển sang **gán tay trực tiếp trên CVAT** bằng chế độ **Track + nội suy (interpolation)** theo đúng `submissions/guideline_v0.md` và `labels.json`.

## Khôi phục và kiểm chứng ngày 04/12/2026

Hai XML pre-label được khôi phục nguyên byte từ commit `907a983`. Đã chạy lại `code/prelabel_acceptance.py` so với Round 1 của Sơn: c01 Accept/Edit/Delete/Missed = 0/0/5/2; c02 = 0/0/7/3. Log tái tính và SHA256 ở `prelabel_logs/`. Đây là phép đối chiếu XML, không phải chạy lại model; không có log inference gốc. Các track không ghép được không đủ để kết luận mọi đối tượng đều là nhận diện giả. Tổng 12 track pre-label, thấp hơn yêu cầu kiểm 10 track trên một clip.
