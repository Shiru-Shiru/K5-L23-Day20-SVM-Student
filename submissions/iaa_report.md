# Báo cáo đồng thuận (IAA) — Nhóm S

Ngày cập nhật: 04/12/2026. Các XML hiện có được xác nhận là bản cuối. Round 2 dùng XML v1 của Sơn và Dũng; Châu dùng bản không hậu tố v1 theo xác nhận bản cuối. Team-gold c01–c02 lấy nguyên bản XML v1 của Dũng, theo xác nhận Châu đã chốt.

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

QA 60 nhãn riêng c05–c06 không ghi nhận lỗi theo phiếu đã duyệt. Kết quả này không xóa các bất đồng IAA trên c01–c02.
