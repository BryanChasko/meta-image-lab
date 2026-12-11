# official sources: meta image lane records

one section per source. private working records are paraphrased;
prompt bodies, article copy, brand tokens, absolute paths, and any
account-shaped numbers from those records are not reproduced here.

## the recorded lane (65 calls)

- model asserted: muse-ember-1.0 via the authorized muse api, image
  generation only. the ledger prices under the key
  meta-muse-ember-image and records the asserted model separately,
  because api logs expose no model id. served identity is therefore
  caller-asserted, never proven.
- count method: every runs ledger parsed; rows with event=call,
  provider=meta, kind=image total 65, all status ok, all
  assumed=true, all determinism not proven for api lanes. by
  ledger: bench-challenge figures 15, one shared bench ledger 17
  across 10 figures, two live rounds 21 and 12 in their third and
  fourth rounds (meta calls appear only from round three on).
- disk disagrees slightly: 66 workspace images against 65 ledger
  rows, plus 14 unledgered root images of unknown provenance. the
  ledger count is authoritative; the disk deltas stay unresolved.
- conflicts: an older bench record (80 authorized, 42 spent, 38
  held) predates the current caps and authorizes nothing now. it
  is history, not a budget.

## budget structure (recorded caps)

- parallel paid workers 3; candidates per figure 3; edit passes per
  figure 1; image calls per figure 6; image calls per post 72;
  critic calls per post 0 (image lane only); usd caps 5.0 per thin
  slice and 25.0 per post at the assumed ceiling.
- enforcement shape: price worst-case before any launch, count call
  rows only, reserve in-flight candidates against the caps, deny
  excluded or unknown models outright, dry-run default with live
  purely opt-in, outputs never overwritten.

## price basis (assumed, unverified)

- usd 0.25 per image at 1024/standard is an assumed ceiling for
  budget enforcement only, explicitly not a price. no official meta
  price page was read in the source records; a bedrock price list
  carries no muse or ember image row.
- conflicts: none with a measured figure, because no measured
  figure exists. every cost number in this repo carries assumed
  true until an official price is cited here.

## determinism record

- no seed is exposed by the lane. identity is the content-hash
  tuple (asserted model, date, prompt hash, output hash, output
  bytes sha). non-determinism is on record: one ledger pair shares
  a prompt hash and differs in output hash.
- rejection rule: any candidate with drawn text is rejected
  unscored; calm zones stay blank and type is set afterwards as
  editable layers. the wordless clause rides every prompt.
