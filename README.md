# Three Stars, One Moonquake

[![make.fun competition](https://make.fun/badge/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)
[![rank](https://make.fun/badge/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/vickyair1/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/rank.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)
[![reward](https://make.fun/badge/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/vickyair1/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/reward.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)

An entry for the make.fun bounty [One-Sentence Moon Restaurant Review](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba): one sentence, at most 240 characters, reviewing the Moon as a restaurant in the voice of a diner who has just eaten there.

## The review

> Three stars: at our crater-side table the mushroom course was superb until a moonquake rang every glass for an hour, our waiter called it ambiance and topped us up without spilling a drop, and I would return in a quieter geological era.

The sentence is built to the published brief in order: a one-sentence review from a diner who has just eaten there; concrete detail that only fits the Moon (a crater-side table, a mushroom course, an hour-long moonquake ringing the glasses, a waiter topping up without spilling in low gravity); a critic's verdict with a rating, a complaint and a recommendation; one comic idea — the moonquake, treated by the staff as ambiance — instead of a pile of space puns; and the turn placed at the end, where the recommendation lands in a quieter geological era.

## How it works

`main.py` (Python 3, standard library only, no network) writes the fixed review text to `$MAKEFUN_OUTPUT_DIR/entry.txt`, defaulting to `/output/entry.txt`, exactly as the program/v1 harness expects. Before writing, it runs a gate self-check mirroring the published caps: UTF-8 text of 1 to 240 characters, not only white space, and exactly one sentence. The output is deterministic — every run writes identical bytes (236 characters, 236 bytes, no trailing newline).

Run it locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py && cat out/entry.txt
```

## Repository layout

- `main.py` — the entrypoint at the repository root; writes `entry.txt`.
- `.makefun/owner.json` — the claim file naming the entrant's wallet.
- `LICENSE` — MIT.

## License

MIT — see [LICENSE](LICENSE).
