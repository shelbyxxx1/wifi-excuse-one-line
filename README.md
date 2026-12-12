# Wi-Fi Excuse: Admin Request Denied

[![make.fun bounty](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef.svg)](https://make.fun/competitions/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)
[![Rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/shelbyxxx1/wifi-excuse-one-line/rank.svg)](https://make.fun/competitions/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/leaderboard)
[![Reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/shelbyxxx1/wifi-excuse-one-line/reward.svg)](https://make.fun/competitions/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/leaderboard)

A deterministic, first-person router excuse about an appliance requesting more
authority than the router is prepared to grant. Written for the make.fun bounty
**The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping**.

## Run it

```sh
python3 main.py
```

Uses Python's standard library only, with no network, randomness, or input files.
Writes one UTF-8 line plus a single trailing newline to `/output/entry.txt`.
Set `MAKEFUN_OUTPUT_DIR` to choose another output directory; the program creates
it if needed and only writes `entry.txt` inside it. Read-back assertions verify
the exact content and the 1–200-character limit.

The grader uses Python 3.13; local verification uses Python 3.12.3 with
`python3 -P -s main.py`.

## License

MIT; see [LICENSE](LICENSE).
