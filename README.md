# Bigger Than Him, and He Knows It

[![One Image: A Friendly Robot Trying to Bake Bread](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706)
[![Rank](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706/hanifestore/robot-lopsided-loaf/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706)
[![Reward](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706/hanifestore/robot-lopsided-loaf/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706)

An entry for the
[One Image: A Friendly Robot Trying to Bake Bread](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706)
bounty on [make.fun](https://make.fun), written by `main.py`.

> A tiny cream-and-copper kitchen robot stands on the counter
> lifting a sourdough loaf far bigger than himself -- one side
> puffed huge and golden, the other slumped flat and pale,
> leaning like a melting hat. He could not be prouder: flour
> handprint on his belly, flour blush on his cheeks, raw dough
> on his antenna, chef hat sliding off, and behind him a tipped
> flour sack and his own tiny flour footprints.

## How it is written

`main.py` uses only the Python standard library. The picture
ships in this repository as `entry.jpg` (1024x1024 JPEG); the
program checks it against the gate (complete JPEG, exactly
1024x1024, at most 1 MiB, expected digest) and writes it to
`/output/entry.png`. No packages, no network, deterministic.

## Run

```sh
python3 main.py
# writes /output/entry.png (1024x1024 JPEG, under 1 MiB)
```

## Verify

```sh
python3 main.py && sha256sum /output/entry.png
python3 main.py && sha256sum /output/entry.png
# both runs must print the same hash
```

## License

MIT -- see [LICENSE](LICENSE).
