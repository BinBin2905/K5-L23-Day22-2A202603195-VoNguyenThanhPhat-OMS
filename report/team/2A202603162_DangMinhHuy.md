# Báo cáo cá nhân Day 22 OMS

- Họ tên: Đặng Minh Huy
- Mã học viên: 2A202603162
- Nhóm: cyberVin
- Lớp: Level 2 — Ca sáng
- Gói đề: class-a

## Phần việc phụ trách

Tôi phụ trách kiểm và sửa prelabel OMS cho các ảnh wa11–wa20. Tôi đối chiếu từng ảnh để kiểm lớp person, child_seat, item, phạm vi box và các thuộc tính seat, age, belt, can_review, Occluded.

## Đóng góp và kiểm chéo

Tôi rà soát nhãn khởi tạo theo ảnh và guideline, phối hợp với reviewer để xử lý các vấn đề được ghi trong review log.

Ở wa15, trẻ ngồi trên ghế trẻ em S5 bị gán age=adult. Sau khi đối chiếu, nhóm sửa thành child và bật can_review. Nhóm cũng bổ sung Occluded cho ghế trẻ em bị người che tại ảnh này.

Ở wa18, vùng thân khó quan sát nên nhóm đổi belt thành unknown. Box person được giữ nguyên sau khi kiểm lại phần người nhìn thấy.

## Bằng chứng

- Phạm vi OMS: d22_wa11.jpg–d22_wa20.jpg.
- Nhãn khởi tạo: data/prelabels/work_noisy.xml.
- Bản trước review: exports/before/oms.xml.
- Bản sau review: exports/after/oms.xml.
- Các vấn đề về tuổi, can_review và Occluded tại wa15: qc/review_log.csv.
- Kết quả kiểm belt và box tại wa18: qc/review_log.csv.
- Thông tin phân công: TEAM.md.