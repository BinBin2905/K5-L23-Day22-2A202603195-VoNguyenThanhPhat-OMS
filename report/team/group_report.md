# Báo cáo nhóm Day 22 OMS

## Seat map và bộ dữ liệu

- Nhóm: cyberVin.
- Lớp: Level 2 — Ca sáng.
- Gói dữ liệu: class-a.
- Bộ bài làm: 20 ảnh d22_wa01.jpg–d22_wa20.jpg.
- Seat map: config/seat_maps/zoe_rear.json.
- Nguồn: SVIRO / DFKI, ảnh tổng hợp cabin Renault Zoe.
- Giấy phép: CC BY-NC-SA 4.0. Dữ liệu dùng cho thực hành phi thương mại theo quy định của lớp.

Camera quan sát hàng ghế sau. S3 là ghế bên trái ảnh, S4 là ghế giữa và S5 là ghế bên phải ảnh. S1 và S2 không nằm trong góc camera. Nhóm xác định seat theo vị trí hông trên ghế, không chỉ dựa vào vị trí đầu hoặc tâm box.

Bài làm gồm OMS trên 20 ảnh và pose trên 8 ảnh: wa01, wa03, wa04, wa05, wa08, wa09, wa13 và wa20.

## Before/after và ca khó

Nhóm lưu bản gán trước review trong `exports/before/` và bản cuối trong `exports/after/`. Mỗi thư mục gồm hai tệp `oms.xml` và `pose.xml`.

Ở lượt kiểm tra thứ hai, nhóm rà soát lại cả task OMS và Pose, đối chiếu nhãn với ảnh và ghi các vấn đề vào review log. Bản before được giữ nguyên để làm bằng chứng trước khi sửa.

Các thay đổi chính:

| Ảnh                                      | Vấn đề phát hiện                                             | Cách xử lý                                                                                                |
| ---------------------------------------- | ------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------- |
| wa04, wa05, wa08, wa13, wa17, wa18, wa20 | Box có nhãn child chưa bật can_review                        | Kiểm lại nhãn tuổi và bật can_review                                                                      |
| wa15                                     | Trẻ ở ghế S5 bị gán adult và chưa bật can_review             | Sửa age thành child và bật can_review                                                                     |
| wa04, wa05, wa08                         | Child_seat S3 bị trẻ che một phần nhưng occluded=false       | Bật occluded=true                                                                                         |
| wa15                                     | Child_seat S5 bị trẻ che một phần nhưng occluded=false       | Bật occluded=true                                                                                         |
| wa05, wa18                               | Chưa đủ bằng chứng rõ để xác định trạng thái dây an toàn     | Đổi belt thành unknown                                                                                    |
| wa05, wa18                               | Có nghi vấn box chưa bao hết phần chân                       | Kiểm lại phần người nhìn thấy và giữ nguyên box                                                           |
| wa05                                     | Person có dưới 6 điểm visible theo xác nhận của người review | Nhóm quyết định không gán skeleton do thiếu căn cứ đặt điểm; giữ box OMS và đề nghị Coach đối chiếu scope |
| wa09                                     | Skeleton có dưới 6 điểm visible                              | Giữ UNCERTAIN_SCOPE và ghi lý do để Coach đối chiếu                                                       |

Ở wa05 và wa18, nhóm kiểm lại phạm vi box trên CVAT và xác nhận phần người nhìn thấy đã nằm trong box. Vì vậy, nhóm giữ nguyên tọa độ thay vì mở rộng theo phần không quan sát được.

Ở wa09, người cúi sát mép phải và nhiều khớp bị che. Nhóm giữ trạng thái điểm theo bằng chứng trong ảnh, không đổi điểm thành visible chỉ để làm mất cảnh báo. Skeleton được giữ ở UNCERTAIN_SCOPE.

Ở wa05, người review xác nhận có dưới 6 điểm visible do nhiều mốc bị che và ảnh tối. Nhóm quyết định không gán skeleton, giữ box person trong OMS và ghi ngoại lệ để Coach đối chiếu.

Kết quả checker:

| Nội dung                               | Before | After |
| -------------------------------------- | -----: | ----: |
| Số ảnh sau chuẩn hóa chung OMS và Pose |     20 |    20 |
| Số box                                 |     39 |    39 |
| Số skeleton                            |      9 |     9 |
| ERROR                                  |      0 |     0 |
| REVIEW                                 |      8 |     9 |

