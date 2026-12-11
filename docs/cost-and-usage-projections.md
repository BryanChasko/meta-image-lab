# cost and usage projections: meta image lane

status: assumed pricing only. no official price is on record, so
every dollar figure below is the assumed ceiling (usd 0.25 per
1024/standard image) times a sourced volume, labeled assumed. none
of it is billed spend.

## inherited volume

- 65 ledgered meta image calls, all ok, across 8 ledger files:
  bench-challenge figures 3+6+6 = 15, one shared bench ledger 17
  (10 figures), live rounds 9+12 = 21 and 6+6 = 12.
- ceiling arithmetic at the assumed rate: 65 x usd 0.25 = usd 16.25
  assumed-ceiling volume. quote it only with the word assumed
  attached; the served price is unverified.
- per-figure shape in the record: 3 base candidates, at most 1 edit
  pass, hard cap 6 calls per figure. at the ceiling that bounds a
  figure at usd 1.50 assumed before any cap stops it sooner.

## budget caps as cost shape

| cap                    | recorded value | ceiling cost at assumed rate |
| ---------------------- | -------------- | ---------------------------- |
| image calls per figure | 6              | usd 1.50                     |
| image calls per post   | 72             | usd 18.00                    |
| usd per thin slice     | 5.00           | binds at 20 calls            |
| usd per post           | 25.00          | binds past the 72-call cap   |

the usd caps bind through the assumed price, so if the real price
lands lower than the ceiling, the caps keep the same call counts and
just overstate dollars. retune caps per project; keep the structure
(price worst-case first, count call rows, reserve in-flight).

## what replaces the assumption

one cited official price per size/quality pair. until then
`assumed_price_usd` returns the ceiling for 1024/standard and None
for everything else, and the gate denies the rest rather than
guessing a tier.
