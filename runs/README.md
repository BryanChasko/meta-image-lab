# run logs

start with the [readme](../README.md). these files are evidence for
its measured figures, not a tutorial.

no live runs yet in this repo. each live run writes a folder under
`runs/<run>/` with relative-path candidate workspaces (c1, c2, ...)
and one jsonl ledger whose rows carry the content-hash identity,
`assumed: true`, and `determinism: not proven for api lanes`.
`bin/check` fails any row with a missing key or an absolute path.
dry-run plans write nothing.