Bản cuối gồm 20 box person, 14 box child_seat và 5 box item. File Pose chứa đủ 8 ảnh theo danh sách yêu cầu; 7 ảnh có tổng cộng 9 skeleton, riêng wa05 không có skeleton theo quyết định review nêu trên.

Bản before có 7 cảnh báo R_CHILD_REVIEW_FLAG và 1 R_SCOPE. Sau khi sửa, bản after có 8 R_PENDING do các box trẻ đã bật can_review và 1 R_SCOPE tại wa09. Vì vậy, số REVIEW tăng từ 8 lên 9 không có nghĩa là số lỗi tăng.

## QC và quyết định bàn giao

Nhóm đã hoàn thành [phiếu QC](../../qc/qc_form.csv) và [review log](../../qc/review_log.csv). Bản cuối có 0 ERROR và 9 REVIEW, gồm 8 R_PENDING do bật can_review cho trẻ và 1 R_SCOPE tại wa09 đã được kiểm tra, ghi rõ lý do giữ nguyên.

**Quyết định QC của nhóm: Release.** Cả 8 mục QC đều đạt; các vấn đề phát hiện đã được sửa hoặc giải thích trong review log. Ảnh wa05 không gán skeleton theo quyết định của người review do có dưới 6 điểm visible và thiếu căn cứ đặt điểm. Pose wa09 được giữ ở UNCERTAIN_SCOPE. Đây là kết luận từ quá trình kiểm tra của nhóm, chưa bao gồm kết quả chấm với gold; Coach đối chiếu và duyệt quyết định cuối cùng.

## Phân công và lệnh chạy lại

Phân công chi tiết được ghi trong [TEAM.md](../../TEAM.md):

- Võ Nguyễn Thành Phát: điều phối nhóm, OMS wa01–wa05 và pose wa01, wa03, wa04, wa05.
- Phạm Trọng Hiện: OMS wa06–wa10 và pose wa08, wa09, wa13, wa20.
- Đặng Minh Huy: kiểm và sửa prelabel OMS wa11–wa20.
- Hà Thanh Tùng: kiểm tra QC, ghi review log, chạy checker và tổng hợp kết quả trước/sau.
- Trương Tuấn Vũ: kiểm chéo OMS wa08, wa11, wa13, wa15, wa17 và pose wa08, wa13, wa20.

Hà Thanh Tùng phụ trách chạy các lệnh sau từ thư mục gốc sau khi kích hoạt `.venv`:

```powershell
python -m oms_lab normalize --input exports/before --manifest work/images.jsonl --out work/before
python -m oms_lab check --input work/before --out reports/before --config config/lab.yaml

python -m oms_lab normalize --input exports/after --manifest work/images.jsonl --out work/after
python -m oms_lab check --input work/after --out reports/after --config config/lab.yaml

python -m oms_lab compare --before reports/before --after reports/after --out reports/compare

python -m oms_lab strip-metadata
python -m oms_lab verify-submission
```

Võ Nguyễn Thành Phát kiểm tra đủ tệp, tổng hợp báo cáo và thực hiện commit, push, tạo tag nộp bài.

### Bonus — Công cụ kiểm thiếu pose

Mã: [src/check_pose_coverage.py](../../src/check_pose_coverage.py).
Hướng dẫn và giới hạn: [src/README.md](../../src/README.md).
Test: [tests/test_pose_coverage.py](../../tests/test_pose_coverage.py).

```powershell
python -m src.check_pose_coverage
python -m pytest tests/test_pose_coverage.py -q
```

Sau khi kiểm định dạng bài nộp, công cụ đếm person và skeleton cùng ảnh/cùng ghế
trên danh sách `pose_required=true`. Một skeleton không được tính cho hai person.
Kết quả trên XML hiện tại:

```text
REVIEW_MISSING_POSE d22_wa05.jpg seat=S3 person=1 pose=0 missing=1
Pose coverage: 1 image/seat case(s) need human review.
```

Theo quyết định của reviewer ghi trong `qc/review_log.csv`, person S3 tại wa05
có dưới 6 điểm visible và thiếu căn cứ đặt điểm nên nhóm không gán skeleton,
giữ box OMS
