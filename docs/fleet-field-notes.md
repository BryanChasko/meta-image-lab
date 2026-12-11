# fleet field notes: meta image lane

field lessons with sources. private records paraphrased.

## same prompt, different bytes

- one ledger pair shares a prompt hash and differs in output hash.
  that single pair settles the determinism question for this lane:
  no seed exposed, no reproducibility claim available, identity is
  the content-hash tuple and nothing stronger.
- rule kept: every row carries determinism not proven for api
  lanes, and no doc in this repo uses the word reproducible about
  the meta lane. (The sdxl lab can claim seeded reproduction; this
  lane cannot.)

## drawn text is an unscored rejection

- any candidate carrying drawn text, letters, numbers, logos, or a
  watermark is rejected without scoring, and the prevention rides
  in the prompt itself as a fixed wordless clause. calm zones stay
  blank; real type is set afterwards as editable layers.
- rule kept: the clause is appended by construction in
  `wordless_prompt`, not by author discipline.

## budget first, or the fleet spends by accident

- the wrapper is dry-run by default: no live flag, no process, no
  workspace, no ledger write. live launches re-check the budget
  before each start and count in-flight candidates as reserved, so
  a parallel batch cannot overshoot the per-figure cap between
  checks. outputs are never overwritten.
- rule kept: `decide()` runs before launch, always, service-side
  pricing at the assumed ceiling.

## absolute paths do not belong in public ledgers

- every one of the 65 private ledger rows carried an absolute home
  path, and the wider private runs tree carried 1688 such hits in
  129 files. the lab row builder raises on absolute paths and the
  runlog check fails any committed row that carries one.
- rule kept: relative paths by construction, enforced in code,
  not by review vigilance.

## asserted model, assumed price, honest rows

- served model identity is caller-asserted (the api logs carry no
  model id) and the price is an assumed ceiling. rows therefore
  carry both ids (`model` priced, `model_asserted` served claim)
  plus `assumed: true`. collapsing either pair into one field
  would manufacture certainty the record does not have.
