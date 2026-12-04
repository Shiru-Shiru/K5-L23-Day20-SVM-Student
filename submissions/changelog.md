# Changelog v0 - v1, Nhóm S

Ngày: 04/12/2026. Cơ sở: nhóm tự bàn guideline, XML v0/v1 và kết quả IAA. Đây là thống nhất nội bộ, không phải bản duyệt coach qua form. Nhóm chưa gửi các form đề xuất mà HTML yêu cầu; không dùng các mã CR trong script làm mã form thật.

| Mục | Ca đối chiếu | Nội dung v1 | Ảnh hưởng thực tế | Form / duyệt |
| --- | --- | --- | --- | --- |
| 01 | EC-02, c01 f5 | Giữ style theo vạch thật; vạch đứt dùng dashed, thiếu căn cứ dùng unknown | Bản cuối c01 Sơn-Dũng có kappa style 1,000 so với 0,000 ở v0 | Chưa gửi form; thống nhất nội bộ |
| 02 | EC-01/03, c01 f6/f8 và c02 f8/f9 | Phân biệt occluded với outside; tránh polyline suy biến; kiểm frame nội suy | c01 Sơn-Dũng lệch 10,49 thành 10,36 px, vẫn trên mục tiêu 5 px; c02 chưa ghép được lane | Chưa gửi form; thống nhất nội bộ |
| 03 | c02, traffic_sign.group | Chỉ chọn chi_dan khi đủ căn cứ; giữ unknown nếu chưa rõ | Bản cuối Sơn-Dũng vẫn kappa group 0,000; chưa giải quyết bất đồng này | Chưa gửi form; thống nhất nội bộ |

| 04 | EC-01/03 | Lane tách từng đoạn; bỏ phần lane bị che tại c02 | Nhóm xác nhận đã đối chiếu và kiểm đạt; chưa có phép đo IAA mới | Chưa gửi form; thống nhất nội bộ |
| 05 | EC-04/05 | Tách mảnh crosswalk; bỏ đèn quá xa c09 f14 | EC-05 đã xoá track đèn 3; nhóm xác nhận EC-04 đã kiểm đạt | Chưa gửi form; thống nhất nội bộ |
| 06 | EC-06 | Lane c10 bị che đến hết clip: outside từ frame 6 | Đã đặt outside=1 tại f6 của track 2, bỏ các hình f7-f19 | Chưa gửi form; thống nhất nội bộ |

Không thay đổi Round 1 XML gốc. Bản v1 và team-gold nằm trong cvat_export/. Đã sửa XML EC-05/06, ghi log tại qc_fixes_c09_c10.json. Nhóm xác nhận đã đối chiếu và kiểm đạt cả 6 ca ngày 04/12/2026; đóng theo xác nhận nhóm, không phải phép đo IAA mới. Không tự ghi approved của coach.
