# Báo cáo cá nhân Day 22 OMS

- Họ tên: Phạm Trọng Hiện
- Mã học viên: 2A202603218
- Nhóm: cyberVin
- Lớp: Level 2 — Ca sáng
- Gói đề: class-a

## Phần việc phụ trách

Tôi phụ trách gán nhãn OMS cho các ảnh wa06–wa10 và pose cho wa08, wa09, wa13, wa20. Với OMS, tôi kiểm các lớp person, child_seat, item cùng thuộc tính theo guideline. Với pose, tôi kiểm đủ 17 ID, vị trí điểm và trạng thái visible, occluded, outside.

## Đóng góp và kiểm chéo

Tôi rà soát nhãn trong phạm vi phụ trách và phối hợp với reviewer để xử lý các mục cần xem lại. Khi kiểm pose wa09, người trong ảnh cúi sát mép phải và nhiều khớp bị che nên skeleton có dưới 6 điểm visible. Nhóm giữ UNCERTAIN_SCOPE và ghi lý do trong review log, không chuyển các điểm bị che thành visible chỉ để hết cảnh báo.

## Bằng chứng

- Phạm vi OMS: d22_wa06.jpg–d22_wa10.jpg.
- Phạm vi pose: d22_wa08.jpg, d22_wa09.jpg, d22_wa13.jpg, d22_wa20.jpg.
- Nhãn trước review: exports/before/oms.xml và exports/before/pose.xml.
- Nhãn sau review: exports/after/oms.xml và exports/after/pose.xml.
- Ca pose wa09: mục R_SCOPE trong qc/review_log.csv.
- Kết quả checker chung của nhóm: reports/after/summary.json ghi nhận 0 ERROR và 9 REVIEW.