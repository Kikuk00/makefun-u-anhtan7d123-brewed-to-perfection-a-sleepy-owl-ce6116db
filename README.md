[![make.fun · u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db](https://make.fun/badge/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db.svg)](https://make.fun/bounty/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db)
[![rank](https://make.fun/badge/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db/Kikuk00/makefun-u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db/rank.svg)](https://make.fun/bounty/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db)
[![reward](https://make.fun/badge/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db/Kikuk00/makefun-u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db/reward.svg)](https://make.fun/bounty/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db)

# Before Its Own Coffee: 1 Sleepy Owl, 2 Half-Shut Eyes, 1 Heart in 2 Pieces

The first latte of the morning, made by someone who has not had one
yet. A tiny owl barista in a cream cafe apron stands behind the
counter with both eyelids at half-mast, head feathers sticking up in
every direction, loose feathers drifting away on both sides, beak
caught mid-yawn and 1 tear of pure exhaustion sliding down its cheek.
It is, by every visible measure, 0% awake.

And yet the pour is perfect technique: 1 wing holds the steel pitcher
with great professional care, sending a thin, steady stream of steamed
milk into an oversized ceramic mug that fills the entire foreground.
That contrast — expert hands, unconscious face — is the comedic timing.
The payoff lands in the foam: the heart has come out in 2 pieces, 1
lobe swollen and billowing, the other shrivelled into a small separate
blob off to the right, steam curling up in spirals on both sides. A
perfect heart would be a poster; this one is a first attempt, and it is
hilariously crooked exactly as briefed.

Behind the owl the cafe stays warm and soft — hanging plants, string
lights, stacked cups, morning window light — so the subject and the
mug own the frame and the joke reads at thumbnail size: character charm
first, crooked-heart payoff second, visual clarity throughout, 0 words
of text anywhere in the picture.

## How it works

The picture is a 1024x1024 JPEG of 196,632 bytes — 18.8% of the
1 MiB (1,048,576-byte) gate — embedded as base64 inside `main.py`, so
the program is completely self-contained: Python 3 standard library
only, 0 dependencies, 0 network calls, 0 sibling files needed at run
time. The same artwork sits beside it as `entry.png` for easy viewing.

Before writing a single byte, `main.py` runs 4 self-checks on its own
payload — exact byte count, a pinned SHA-256 digest, JPEG start/end
markers, and the 1024x1024 dimensions parsed from the JPEG frame
header — then writes atomically (temp file, flush, fsync, rename) and
re-reads the result to prove the exact validated bytes landed on disk.

## How to run

```bash
OUTPUT_DIR=./out python3 main.py
# writes ./out/entry.png (1024x1024 JPEG, 196,632 bytes)
```

An explicit output directory may also be passed as the first argument.
If neither `MAKEFUN_OUTPUT_DIR` nor `OUTPUT_DIR` is set and no argument
is given, it writes to `/output/entry.png`, exactly as the gate expects.

## License

MIT — see `LICENSE`.
