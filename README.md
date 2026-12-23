# makefun-x-washer-sock-excuse

Entry for the make.fun contest "The Funniest One-Line Excuse Your
Washing Machine Gave for Eating One Sock" ($2, 5 places).

`main.py` writes the final one-line excuse to `/output/entry.txt`
byte-exact (147 characters, no trailing newline), fully offline.

## How the line was chosen

- 8 drafts with different premises (door-seal mold, drain-pump
  filter, 2 a.m. Heavy cycle, red-sock hostage, wet-towel perfume,
  detergent-drawer crust, baby sock, overloaded drum).
- 3 decoys, including a strong benchmark line, mixed into an
  anonymized pool judged pairwise by a blind judge subagent on
  concrete detail, machine voice, and back-half punchline.
- A unanimous first round triggered a reweighted calibration
  re-judge; two mutation rounds (5 variants each) followed, each
  blind-judged against the originals and the strong benchmark.
- The winning variant adds the owner's whispered apology to the
  neighbors, keeping the sock's concrete purpose — muffling the
  boot dent — as the closing image.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

## Notes

The excuse is written in the machine's first-person voice, one
line, no title, no surrounding quotation marks, per the brief.
