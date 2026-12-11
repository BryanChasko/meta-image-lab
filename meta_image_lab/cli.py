"""offline cli: ledger check (including the no-absolute-paths rule)
and assumed-price lookup. no live image calls."""

import json
import sys
from pathlib import Path

from meta_image_lab.pricing import ASSUMED_USD_PER_IMAGE

REQUIRED_KEYS = ("ts", "event", "provider", "kind", "model", "cost_usd", "assumed", "determinism")


def check_runs(runs_dir):
    errors = []
    root = Path(runs_dir)
    if not root.exists():
        return [f"runs dir missing: {root}"]
    for path in sorted(root.rglob("*.jsonl")):
        for lineno, line in enumerate(path.read_text().splitlines(), 1):
            if not line.strip():
                continue
            try:
                row = json.loads(line)
            except json.JSONDecodeError as exc:
                errors.append(f"{path}:{lineno}: bad json: {exc}")
                continue
            for key in REQUIRED_KEYS:
                if key not in row:
                    errors.append(f"{path}:{lineno}: missing key {key}")
            for key in ("output_file", "workspace"):
                value = row.get(key)
                if isinstance(value, str) and (value.startswith("/") or value.startswith("~")):
                    errors.append(f"{path}:{lineno}: absolute path in {key}")
    return errors


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if len(argv) == 2 and argv[0] == "check":
        errors = check_runs(argv[1])
        for error in errors:
            print(f"runlog: {error}")
        if errors:
            return 1
        print(f"runlog: ok ({argv[1]})")
        return 0
    if len(argv) == 1 and argv[0] == "assumed-price":
        print(json.dumps({f"{s}/{q}": v for (s, q), v in ASSUMED_USD_PER_IMAGE.items()}))
        return 0
    print("usage: meta-image-lab check <runs-dir> | assumed-price")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
