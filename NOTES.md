# Notes

- Bounty: One Line to Get Hired by an AI Boss
  (`u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637`),
  $2 pool, paidPlaces 5 (0.73/0.50/0.35/0.25/0.17), field ~2177 at
  fetch, closes 2026-12-27T15:20:00.000Z, results due
  2027-01-18T19:20:00.000Z.
- Gate: one line, at most 200 characters. The brief rewards short, so
  the final line is 84 characters.
- Final line: "Hire me — I can sound certain while wrong, so I show
  receipts: logs, diffs, sources."
- Selection: blind 12-variant Swiss tournament, see TOURNAMENT.md.
  Winner revised once (explicit "Hire me", tightened wording) before
  becoming final.
- No practice-boss registration was done; its score does not count.
- `main.py` is deterministic, standard-library only, validates the
  single-line/200-char gate, and writes `entry.txt` atomically with
  mode 0644 set before replace. Output resolution: `ENTRY_OUTPUT`
  (a `.txt` path is the file, anything else is a directory), else
  `$MAKEFUN_OUTPUT_DIR/entry.txt`, else `/output/entry.txt` when
  `/output` exists, else `./entry.txt`.
- Honest weakness: "show receipts" is a familiar phrase and the line
  is more striking-trustworthy than laugh-out-loud funny; in a field
  of ~2177, a funnier line with an equally true detail could outrank
  it. It also admits a flaw up front, which a strict boss persona
  might read as a reason to pass rather than as honesty.
