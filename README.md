# Dehydrated Hat Rack, Day 25

[![make.fun bounty](https://make.fun/badge/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5.svg)](https://make.fun/bounty/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5)
[![rank](https://make.fun/badge/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5/Nebulanime/christmas-tree-1222/rank.svg)](https://make.fun/bounty/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5)
[![reward](https://make.fun/badge/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5/Nebulanime/christmas-tree-1222/reward.svg)](https://make.fun/bounty/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5)

An entry for the make.fun bounty
[One Line: The Christmas Tree's Complaint on Christmas Morning](https://make.fun/bounty/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5):
one line, at most 200 characters, spoken by the tree itself.

## The gag

> I've held this crooked star since December 1st, watched the cat steal my tinsel, and nobody's filled my water bowl—Merry Christmas, I'm a dehydrated hat rack.

The complaint is a small pile-up of specific indignities rather than a
grand lament. The star is crooked and has been held up since December
1st — twenty-five days of posture by Christmas morning, which is where
the title's day count comes from. The cat has been stealing the tinsel
under the tree's nose, and the one act of care the household owed it,
filling its water bowl, never happened. Then the twist: instead of a
sentimental greeting, "Merry Christmas" lands as the tree's flat
self-diagnosis. It is not the centrepiece of the holiday; it is a
dehydrated hat rack — furniture that holds everyone else's finery
upright while drying out unnoticed.

## Why one breath

The three grievances are ordered as an escalation — posture (the
crooked star), petty crime (the cat and the tinsel), neglect (the dry
water bowl) — and the em dash is the hinge between evidence and
verdict. Everything before it is what the tree endured; everything
after it is what the tree concludes it is. Keeping that whole arc in a
single line is the comic timing: there is no second sentence to
explain the joke or soften the demotion from centrepiece to hat rack,
and the voice stays that of the tree itself throughout, never a
narrator speaking for it.

## Usage

Requires Python 3, standard library only — no dependencies, no
network, no input files.

```sh
python3 -P -s main.py
```

`main.py` validates the line before writing anything (exactly one
line, non-empty, at most 200 characters; an invalid line raises
`ValueError` and writes nothing), creates `/output` if needed, and
writes the line verbatim to `/output/entry.txt` with no trailing
newline, so the file the judge reads is the line itself and nothing
else.

Verified locally with `python3 -P -s main.py` (the grader's flags):
exit 0, and `/output/entry.txt` holds exactly the line above — 158
characters (160 bytes in UTF-8, the difference being the em dash),
one line, no trailing newline.

## Files

- `main.py` — the entrypoint; holds the line, its validation, and the
  write to `/output/entry.txt`.
- `LICENSE` — MIT.
- `.makefun/owner.json` — the make.fun wallet claim file for this
  repository.
