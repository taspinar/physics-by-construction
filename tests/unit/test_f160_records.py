"""The records of the F160 assessment, docs/reviews/f160/ (Issue #676, D2a).

The records are copied byte for byte from the working directory of the
assessment of 2026-12-09 and are not maintained. scripts/review-feature.sh
leaves every file of the directory but a README out of the reviewer's diff,
and scripts/check-docs.sh does not read them; this test is what keeps them
as they were copied. It compares the exact set of files, of every type and
in every subdirectory, with the SHA-256 recorded below: a changed, added, or
removed file fails here, so that none can pass unseen."""

from support.kept_records import kept_files
from support.paths import REPO_ROOT

RECORDS = REPO_ROOT / "docs" / "reviews" / "f160"

# The SHA-256 of each record as it was copied, by its path in the directory.
FROZEN = {
    "00-overview.md": (
        "87d2b038b68d381e10313c9ed2cd23e19c32b5903461422188ba4f17ac686bfa"
    ),
    "astrophysics.md": (
        "60b08e92cbb262ce484654f32bf34025efe578db914f5ef609d5bb34315def08"
    ),
    "checks/astrophysics-scientific-check.md": (
        "87ca64958848fa4d6c5975317db3e07f329b69348c7a847ae07c6cf39c397a62"
    ),
    "checks/benchmarking-scientific-check.md": (
        "b820e2d52b5a30c97adb58a296aba610f29df4c24919b79bf557a6422bccae0f"
    ),
    "checks/electromagnetism-scientific-check.md": (
        "a28021e9b2cd7405803a1f9b28ce808a0f7cc68bcefc64cecbd857aad7b35c22"
    ),
    "checks/fluids-scientific-check.md": (
        "220cc83fb0159ecef1ffb044628cbe65ac7946cf190edc5defa859acaf88de21"
    ),
    "checks/law-discovery-scientific-check.md": (
        "c5891f3c598ff38b031520a985c07dcc52fac0991e00fe0bd0b6b48c0b776e2a"
    ),
    "checks/lean-scientific-check.md": (
        "4697bf8a3e23f95f4c5d5756f15b787fcc6076121c318f5243638f1891fd4b47"
    ),
    "checks/mechanics-scientific-check.md": (
        "09b76ebc9501ced62e961c7fcb909dcc0325378c2db62611c0bfd505e22ecf90"
    ),
    "checks/paths-reasoning-research-check.md": (
        "224d38d71a8c327475cd27e84f3c81ceeb33ebbc05fe94c5b79bb0813e700e5c"
    ),
    "checks/quantum-scientific-check.md": (
        "49d169fb0ae2015ee89739cf31ddfb7a6667f50ecb205f466cd1004d6e044923"
    ),
    "checks/thermodynamics-scientific-check.md": (
        "9bc778c663f6f91ff9290d9e5980da6de40eb958aca9e67e8a00a9f218afd48d"
    ),
    "checks/three-late-checks.md": (
        "646925937c1de32a0f8f391d8e35e3ee5f841b50d427fe653f020153f3124954"
    ),
    "checks/waves-scientific-check.md": (
        "2fd5d9949ed45f870dc8baf05c1ec407e29746b3f1c65f52c473fc108d897242"
    ),
    "decision-list-2026-12-09.md": (
        "d704320aafe6439fc5f14749be65ef844d256337ee2f2cac4f862ec3ad5c14ea"
    ),
    "electromagnetism.md": (
        "c6aa3a4927b3d11bc256b87f94afc1fe8eb18c347dfeef8853baa1857fca9889"
    ),
    "fluids.md": ("6cfdda6dc86b45d4f8704fd92bd538840e40fca5ecd8ee290e2bfb884128e956"),
    "integrated-plan-2026-12-09.md": (
        "57db22f633c0c89a69d31c9ceaa38ee45ef314a3589b7192c84ae876a506cc0e"
    ),
    "lean.md": ("f374a4a91a318cbf2027c313955465047565518f2ca4e5fda794edde4ef201c4"),
    "materials.md": (
        "739e03d4f86304cdb3aa14f1f67dbf561c930d30362c31813b2ff36bea48988e"
    ),
    "mechanics.md": (
        "897bc4ba84e0189c5ea860f66025e3c3971c17458fd9bcff1adc19d28409704b"
    ),
    "optimised-pr-plan-2026-12-09.md": (
        "610778f2904f64015b61d6857342ed7d961b4b79828965d75c47be75121ce061"
    ),
    "path-benchmarking.md": (
        "8edaebd66ec38e0864863d325745c58b3f04bb9ca8f1dc5f387c08a60f7d5495"
    ),
    "path-law-discovery.md": (
        "4105a0c7be993edf32716bc0111b31b25836ee16163d0d3897a5c24614e2e9f6"
    ),
    "paths-reasoning-and-autonomous-research.md": (
        "1ac7beb88af9d3c27792f741db78e0c3467f1308dccaec21b20bb22ccccc738a"
    ),
    "pbc-1.0-remaining-scope-2026-12-09.md": (
        "9256c196d3efb09eb4b83121706e6e6a404c6ab9554939cb6537223830531d74"
    ),
    "quantum.md": ("354a793ee8b6a373b863f9dfd8d2a640748aec007137cc17709866e4370f0d3c"),
    "reader-brief.md": (
        "3cd40756044fcd110e9b1fcc090b7e560236e4aa8b952127b2483e1694908193"
    ),
    "register/register-all.csv": (
        "9ec00c76404d8a919b0e989403ba7eae01fa33d379078a208d10e76e308d11c7"
    ),
    "rubric.md": ("4a33619d9e5d7b01b3c5635dba4cc40f62ee2b4913938621e021680e38b8e0a0"),
    "site/site-findings.md": (
        "8c8d047d3c0cb5f9a15b8d9eecd52d8c4931152bf00c6c7db9312548f586b890"
    ),
    "thermodynamics.md": (
        "a35f1bd48bbef4c2c93fa1e1499ea61f920e40895cc5265c929b77c9463968b8"
    ),
    "waves.md": ("5afbe684ddc9370fd9794acefc484530c73d4f190e502d52c50d6eb36e7a9178"),
}


def test_no_record_changed_and_none_is_added_or_removed():
    assert kept_files(RECORDS) == FROZEN
