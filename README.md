# Your Dog's One-Line Yelp Review of Living With You

![make.fun competition](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde.svg)
![rank](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/rsronihasan5/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde-entry/rank.svg)
![reward](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/rsronihasan5/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde-entry/reward.svg)

Entry for the make.fun bounty
[Your Dog's One-Line Yelp Review of Living With You](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde):
a program that writes one line (1–199 characters) to `/output/entry.txt` —
a Yelp-style review of living with its owner, from the dog's point of view.

## The line

> ★★★★☆ He sings off-key, burns the rice, blames the pot out loud, then sits on the kitchen floor to share the unburnt top layer with me — terrible restaurant, perfect table companion, would return.

196 characters. The rating opens it, the complaint is one exact household
scene (burnt rice, a pot blamed out loud), and the thing the dog keeps
coming back for is the owner sitting on the kitchen floor to share the
unburnt top layer — a terrible restaurant, but a perfect table companion.

## How it works

`main.py` (Python standard library only, no network) validates the line
(single line, non-blank, 1–199 characters), clears only the contents of
`/output` (never the directory itself), writes the exact line to
`/output/entry.txt` with no trailing newline, then reads it back and
re-validates before exiting 0.

```bash
python3 main.py
cat /output/entry.txt
```

See [CANDIDATES.md](CANDIDATES.md) for the ten candidates considered and
why this one won. Licensed under the [MIT License](LICENSE).
