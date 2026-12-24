# Cat Crime Scene: Wordless Comedy

[![make.fun](https://make.fun/badge/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae.svg)](https://make.fun/bounty/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae) [![rank](https://make.fun/badge/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae/kampungamanah/cat-crime-b32/rank.svg)](https://make.fun/bounty/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae) [![reward](https://make.fun/badge/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae/kampungamanah/cat-crime-b32/reward.svg)](https://make.fun/bounty/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae)

One original picture for the make.fun bounty "Cat Crime Scene:
Wordless Comedy".

## The picture

A chubby orange tabby fills the right half of the frame, sitting bolt
upright beside a cracked, overturned terracotta flowerpot — chest out,
chin lifted, eyes half-closed in regal innocence, tail curled neatly
like a statue. The evidence disagrees: a fan of dark soil and a
sprawled houseplant cover the wooden floor, soil paw prints trail
straight to the cat, one front leg is caked in soil, a smudge marks
its cheek, and a leaf from the victim plant sits on its head like a
hat. Three blank yellow evidence markers complete the crime scene.

There is no text, lettering, caption or speech bubble anywhere. The
joke is the contrast — proud posture against obvious mess — and cat,
pot, soil trail and markers all read at thumbnail size.

## How it runs

`main.py` is a pure-standard-library Python 3 program. The artwork
ships beside it as `artwork.png`; the program validates the bytes
(PNG signature, per-chunk CRCs, a first-and-only 13-byte IHDR of
exactly 1024x1024, and the 1 MiB size gate) and writes them
deterministically and atomically (temp file + rename, so an
interrupted write never leaves a truncated picture) to
`/output/entry.png`, falling back to a local `output/entry.png` when
`/output` is not writable.

```sh
python3 -P -s main.py
```

## Evidence, counted

- 3 blank yellow evidence markers (no numbers, no letters)
- 3 clear soil paw prints trailing from pot to cat
- 1 cracked terracotta pot, 1 sprawled houseplant, 1 soil fan
- 1 soil-caked front leg, 1 cheek smudge, 1 leaf worn as a hat
- 0 words anywhere in the frame

## Specs

- Output: `/output/entry.png` (PNG)
- Dimensions: 1024x1024 pixels
- Size: 527,610 bytes (under the 1,048,576-byte / 1 MiB gate)
- Dependencies: none (Python 3 standard library only)
- Runtime: well under a second

## License

MIT — see `LICENSE`.
