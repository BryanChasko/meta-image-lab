"""pre-call budget gate. every image call is priced worst-case and
checked before any process starts; a deny means no call happens.

caps mirror the recorded autonomy structure (retune values per
project; the structure is the reusable part):
- paid image calls run at most parallel_paid_workers at once, and
  in-flight candidates count as reserved against the per-figure cap
- per-figure and per-post call counts count call rows only
- per-post and per-slice usd caps price at the assumed ceiling
- unknown or excluded models deny outright"""

from dataclasses import dataclass

from meta_image_lab.pricing import PRICE_MODEL, assumed_price_usd


@dataclass(frozen=True)
class Caps:
    parallel_paid_workers: int = 3
    base_image_candidates_per_figure: int = 3
    edit_passes_per_figure: int = 1
    image_calls_per_figure: int = 6
    image_calls_per_post: int = 72
    muse_critic_calls_per_post: int = 0
    max_usd_per_thin_slice: float = 5.0
    max_usd_per_post: float = 25.0


@dataclass
class BudgetState:
    image_calls_per_figure: int = 0
    image_calls_per_post: int = 0
    post_usd: float = 0.0
    slice_usd: float = 0.0
    in_flight: int = 0


def decide(caps, state, *, price_model, size="1024", quality="standard"):
    """(allowed, reasons). reasons is empty when allowed."""
    reasons = []
    if price_model != PRICE_MODEL:
        reasons.append(f"model {price_model} is not the priced image model")
        return False, reasons
    unit = assumed_price_usd(size, quality)
    if unit is None:
        reasons.append(f"no assumed price for size={size} quality={quality}")
        return False, reasons
    if state.in_flight >= caps.parallel_paid_workers:
        reasons.append("parallel paid workers exhausted (in-flight reserved)")
    if state.image_calls_per_figure + state.in_flight >= caps.image_calls_per_figure:
        reasons.append("per-figure image call cap reached")
    if state.image_calls_per_post + state.in_flight >= caps.image_calls_per_post:
        reasons.append("per-post image call cap reached")
    if state.post_usd + unit > caps.max_usd_per_post:
        reasons.append("per-post usd cap would be exceeded")
    if state.slice_usd + unit > caps.max_usd_per_thin_slice:
        reasons.append("per-slice usd cap would be exceeded")
    return (not reasons), reasons
