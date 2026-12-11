import pytest

from meta_image_lab.budget import BudgetState, Caps, decide
from meta_image_lab.ledger import assumed_row
from meta_image_lab.wrapper import FIXED_CLAUSE, plan_candidates, wordless_prompt


def test_decide_allows_under_caps():
    ok, reasons = decide(Caps(), BudgetState(), price_model="meta-muse-ember-image")
    assert ok and reasons == []


def test_decide_denies_unknown_model_outright():
    ok, reasons = decide(Caps(), BudgetState(), price_model="someone-elses-image-model")
    assert not ok
    assert "not the priced image model" in reasons[0]


def test_decide_denies_unpriced_size_quality():
    ok, reasons = decide(
        Caps(), BudgetState(), price_model="meta-muse-ember-image", size="4096", quality="standard"
    )
    assert not ok
    assert "no assumed price" in reasons[0]


def test_in_flight_candidates_reserve_against_figure_cap():
    state = BudgetState(image_calls_per_figure=5, in_flight=1)
    ok, reasons = decide(Caps(), state, price_model="meta-muse-ember-image")
    assert not ok
    assert any("per-figure" in r for r in reasons)


def test_usd_caps_use_the_assumed_ceiling():
    state = BudgetState(post_usd=24.9)
    ok, reasons = decide(Caps(), state, price_model="meta-muse-ember-image")
    assert not ok
    assert any("per-post usd" in r for r in reasons)


def test_assumed_row_flags_and_hashes():
    row = assumed_row(
        "2026-12-13T00:00:00Z",
        "fig-1",
        "c1",
        "a plain cube",
        "runs/fig-1/work/c1/image.png",
        "cd" * 32,
    )
    assert row["model"] == "meta-muse-ember-image"
    assert row["model_asserted"] == "muse-ember-1.0"
    assert row["assumed"] is True
    assert row["cost_usd"] == 0.25
    assert row["determinism"] == "not proven for api lanes"
    assert len(row["prompt_sha256"]) == 64


def test_assumed_row_rejects_absolute_paths():
    with pytest.raises(ValueError):
        assumed_row("2026-12-13T00:00:00Z", "fig-1", "c1", "x", "/tmp/out.png", "ab" * 32)


def test_wordless_prompt_adds_clause_once():
    once = wordless_prompt("a plain cube")
    assert once.endswith(FIXED_CLAUSE)
    assert wordless_prompt(once) == once


def test_plan_candidates_relative_c_workspaces():
    plan = plan_candidates("fig-1", "a plain cube", 3)
    assert [p["candidate"] for p in plan] == ["c1", "c2", "c3"]
    assert all(p["output_file"].startswith("runs/fig-1/work/") for p in plan)
    assert all(FIXED_CLAUSE in p["prompt"] for p in plan)
