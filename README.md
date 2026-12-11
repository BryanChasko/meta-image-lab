# meta image lab

decision: use this repo when you generate images through the meta
muse api lane and need the spend bounded before the first call. the
lane is dry-run by default, priced worst-case at an assumed ceiling
(usd 0.25 per 1024/standard image, assumed, not a served price),
and ledgered by content hash, because the api exposes no seed and
same-prompt different-bytes is on record. served model identity is
caller-asserted (muse-ember-1.0); rows keep the priced key and the
asserted model as separate fields so neither overclaims. do not
quote any dollar figure from here as billed spend.

the lab follows the [ergo](https://github.com/BryanChasko/ergo)
shape: budget gate first, fixture plan before live calls, unknown
as null-not-zero, `bin/check` on every change.

## the recorded lane

65 ledgered calls, all ok, across 8 ledger files in the private
records this lab is built from (bench-challenge 15, one shared
bench ledger 17 over 10 figures, live rounds 21 and 12). at the
assumed ceiling that volume is usd 16.25 of assumed-ceiling
arithmetic, never a billed total. caps that governed it: 3 parallel
workers, 3 base candidates per figure, 1 edit pass, 6 calls per
figure, 72 per post, usd 5.00 per thin slice and usd 25.00 per post.
detail in [docs/references/official.md](docs/references/official.md)
and [docs/cost-and-usage-projections.md](docs/cost-and-usage-projections.md).

## run the offline check

```bash
python3 -m venv .venv && .venv/bin/pip install pytest ruff
bin/check
python3 -m meta_image_lab assumed-price
```

tests never call the api. a live run is a separate explicit step:
budget decides first, in-flight candidates reserve against the
caps, outputs are never overwritten, and every call writes one
ledger row with relative paths only.

## layout

| path                        | what it is                                                     |
| --------------------------- | -------------------------------------------------------------- |
| `meta_image_lab/budget.py`  | caps structure and the `decide()` pre-call gate                |
| `meta_image_lab/pricing.py` | the assumed ceiling, flagged assumed, unknown tiers deny       |
| `meta_image_lab/ledger.py`  | content-hash rows; absolute paths raise                        |
| `meta_image_lab/wrapper.py` | wordless clause and the c1..cn dry-run candidate plan          |
| `evals/tasks.json`          | fixture plan, budget gate, and ledger identity tracks          |
| `docs/fleet-field-notes.md` | same-prompt-different-bytes, drawn-text rejection, path safety |

## housekeeping

prompts, images, article copy, and brand specifics from the private
records behind this lab are not reproduced here. counts, caps, the
assumed rate with its flag, and failure lessons are. generated
images from the private lane stay private until rights are cleared.
