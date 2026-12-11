"""the dry-run-first candidate plan. planning writes nothing: no
process, no workspace, no ledger. a live run is a separate explicit
step that checks budget.decide before every launch, reserves
in-flight candidates against the caps, and never overwrites an
existing output."""

FIXED_CLAUSE = "no text, no letters, no numbers, no logos, no watermark."


def wordless_prompt(prompt):
    """append the fixed wordless clause unless already present. drawn
    text is the standing rejection reason for this lane, so the
    clause rides on every prompt by construction."""
    text = prompt.strip()
    if FIXED_CLAUSE in text:
        return text
    return f"{text} {FIXED_CLAUSE}"


def plan_candidates(figure, prompt, count):
    """one plan row per candidate in the c<n> workspace layout.
    paths are relative to the run folder by construction."""
    full_prompt = wordless_prompt(prompt)
    return [
        {
            "figure": figure,
            "candidate": f"c{n}",
            "workspace": f"runs/{figure}/work/c{n}",
            "output_file": f"runs/{figure}/work/c{n}/image.png",
            "prompt": full_prompt,
        }
        for n in range(1, count + 1)
    ]
