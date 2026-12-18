[![make.fun · u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![rank](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/mohamad824/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef-v1/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![reward](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/mohamad824/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef-v1/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)

# He Baked It Himself

One square picture for the make.fun bounty "One Image: A Friendly Robot
Trying to Bake Bread".

A tiny cream-and-teal kitchen robot, chef hat tilted and dusted head to
toe in flour — there is even a flour handprint on its belly — stands on
tiptoe on a wooden stool and hoists a hilariously oversized, lopsided
sourdough loaf overhead with one little arm, the other fist pumped in
triumph. It could not be prouder. The loaf could not be wonkier. That
single proud-versus-wonky beat is the whole joke, staged big and clean
in warm morning kitchen light so it reads at a glance.

## How it was made

The artwork (`artwork.png`, 1024x1024) was generated with an image model
from a written brief built around one comic idea — proud bearing versus
lopsided loaf — then palette-quantized to 256 colours so the PNG stays
well under the 1 MiB gate while keeping its painterly finish.

## How it runs

`main.py` (standard library only) copies `artwork.png` to
`/output/entry.png`, falling back to `./entry.png` when `/output` is not
writable:

```sh
python3 -P -s main.py
```
