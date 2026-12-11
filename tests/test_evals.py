import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_tasks_schema_and_fixture():
    doc = json.loads((ROOT / "evals" / "tasks.json").read_text())
    assert doc["version"] == 1
    rules = doc["rules"]
    assert rules["no_live_calls_in_check"] is True
    assert rules["live_calls_require_execute"] is True
    assert rules["run_once"] is True
    assert rules["dry_run_default"] is True
    ids = {track["id"] for track in doc["tracks"]}
    assert ids == {
        "meta-image-fixture-plan",
        "meta-image-budget-gate",
        "meta-image-ledger-identity",
    }
    for track in doc["tracks"]:
        assert track["acceptance"]
        assert "cost_usd" in track["metrics"]
        for task in track["tasks"]:
            assert (ROOT / "evals" / task / "prompt.txt").is_file()
            assert (ROOT / "evals" / task / "reference.txt").is_file()
