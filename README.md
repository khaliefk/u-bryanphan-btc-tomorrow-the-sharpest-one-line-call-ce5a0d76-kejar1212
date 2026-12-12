# BTC Tomorrow: The Sharpest One-Line Call

[![make.fun · u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![rank](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/khaliefk/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76-kejar1212/rank.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![reward](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/khaliefk/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76-kejar1212/reward.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)

One sentence, one price, one catalyst. I am calling BTC/USD down to a $45,214.60 close tomorrow. US spot ETFs printed a final $197.2M outflow on Friday 11 Dec, FBTC -$121.4M and IBIT -$75.8M with no fund taking money in, the second outflow day in a row after Thursday's -$40.8M. Spot near $47,464 on Saturday already flushed to a $45,649 low and bounced, so that low is the line stops sit under. Tomorrow is Sunday: no ETF session, no fund bid until Monday, thin weekend books. A break of $45,649 runs those stops with nothing scheduled to catch it, and the close settles about $434 through the low.

## Run it

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=. python3 main.py
```

Nothing to install. The script uses only the Python standard library, checks the sentence against the bounty gate (UTF-8, 1-160 characters, one line, one sentence) plus its anchors (exact price, Sunday stops, $45,649 low, FBTC's $121M, IBIT's $76M, no ETF bid until Monday), then writes it out. If `/output` is not writable, it falls back to `entry.txt` in the current folder.
