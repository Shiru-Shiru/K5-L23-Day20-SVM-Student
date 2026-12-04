# Báo cáo Lab Day 20 - Nhóm S

Ngày cập nhật: 04/12/2026. Quyết định hiện tại: **Hold**. Đã hoàn thiện tài liệu và xuất PDF; còn quyền sử dụng c01/c02. Ưu tiên kết luận reviewer Châu; còn lỗi QA và c01 chưa chốt gold.

## 1. Phân công

| Thành viên | MSV | Round 1 | Round 2 |
| --- | --- | --- | --- |
| Nguyễn Hồng Sơn | 2A202603098 | Data Lead, annotator 1, overlap c01/c02 | Sửa nhãn, điều phối dữ liệu |
| Vũ Minh Châu | 2A202603102 | Annotator 2, c03/c04 và overlap | Duyệt QA, chốt team-gold |
| Nguyễn Mạnh Dũng | 2A202603197 | Annotator 3, c05/c06 và overlap | Guideline, quyết định, slide |
| Phạm Hoàng Minh | 2A202603064 | Reviewer/QA, c07/c08 | Sửa nhãn |
| Hoàng Bá Đạt | 2A202603100 | Guideline Owner, c09/c10 | Sửa nhãn |

## 2. Dữ liệu và nguồn

Quy mô nhóm: 10 clip × 4 giây × 5 fps = 200 frame, rộng 1280 px. c01/c02 là overlap; c03–c10 là clip riêng. Đã nhập đủ 200 frame từ các gói ZIP, kiểm kích thước/thứ tự và không trùng byte trong từng clip. Đã tạo contact_sheet.jpg gồm 200 ảnh thu nhỏ làm mờ, ghi clip và frame. Xem sources.csv và submission_checklist.md.

| Clip | Nguồn và trạng thái |
| --- | --- |
| c01/c02 | Đã có URL YouTube; không có giấy phép/đồng ý sử dụng. QCD-25: Hold. |
| c03/c04 | Dashcam người thân; đồng ý nội bộ theo bảng nguồn. |
| c05/c06 | Vietnam Silent Routes; CC Attribution theo sources.txt trong ZIP và bản kiểm metadata yt-dlp; minh chứng ở source_evidence/. |
| c07/c08 | YouTube; Creative Commons theo xác nhận của nhóm. |
| c09/c10 | Creative Commons theo bảng nguồn. |

Preview ngày bắt đầu tại 04:45, đêm tại 13:30 theo xác nhận. c05 lấy từ giây 43 của preview, thành 05:28 video gốc; c06 lấy từ giây 26, thành 13:56 video gốc. Đây là phép quy đổi theo xác nhận, chưa đo kiểm lại video. Ngày quay c05/c06 chưa xác định.

## 3. Pre-label

Đã khôi phục nguyên byte prelabel_c01.xml và prelabel_c02.xml từ commit 907a983. Chạy lại code/prelabel_acceptance.py so với XML Round 1 của Sơn:

| Clip | Track pre-label | Giữ | Sửa | Xoá | Bỏ sót |
| --- | ---: | ---: | ---: | ---: | ---: |
| c01 | 5 | 0 | 0 | 5 | 2 |
| c02 | 7 | 0 | 0 | 7 | 3 |

Tỉ lệ xoá 100% theo phép ghép track của script. Track không khớp không tự chứng minh model nhận diện giả toàn bộ. Pre-label có drivable/road_curb ngoài 5 lớp đã chọn. Nhóm chuyển sang gán tay bằng Track và nội suy. Báo cáo chạy cũ ghi YOLO11n và SegFormer; chưa có log inference gốc. Log phép đối chiếu tái tính và SHA256 ở prelabel_logs/; chi tiết ở prelabel_report.md.

Hai clip chỉ có 5 và 7 track pre-label, chưa đạt yêu cầu kiểm 10 track trên một clip.

## 4. Guideline và reviewer

Đã có guideline v0/v1 PDF và changelog. Nhóm dùng thảo luận nội bộ thay form. Các quyết định quy tắc của nhóm không tự thay thế kết quả kiểm nhãn của reviewer.

## Kết luận chính theo review của Châu

Ưu tiên review commit c20bff4 theo yêu cầu nhóm. Team-gold c02 đã được Châu xác nhận đồng thuận với Châu v0 và Dũng v1. Team-gold c01 hiện chỉ là bản tham chiếu của Dũng, CHƯA được Châu xác nhận adjudication; cần đối chiếu từng frame trước khi dùng làm gold đã duyệt. Không xoá hoặc thay XML gốc để làm tăng đồng thuận.

Phiếu QA chính dùng 60 mẫu c03-c10 của Châu: 1 lỗi chính QC1-02 ở c08 f5 track 9 (crosswalk xuất polyline thay vì polygon), tương ứng 1/60 = 1,67%. Có thêm 4 ghi nhận nhẹ: c05 track 7 ngoài/che tạm (2 đoạn), c04 lane track 1 trượt đỉnh f18-f19, c07 traffic_light track 28 chỉ một frame và thiếu color. Giữ mã/mức lỗi theo reviewer; chưa tự đổi mức hoặc đóng lỗi. Những ghi nhận này không được xoá bởi xác nhận 6 ca EC trước đó.

Đã sửa XML EC-05/06 ở c09/c10 sau bản review. Các mẫu c10 track 2 f12/f15 trong phiếu Châu là kết quả trước sửa, chưa phải kiểm lại bản XML mới. Giữ nguyên dấu vết review, không đánh dấu đã tái kiểm.

## 5. IAA và hồ sơ

Bảng đủ ba cặp trên c01/c02 ở cả v0/v1 nằm trong iaa_report.md; log và SHA256 giữ nguyên. Kappa style c01 tăng lên 1 nhưng độ lệch hình học Sơn-Dũng còn 10,36 px. c02 không có lane ghép với Sơn nên phải đọc là N/A, không phải lệch 0 px.

Hồ sơ có đủ 200 frame, contact sheet, XML, PDF guideline, slide 5 trang, log tái tính pre-label. Quyết định Hold theo decision.md. Frame/contact sheet gửi Drive; chưa xác nhận nộp Drive/LMS. Bản review gốc và hồ sơ trước khi ưu tiên Châu giữ tại review_history/.
