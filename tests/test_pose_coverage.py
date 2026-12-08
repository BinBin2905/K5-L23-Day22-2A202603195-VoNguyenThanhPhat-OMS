from src.check_pose_coverage import main, missing_pose_cases


MANIFEST = {
    "required.jpg": {"image_uid": "required", "pose_required": True},
    "oms_only.jpg": {"image_uid": "oms_only", "pose_required": False},
}


def person(image_uid="required", seat="S3"):
    return {"image_uid": image_uid, "seat": seat, "label": "person"}


def test_missing_pose_including_empty_pose_image():
    assert missing_pose_cases([person()], [], MANIFEST) == [{
        "file_name": "required.jpg", "seat": "S3",
        "n_person": 1, "n_pose": 0, "missing": 1,
    }]


def test_matching_pose_ignores_shape_id_and_order():
    boxes = [dict(person(), annotation_uid="box-99"), person(seat="S5")]
    poses = [person(seat="S5"), dict(person(), annotation_uid="skeleton-1")]
    assert missing_pose_cases(boxes, poses, MANIFEST) == []


def test_pose_must_match_both_image_and_seat():
    poses = [person(image_uid="oms_only"), person(seat="S5")]
    assert missing_pose_cases([person()], poses, MANIFEST)[0]["missing"] == 1


def test_oms_only_images_and_non_person_boxes_are_ignored():
    boxes = [person(image_uid="oms_only"), dict(person(), label="child_seat")]
    assert missing_pose_cases(boxes, [], MANIFEST) == []


def test_one_skeleton_cannot_cover_two_people_at_same_seat():
    boxes = [person(), person()]
    assert missing_pose_cases(boxes, [person()], MANIFEST)[0] == {
        "file_name": "required.jpg", "seat": "S3",
        "n_person": 2, "n_pose": 1, "missing": 1,
    }
    assert missing_pose_cases(boxes, [person(), person()], MANIFEST) == []


def test_cli_stops_on_invalid_submission(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    assert main() == 3
    captured = capsys.readouterr()
    assert "missing input" in captured.err
    assert "Pose coverage:" not in captured.out
