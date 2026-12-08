"""Report person boxes without enough matching poses; scope needs human review."""

from collections import Counter
from pathlib import Path

from oms_lab.__main__ import main as lab_main
from oms_lab.normalize import load_manifest_by_name, normalize_xml


def missing_pose_cases(boxes: list[dict], poses: list[dict], manifest: dict) -> list[dict]:
    required = {
        row["image_uid"]: name
        for name, row in manifest.items() if row["pose_required"] is True
    }
    people = Counter(
        (box["image_uid"], box["seat"])
        for box in boxes
        if box["label"] == "person" and box["image_uid"] in required
    )
    skeletons = Counter(
        (pose["image_uid"], pose["seat"])
        for pose in poses if pose["label"] == "person"
    )
    cases = []
    # shortcut: counts per seat cannot identify people; use person links when identity matching is needed.
    for (image_uid, seat), count in sorted(people.items()):
        n_pose = skeletons[image_uid, seat]
        if n_pose < count:
            cases.append({
                "file_name": required[image_uid], "seat": seat,
                "n_person": count, "n_pose": n_pose, "missing": count - n_pose,
            })
    return cases


def main() -> int:
    # Reuse the submission validator before comparing potentially invalid annotations.
    result = lab_main(["verify-submission"])
    if result:
        return result
    manifest = load_manifest_by_name(Path("qc/pack_manifest.jsonl"))
    oms = normalize_xml(Path("exports/after/oms.xml"), manifest)
    pose = normalize_xml(Path("exports/after/pose.xml"), manifest)
    cases = missing_pose_cases(oms["boxes"], pose["poses"], manifest)
    for row in cases:
        print(
            f"REVIEW_MISSING_POSE {row['file_name']} seat={row['seat']} "
            f"person={row['n_person']} pose={row['n_pose']} missing={row['missing']}"
        )
    print(f"Pose coverage: {len(cases)} image/seat case(s) need human review.")
    print("Review scope on the original image; matching counts do not prove pose quality.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
