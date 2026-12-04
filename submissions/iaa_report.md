# Báo cáo đồng thuận (IAA) — Nhóm S

Ngày cập nhật: 04/12/2026. Các XML hiện có được xác nhận là bản cuối. Round 2 dùng XML v1 của Sơn và Dũng; Châu dùng bản không hậu tố v1 theo xác nhận bản cuối. Ưu tiên review Châu: c02 gold được xác nhận; c01 gold chưa được adjudicate, chỉ là bản tham chiếu Dũng.

## Round 1

Kết quả và đầu vào Round 1 được giữ tại `iaa_round1/`. Không thay XML gốc bằng team-gold.

| Clip | Cặp | F1 | Lệch polyline (px) | Kappa |
| --- | --- | ---: | ---: | --- |
| c01 | Son-Chau | 0.038 | 13.84 | color=1.000; style=1.000 |
| c01 | Son-Dung | 0.205 | 10.49 | color=1.000; style=0.000 |
| c01 | Chau-Dung | 0.012 | 14.78 | color=1.000; style=0.000 |
| c02 | Son-Chau | 0.615 | N/A | group=1.000 |
| c02 | Son-Dung | 0.615 | N/A | group=1.000 |
| c02 | Chau-Dung | 1.000 | 0.00 | color=1.000; group=1.000; style=0.000 |

## Round 2 — đủ ba cặp trên hai clip

| Clip | Cặp | F1 | Độ lệch polyline (px) | Kappa thuộc tính | ID switches |
| --- | --- | ---: | ---: | --- | ---: |
| c01 | Son-Chau | 0.037 | 13.84 | color=1.000; style=1.000 | 0 |
| c01 | Son-Dung | 0.217 | 10.36 | color=1.000; style=1.000 | 0 |
| c01 | Chau-Dung | 0.012 | 14.78 | color=1.000; style=1.000 | 0 |
| c02 | Son-Chau | 0.610 | N/A | group=0.000 | 0 |
| c02 | Son-Dung | 0.610 | N/A | group=0.000 | 0 |
| c02 | Chau-Dung | 1.000 | 0.00 | color=1.000; group=1.000; style=1.000 | 0 |

Tính bằng `code/iaa_video.py`, IoU ≥0,5 và ngưỡng ghép polyline 15 px. Mục tiêu độ lệch của bài là ≤5 px. N/A nghĩa là không có lane được ghép, không phải sai lệch 0 px. ID switches là số đếm của script, cần đọc cùng kết quả kiểm hình. Đầu vào và SHA256 nằm trong `iaa_round2/all_pairs_final.json`.

QA dùng phiếu 60 mẫu c03-c10 của Châu: 1 lỗi chính và 4 ghi nhận nhẹ; xem qc2_sheet.csv.

## Kết luận chính theo review của Châu

Ưu tiên review commit c20bff4 theo yêu cầu nhóm. Team-gold c02 đã được Châu xác nhận đồng thuận với Châu v0 và Dũng v1. Team-gold c01 hiện chỉ là bản tham chiếu của Dũng, CHƯA được Châu xác nhận adjudication; cần đối chiếu từng frame trước khi dùng làm gold đã duyệt. Không xoá hoặc thay XML gốc để làm tăng đồng thuận.

Phiếu QA chính dùng 60 mẫu c03-c10 của Châu: 1 lỗi chính QC1-02 ở c08 f5 track 9 (crosswalk xuất polyline thay vì polygon), tương ứng 1/60 = 1,67%. Có thêm 4 ghi nhận nhẹ: c05 track 7 ngoài/che tạm (2 đoạn), c04 lane track 1 trượt đỉnh f18-f19, c07 traffic_light track 28 chỉ một frame và thiếu color. Giữ mã/mức lỗi theo reviewer; chưa tự đổi mức hoặc đóng lỗi. Những ghi nhận này không được xoá bởi xác nhận 6 ca EC trước đó.

Đã sửa XML EC-05/06 ở c09/c10 sau bản review. Các mẫu c10 track 2 f12/f15 trong phiếu Châu là kết quả trước sửa, chưa phải kiểm lại bản XML mới. Giữ nguyên dấu vết review, không đánh dấu đã tái kiểm.
