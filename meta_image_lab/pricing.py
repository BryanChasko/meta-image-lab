"""pricing for the meta image lane. the only figure on record is an
assumed ceiling for budget enforcement, never a served price:

- price key: meta-muse-ember-image (what the ledger prices as)
- caller-asserted served model: muse-ember-1.0 (the api logs expose
  no model id or seed, so served identity stays asserted, not proven)
- assumed usd per image at 1024/standard: 0.25, assumed=True

no official price page was read in the source records. replace the
assumed ceiling only when an official price is cited in
docs/references/official.md."""

PRICE_MODEL = "meta-muse-ember-image"
MODEL_ASSERTED = "muse-ember-1.0"
PROVIDER = "meta"
DETERMINISM = "not proven for api lanes"

ASSUMED_USD_PER_IMAGE = {("1024", "standard"): 0.25}


def assumed_price_usd(size, quality):
    """worst-case assumed price for a size/quality, or None when the
    size/quality pair is not in the assumed table. callers deny on
    None instead of guessing a tier."""
    return ASSUMED_USD_PER_IMAGE.get((str(size), quality))
