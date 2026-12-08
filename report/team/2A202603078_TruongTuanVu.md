# Báo cáo cá nhân Day 22 OMS

- Họ tên: Trương Tuấn Vũ
- Mã học viên: 2A202603078
- Nhóm: cyberVin
- Lớp: Level 2 — Ca sáng
- Gói đề: class-a 

## Phần việc phụ trách
Tôi phụ trách gán độc lập lần hai cho OMS trên wa08, wa11, wa13, wa15, wa17 và pose trên wa08, wa13, wa20. Lượt gán được thực hiện trong buổi sáng theo phạm vi nhóm phân công, giữ bản riêng để reviewer đối chiếu.

Với OMS, tôi kiểm lớp person, child_seat, item, phạm vi box và các thuộc tính seat, age, belt, can_review. Với pose, tôi kiểm đủ ID 1–17 theo phía ảnh, thuộc tính seat và trạng thái visible, occluded, outside.

## Đóng góp và kiểm chéo

Sau khi hoàn thành lượt gán, tôi bàn giao kết quả để Hà Thanh Tùng đối chiếu với bản đầu. Tôi phối hợp xem lại các trường hợp khác nhau và thống nhất cách xử lý theo ảnh và guideline.

Trong phạm vi ảnh phụ trách, kết quả review chung của nhóm gồm sửa tuổi của person S5 tại wa15 thành child, bật can_review cho các box trẻ và bổ sung Occluded cho child_seat bị người che tại wa08, wa15.

Với pose wa08, wa13 và wa20, tôi tập trung kiểm vị trí các mốc, tránh nhầm phía ảnh và giữ trạng thái điểm theo phần quan sát được. Kết quả thống nhất được đưa vào bản XML sau review.

## Bằng chứng

- Phạm vi gán độc lập OMS: d22_wa08.jpg, d22_wa11.jpg, d22_wa13.jpg, d22_wa15.jpg, d22_wa17.jpg.
- Phạm vi gán độc lập pose: d22_wa08.jpg, d22_wa13.jpg, d22_wa20.jpg.
- Bản gán độc lập: các tệp xuất trong lượt làm buổi sáng được bàn giao cho reviewer.
- Người đối chiếu: Hà Thanh Tùng.
- wa08: bản cuối đã bật can_review cho box trẻ và Occluded cho child_seat S3.
- wa13, wa17: bản cuối đã bật can_review cho box trẻ.
- wa15: person S5 được sửa thành child và bật can_review; child_seat S5 được bật Occluded.
- Bản nhãn trước review: exports/before/oms.xml và exports/before/pose.xml.
- Bản nhãn thống nhất sau review: exports/after/oms.xml và exports/after/pose.xml.
- Phân công nhóm: TEAM.md.