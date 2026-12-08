# Báo cáo cá nhân Day 22 OMS

- Họ tên: Trương Tuấn Vũ
- Mã học viên: 2A202603078
- Nhóm: cyberVin
- Lớp: Level 2 — Ca sáng
- Gói đề: class-a

## Phần việc phụ trách

Tôi phụ trách review, kiểm tra QC và ghi nhận các vấn đề trong qc/qc_form.csv, qc/review_log.csv. Tôi chạy checker, đối chiếu bản trước và sau review, tổng hợp kết quả vào báo cáo nhóm và đề xuất quyết định bàn giao.

## Đóng góp và kiểm chéo

Tôi rà soát 20 ảnh OMS theo 8 câu hỏi QC và kiểm các trường hợp cần xem lại trong task Pose. Tôi đối chiếu kết quả checker với ảnh, ghi lý do sửa hoặc giữ nguyên nhãn trong review log.

Qua review, nhóm sửa nhãn tuổi của trẻ tại wa15, bật can_review cho các box trẻ và bổ sung Occluded cho ghế trẻ em tại wa04, wa05, wa08, wa15. Nhãn belt ở wa05 và wa18 được đổi thành unknown do thiếu bằng chứng rõ. Hai box person tại wa05 và wa18 được giữ nguyên sau khi kiểm phần người nhìn thấy.

Với pose wa09, người cúi sát mép phải và nhiều khớp bị che. Tôi ghi nhận lý do giữ UNCERTAIN_SCOPE để Coach đối chiếu khi chấm.

Sau khi kiểm lại, bản cuối có 0 ERROR và 9 REVIEW. Tôi hoàn thành phiếu QC, review log và tổng hợp kết quả trong group_report.md.

## Bằng chứng

- Phiếu kiểm tra 8 mục: qc/qc_form.csv.
- Các vấn đề và cách xử lý: qc/review_log.csv.
- XML trước review: exports/before/oms.xml và exports/before/pose.xml.
- XML sau review: exports/after/oms.xml và exports/after/pose.xml.
- Kết quả checker: reports/after/summary.json và reports/after/issues.csv.
- Báo cáo nhóm: report/team/group_report.md.
- Ca khó: nhãn tuổi wa15; belt và box wa05, wa18; pose wa09.
- Thông tin phân công: TEAM.md.