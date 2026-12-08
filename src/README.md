# Bonus — Kiểm tra thiếu pose

`check_pose_coverage.py` tìm person trong OMS chưa có đủ skeleton cùng ảnh và
cùng ghế, chỉ trên ảnh có `pose_required=true` trong manifest. Công cụ tái sử dụng
bộ đọc XML và validator của `oms_lab`, không cần thêm thư viện và không sửa nhãn.

Chạy từ gốc repo, sau khi kích hoạt `.venv`:

```powershell
python -m src.check_pose_coverage
python -m pytest tests/test_pose_coverage.py -q
```

Nếu chưa kích hoạt môi trường, thay `python` bằng `& .\.venv\Scripts\python.exe`.
Đầu vào cố định là `exports/after/oms.xml`, `exports/after/pose.xml` và
`qc/pack_manifest.jsonl`. Công cụ chạy `verify-submission` trước; hồ sơ cần đủ
các tệp bắt buộc và qua kiểm tra định dạng/schema để được đối chiếu coverage.

Kết quả trên bản XML hiện tại:

```text
REVIEW_MISSING_POSE d22_wa05.jpg seat=S3 person=1 pose=0 missing=1
Pose coverage: 1 image/seat case(s) need human review.
```

Reviewer mở ảnh wa05 trong CVAT, đối chiếu person S3 với guideline scope
(ít nhất 6 điểm visible và một mốc đầu visible/occluded). Nếu đủ điều kiện thì
bổ sung skeleton; nếu không, ghi lý do và bằng chứng vào review log/báo cáo.
Công cụ chỉ xác định ca cần xem, chưa kết luận người trong wa05 đủ scope.

Giới hạn: công cụ đếm person/skeleton theo ảnh và ghế, không tự xác định scope,
không đánh giá tọa độ hay chất lượng pose. Hai người cùng ghế có thể đủ số
skeleton nhưng liên kết sai người; reviewer vẫn phải kiểm bằng ảnh. Khi cần
ghép đúng danh tính từng người, dùng person links. Các cảnh báo không làm lệnh
thất bại (exit 0); đầu vào không hợp lệ dùng mã lỗi của validator hiện có.

Test bao phủ: thiếu skeleton, đủ skeleton khác thứ tự/ID, sai ảnh hoặc ghế,
bỏ qua ảnh không yêu cầu pose và box không phải person, hai person cùng ghế,
và dừng khi hồ sơ đầu vào không hợp lệ.

Nguồn mã tái sử dụng: `oms_lab/normalize.py` và `oms_lab/submission.py` trong repo.
Phần bonus được soạn với hỗ trợ của OpenAI Codex; quyết định gán nhãn/scope
vẫn cần thành viên nhóm kiểm lại trên ảnh gốc.
