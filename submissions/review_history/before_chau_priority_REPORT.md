# Báo cáo Lab Day 20 - Nhóm S

Ngày cập nhật: 04/12/2026. Quyết định hiện tại: **Hold**. Đã hoàn thiện tài liệu và xuất PDF; còn quyền sử dụng c01/c02. Nhóm xác nhận đã đối chiếu XML và kiểm đạt 6 ca.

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

## 4. Guideline và ca khó

Đã hoàn thiện guideline_v1.md, changelog.md và PDF v0/v1. V1 làm rõ tim vạch, style, occluded/outside, hình nội suy và nhóm biển báo. Nhóm tự bàn và thống nhất nội bộ; chưa gửi form, không ghi coach duyệt qua form.

Changelog ghi các thay đổi nội bộ, bao gồm: lane.style c01; occluded/outside và hình học; traffic_sign.group c02. Mã CR trong script cũ không phải mã form thật. edge_cases.csv có 6 ca; Nhóm xác nhận đã đối chiếu XML và kiểm đạt cả 6 ca; đã đóng theo xác nhận trong edge_cases.csv.

## 5. IAA và team-gold

Đã tính đủ ba cặp Sơn–Châu, Sơn–Dũng, Châu–Dũng trên c01/c02 ở cả v0 và v1. Bảng đầy đủ ở iaa_report.md; đầu vào và SHA256 ở iaa_round1/ và iaa_round2/.

Cặp Sơn–Dũng: F1 c01 0.205 thành 0.217, lệch lane 10.49 thành 10.36 px, kappa style 0 thành 1. c02 F1 0.615 thành 0.610, không có lane ghép được, kappa group 1 thành 0. Lane chưa đạt mục tiêu ≤5 px. N/A không có nghĩa là lệch 0 px. ID switch 0 là số đếm của script, cần đọc cùng kiểm hình.

Châu chốt team-gold theo XML v1 cuối của Dũng, theo xác nhận nhóm. Giữ nguyên XML gốc Round 1. V1 Châu dùng file không hậu tố v1, theo xác nhận đây là bản cuối.

## 6. QA và quyết định

qc2_sheet.csv có 60 mẫu từ clip riêng c05/c06, người duyệt Vũ Minh Châu. Không ghi nhận lỗi (0/60); nhóm xác nhận 23 mẫu chờ trước đó đạt. Tỉ lệ chỉ áp dụng cho mẫu kiểm. 60 dòng overlap c01 giữ riêng tại qc_overlap_review.csv, không cộng vào mẫu clip riêng.

Đã đóng ghi nhận thiếu nguồn c05/c06 và thiếu frame c07/c08. c01/c02 vẫn thiếu giấy phép/đồng ý sử dụng. Hold theo decision.md; không kết luận Release từ riêng QA 0/60.

## 7. Hồ sơ và việc còn lại

Đã có guideline_v0.pdf, guideline_v1.pdf, present.pdf (5 slide), changelog, XML pre-label khôi phục và log đối chiếu. Tái tạo PDF bằng python code/build_submission_docs.py (reportlab, PyMuPDF và Arial trên Windows).

Còn cần nhóm xử lý: quyền sử dụng c01/c02; nhóm dùng thảo luận nội bộ thay form; lưu xác nhận đã kiểm đạt 6 ca; IAA hiện có vẫn giữ nguyên. Nộp gói frame/contact sheet qua Drive nhóm; mỗi người tự làm Exit ticket/Retro. Chưa xác nhận nộp Drive/LMS.

## Sửa XML theo kết luận EC-05/06

Đã xoá traffic_light track 3 của c09; đặt outside=1 tại frame 6 của lane track 2 c10 và bỏ các hình sau đó. Các track khác giữ nguyên; kiểm XML đạt. Log và SHA256 ở qc_fixes_c09_c10.json; bản gốc ở raw/c09_c10_before_edge_fixes/. Chưa nhập lại CVAT. Nhóm xác nhận cả 6 ca đã đối chiếu XML và kiểm đạt. IAA đã đo vẫn giữ nguyên, không suy ra các chỉ số tự cải thiện từ xác nhận này.

Review bổ sung của Châu tại commit c20bff4 được giữ nguyên trong review_history/. Các ghi nhận QCV bổ sung trong review đó chưa có kết quả xử lý riêng; không coi là đã đóng chỉ vì 6 ca EC đã được xác nhận đạt.
