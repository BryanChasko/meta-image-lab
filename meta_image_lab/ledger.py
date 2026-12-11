"""ledger rows for meta image calls, with publish-safety built in.

identity for an api image is a content-hash tuple (caller-asserted
model, date, prompt hash, output hash, output bytes sha), never a
seed: the lane exposes no seed and same-prompt different-bytes is on
record, so determinism stays 'not proven for api lanes' on every row.

paths in rows are relative. an absolute path raises, because the
private records carried absolute home paths in every row and those
must never reach a public repo."""

import hashlib

from meta_image_lab.pricing import (
    ASSUMED_USD_PER_IMAGE,
    DETERMINISM,
    MODEL_ASSERTED,
    PRICE_MODEL,
    PROVIDER,
)


def _reject_absolute(path):
    if path and (path.startswith("/") or path.startswith("~")):
        raise ValueError(f"absolute paths are not allowed in ledger rows: {path!r}")


def assumed_row(
    ts,
    figure,
    candidate,
    prompt,
    output_file,
    output_sha256,
    size="1024",
    quality="standard",
    status="ok",
):
    """one call row. cost is the assumed ceiling figure, flagged
    assumed=True so no reader mistakes it for a billed price."""
    _reject_absolute(output_file)
    unit = ASSUMED_USD_PER_IMAGE.get((str(size), quality))
    return {
        "ts": ts,
        "event": "call",
        "provider": PROVIDER,
        "kind": "image",
        "model": PRICE_MODEL,
        "model_asserted": MODEL_ASSERTED,
        "figure": figure,
        "candidate": candidate,
        "prompt_sha256": hashlib.sha256(prompt.encode()).hexdigest(),
        "output_file": output_file,
        "output_sha256": output_sha256,
        "size": str(size),
        "quality": quality,
        "cost_usd": unit,
        "assumed": True,
        "determinism": DETERMINISM,
        "status": status,
    }
