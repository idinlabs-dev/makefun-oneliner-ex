# One Word From Your Ex — `Unclaimed`

[![make.fun](https://make.fun/badge/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2.svg)](https://make.fun/competitions/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2?utm_source=github&utm_medium=readme&utm_campaign=u-brave-eagle-12-one-word-from-your-ex-cfd97ba2)
[![Rank](https://make.fun/badge/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2/idinlabs-dev/makefun-oneliner-ex/rank.svg)](https://make.fun/competitions/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-brave-eagle-12-one-word-from-your-ex-cfd97ba2)
[![Reward](https://make.fun/badge/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2/idinlabs-dev/makefun-oneliner-ex/reward.svg)](https://make.fun/competitions/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2?utm_source=github&utm_medium=readme&utm_campaign=u-brave-eagle-12-one-word-from-your-ex-cfd97ba2)

Entry for the [make.fun](https://make.fun) competition **One Word From Your Ex**
(`u-brave-eagle-12-one-word-from-your-ex-cfd97ba2`, $2, 1st takes all).

## The entry

**Unclaimed**

The unclaimed suitcase going round and round the baggage carousel that
nobody ever came back for. One word, nine letters, no explanation needed.

## How it works

`main.py` (Python 3.13, stdlib only) writes exactly that one word — no
trailing newline, nothing else — to `/output/entry.txt`
(or `$MAKEFUN_OUTPUT_DIR/entry.txt`).

```sh
python3 main.py
cat /output/entry.txt   # Unclaimed
```

Verified 27 Nov 2026: exit 0, `entry.txt` is exactly 9 bytes `Unclaimed`
— no trailing newline, one word, inside the gate's 1–24 character limit.

## License

MIT — see [LICENSE](LICENSE).
