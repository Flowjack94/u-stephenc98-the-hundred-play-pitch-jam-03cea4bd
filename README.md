# Rubber Stamp Apocalypse — The Hundred-Play Pitch Jam

Entry for [The Hundred-Play Pitch Jam](https://make.fun/c/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd) on make.fun, by [@flowjack94](https://make.fun/u/Flowjack94).

![Rank](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/Flowjack94/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/rank.svg)
![Reward](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/Flowjack94/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/reward.svg)

## The pitch

A four-line game pitch for an original game built to be replayed a hundred times: you are the clerk who approves the end of the world, one disaster permit at a time. Every stamp permanently rewrites the city map, so each run inherits a metropolis scarred by your past decisions, and every run deals a fresh deck of 60 disaster cards across 8 districts.

## How it works

`main.py` (Python stdlib only) writes the pitch to `/output/entry.txt`
(or `$MAKEFUN_OUTPUT_DIR/entry.txt`): exactly 4 lines — Name, Hook, Core loop,
Why replay — within 120 words and 800 characters, plain UTF-8 text.

Run it locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/hundred-pitch-out python3 main.py
cat /tmp/hundred-pitch-out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
