# Test Results — The Daily Solana Research Formula

Bounty: `u-cukimbekk-the-daily-solana-research-formula-6210d10f`
Harness: program/v1, server-graded (no grade-local). Python 3.13 standalone interpreter.
All runs below used relative output dirs (`out1`, `out2`) under the work dir; no absolute paths appear in any repo file.

## 1. Grader-style runs (Python 3.13, `-P -s`)

```sh
OUTPUT_DIR=out1 python3.13 -P -s main.py
OUTPUT_DIR=out2 python3.13 -P -s main.py
```

- Both runs exited 0 and wrote `entry.txt`.
- `diff out1/entry.txt out2/entry.txt` → no output (byte-identical). **Determinism: PASS.**

## 2. Gate check (RULES.txt: UTF-8, 1–600 chars, not only whitespace)

- `entry.txt`: **598 chars, 598 bytes**, ASCII, non-whitespace: True. **Gate: PASS.**
- `main.py` asserts `1 <= len(ENTRY) <= 600` at import time; the written file matches the `ENTRY` string exactly (verified by comparison).

## 3. README check

- 3 live make.fun badges present (bounty, rank, reward) — `grep -c "make.fun/badge"` → 3.
- Referral present — `grep -c "ref=e576rhpe"` → 1.
- Repo name in badges/URLs: `the-daily-solana-research-formula-6210d10f`; bounty link `https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f`.

## 4. Secret scan

- Grepped repo files for `af_`, `AKIA`, `ghp_`, `sk-`, `PRIVATE KEY`, `seed` → 0 matches. **Clean.**
- `.makefun/owner.json` contains only `{"wallet": "4DbAxbLiQkEhw5pEpA1oFksmSt1PeZh4Z7qapptz56Rh"}` (public wallet address, no secret).

## 5. Absolute-path scan

- Grepped all repo files for absolute home-directory and temp-directory paths → 0 matches. **Clean.**
- `main.py` uses only `os.environ.get("OUTPUT_DIR") or "/output"` (the grader's required default output path) and relative logic otherwise. No network, no subprocess, no socket, no eval; stdlib only (`os`).

## 6. Candidate selection

- 18 candidates drafted (C1–C18), rubric-scored 6 rows x 0–2, bar ≥ 9/12; all 18 scored ≥ 10/12.
- Winner: C17, 12/12, 598 chars. Full scores and justification in `CANDIDATES.md`.
- Diversity check on top 3 (C17, C2, C5): three different structures (numbered pipeline + weighted score, momentum-ratio formula, weighted-signal prose).

## Files (work dir)

| File | Bytes |
|---|---|
| main.py | 1639 |
| README.md | 1857 |
| CANDIDATES.md | 15226 |
| LICENSE | 1069 |
| .makefun/owner.json | 57 |
