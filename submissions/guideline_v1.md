# Guideline v1 - Nhóm S

Ngày: 04/12/2026. Nhóm tự thảo luận và thống nhất nội bộ; chưa gửi form đề xuất hoặc có bản duyệt coach. Giữ 5 lớp và thuộc tính của Road v2.0 trong labels.json.

## 1. Lớp và thuộc tính
- traffic_light: rectangle; color = red / yellow / green / off / unknown, mutable.
- traffic_sign: rectangle; group = cam / nguy_hiem / hieu_lenh / chi_dan / phu / unknown, immutable.
- lane: polyline; style = solid / dashed / double_solid / double_dashed / unknown; color = white / yellow / unknown, mutable.
- stop_line: polyline. crosswalk: polygon. Hai lớp này không có thuộc tính phụ.

## 2. Hình học và thuộc tính
- Lane và stop_line: đặt đường giữa vạch sơn, kiểm từng keyframe và frame nội suy; mục tiêu độ lệch không quá 5 px. Không lấy bóng hoặc ánh phản chiếu làm vạch.
- Nét đứt dùng dashed, nét liền dùng solid; không đổi thành solid chỉ vì một phần bị xe che. Nếu không đủ căn cứ, dùng unknown và ghi ca khó.
- Crosswalk: polygon theo ranh giới vùng vạch qua đường. Box đèn/biển ôm sát đối tượng nhìn thấy; không gán vật quay lưng hoặc quá mờ để nhận diện.
- Biển chỉ chọn chi_dan khi nhận ra biển chỉ dẫn; giữ unknown nếu chưa xác định được. Không thay unknown hàng loạt chỉ để tăng kappa.

## 3. Năm quy tắc video
1. Dùng Track và keyframe nội suy. Giữ ID cho cùng đối tượng vật lý xuyên suốt clip; không xoá rồi tạo lại ID để sửa hình.
2. EC-03 c02: bỏ phần lane bị che, không nội suy vẽ xuyên vùng không nhìn thấy. Với đối tượng khác bị che tạm: giữ ID và bật occluded; kiểm hình nội suy, không tạo polyline có hai điểm trùng nhau.
3. Đối tượng ra khỏi khung hoặc biến mất đến hết clip: bật outside tại frame đầu tiên biến mất. EC-06 c10: lane bị che đến hết clip, đặt outside từ frame 6.
4. EC-01: lane tách theo từng đoạn vạch vật lý, mỗi đoạn có track riêng và giữ ID qua thời gian. EC-04: tách crosswalk bị che thành các mảnh nhìn thấy. EC-05: bỏ đèn quá xa tại c09 f14. Quy tắc nhóm đã chốt; reviewer chưa xác nhận c01 và còn lỗi QA.
5. Thuộc tính mutable chỉ đổi khi đối tượng thay đổi thật. Kiểm lại mẫu A-B-A; dùng unknown khi không đọc được, không đoán màu đèn.

## 4. Không gán và kiểm tra cuối
Không gán xe, người, chữ in trên video, GPS, logo, capo, kính bẩn hoặc phản chiếu. Ảnh minh chứng phải che mặt, biển số và GPS. Kiểm đủ frame, track ngắn, ID, occluded/outside và thuộc tính trước khi xuất XML. c02 gold được Châu xác nhận; c01 là bản tham chiếu Dũng, chưa được reviewer chốt.

## 5. Phạm vi áp dụng
Thay đổi chi tiết nằm trong changelog.md. Nhóm đã chốt quy tắc cho cả 6 ca EC-01 đến EC-06; ưu tiên review Châu: c01 chưa xác nhận, còn lỗi QA chưa xử lý. Chưa gửi form coach. QA 60 mẫu c03-c10 có 1 lỗi chính và 4 ghi nhận nhẹ theo Châu; kết quả này không xoá bất đồng IAA ở c01/c02.
