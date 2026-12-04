# Kiểm tra hồ sơ theo HTML - 04/12/2026

Đối chiếu mục 7 của Lab_Day_20.html với checkout hiện tại. Đây là kiểm tra file cục bộ; không xác nhận đã nộp Drive/LMS.

| Hạng mục | Kết quả |
| --- | --- |
| sources.csv, contact_sheet.jpg, frames/ | Có 10 dòng nguồn và đủ 200 frame c01-c10 trên máy, mỗi clip 20 frame, rộng 1280 px, tên theo thứ tự, không trùng byte trong từng clip. Đã tạo contact_sheet.jpg gồm 200 ảnh thu nhỏ làm mờ, ghi clip và frame. |
| Guideline PDF v0/v1 và changelog | Đủ file; mỗi guideline PDF 1 trang. Guideline là thống nhất nội bộ, chưa gửi form coach. |
| CVAT XML | Có XML cho đủ c01-c10; c01/c02 có ba annotator, v1 của Sơn/Dũng và team-gold. XML đọc được. Châu dùng bản không hậu tố v1 theo xác nhận bản cuối. |
| IAA v0/v1 | Có bảng đủ ba cặp trên hai clip ở cả hai vòng, log/JSON và SHA256. Bất đồng lane chưa đạt mục tiêu 5 px. |
| Pre-label report | Có báo cáo, XML c01/c02 khôi phục và log tái tính. Chỉ có 5/7 track tương ứng mỗi clip, chưa kiểm được 10 track đầu trên một clip; không có log inference gốc. |
| Edge cases và mã form | Có 6 ca đã đối chiếu XML và kiểm đạt theo xác nhận của nhóm; trạng thái closed_team_confirmed. Không có form đã gửi theo xác nhận nhóm; nhóm xác nhận tự bàn guideline. |
| QC2 và decision | Có 60 mẫu duy nhất từ clip riêng c05/c06; 0/60 lỗi theo xác nhận. Memo đúng 5 dòng, quyết định Hold. |
| present.pdf | Đủ 5 slide; đã kiểm tra hình xuất, không dùng ảnh frame chứa dữ liệu nhận dạng. |
| code/ | Có code. python code/test_examples.py chạy đạt. |

## Kết quả kiểm tự động

- test_examples.py: đạt helper, F1 ví dụ và flicker ví dụ.
- check_dataset.py: chỉ còn 2 vấn đề source_type=unknown của c01/c02. Kiểm tra frames riêng chạy đạt: đủ 200 ảnh, kích thước, thứ tự và không trùng byte trong từng clip. Giữ unknown để không ghi sai giấy phép; bộ kiểm dữ liệu tổng thể chưa đạt.
- PDF: v0/v1 mỗi bản 1 trang, present 5 trang. SHA256 của XML pre-label khớp manifest; XML khôi phục khớp commit 907a983.
- git diff --check: không có lỗi khoảng trắng; Git chỉ cảnh báo chuyển LF/CRLF trên Windows.

## Chưa chốt

Nhóm xác nhận c01/c02 **không có giấy phép/đồng ý sử dụng**. Không tự đánh dấu Creative Commons hay đóng QCD-25. Đã có đủ frame và contact sheet cục bộ; cần nộp gói này lên Drive, nhóm dùng thảo luận nội bộ thay form; 6 ca khó đã kiểm đạt theo xác nhận nhóm. Frame và contact sheet đang được Git ignore; các thay đổi code/tài liệu mới chưa push.

## Sửa XML theo kết luận EC-05/06

Đã xoá traffic_light track 3 của c09; đặt outside=1 tại frame 6 của lane track 2 c10 và bỏ các hình sau đó. Các track khác giữ nguyên; kiểm XML đạt. Log và SHA256 ở qc_fixes_c09_c10.json; bản gốc ở raw/c09_c10_before_edge_fixes/. Chưa nhập lại CVAT. Nhóm xác nhận cả 6 ca đã đối chiếu XML và kiểm đạt. IAA đã đo vẫn giữ nguyên, không suy ra các chỉ số tự cải thiện từ xác nhận này.

Review bổ sung của Châu tại commit c20bff4 được giữ nguyên trong review_history/. Các ghi nhận QCV bổ sung trong review đó chưa có kết quả xử lý riêng; không coi là đã đóng chỉ vì 6 ca EC đã được xác nhận đạt.
