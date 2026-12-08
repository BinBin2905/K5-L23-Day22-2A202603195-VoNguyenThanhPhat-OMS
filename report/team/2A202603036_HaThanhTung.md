# Báo cáo cá nhân Day 22 OMS

- Họ tên: Hà Thanh Tùng
- Mã học viên: 2A202603036
- Nhóm: cyberVin
- Lớp: Level 2 — Ca sáng
- Gói đề: class-a

## Phần việc phụ trách

Tôi phụ trách review, kiểm tra QC, ghi nhận các vấn đề trong qc_form.csv và review_log.csv. Tôi chạy checker, đối chiếu bản trước và sau review, tổng hợp kết quả vào báo cáo nhóm và đề xuất quyết định bàn giao.

## Đóng góp và kiểm chéo

Tôi rà soát 20 ảnh OMS theo 8 câu hỏi QC và kiểm các trường hợp cần xem lại trong task Pose. Tôi đối chiếu cảnh báo của checker với ảnh và ghi lý do sửa hoặc giữ nguyên nhãn.

Qua review, nhóm sửa tuổi của trẻ tại wa15, bật can_review cho các box trẻ và bổ sung Occluded cho ghế trẻ em tại wa04, wa05, wa08, wa15. Belt ở wa05 và wa18 được đổi thành unknown do thiếu bằng chứng rõ. Box person của hai ảnh được giữ nguyên sau khi kiểm phần người nhìn thấy.

Với pose wa09, người cúi sát mép phải và nhiều khớp bị che. Tôi ghi lý do giữ UNCERTAIN_SCOPE để Coach đối chiếu khi chấm.

Bản cuối có 0 ERROR và 9 REVIEW. Tôi hoàn thành phiếu QC, review log và tổng hợp kết quả trong group_report.md.

## Bằng chứng

- Phiếu QC: qc/qc_form.csv.
- Các vấn đề và cách xử lý: qc/review_log.csv.
- XML trước review: exports/before/oms.xml và exports/before/pose.xml.
- XML sau review: exports/after/oms.xml và exports/after/pose.xml.
- Kết quả checker: reports/after/summary.json và reports/after/issues.csv.
- Báo cáo nhóm: report/team/group_report.md.
- Ca khó: nhãn tuổi wa15; belt và box wa05, wa18; pose wa09.
- Phân công nhóm: TEAM.md.