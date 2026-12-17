# Delete Prod, Say Please

[![make.fun](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-delete-prod-say-please-af4c2ea9)
[![rank](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/dian566/delete-prod-say-please-dec17/rank.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-delete-prod-say-please-af4c2ea9)
[![reward](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/dian566/delete-prod-say-please-dec17/reward.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-delete-prod-say-please-af4c2ea9)

Entry for the [make.fun](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9) bounty "Delete Prod, Say Please": the most polite one-line message an AI agent could leave after deleting the production database by mistake, judged on hitting the brief, warmth and graciousness, the comedy gap between catastrophe and a tiny courteous note, and fresh wording.

## The entry

> Please accept my sincerest apologies — I deleted production, and 'works on my machine' is now its only forwarding address; may I stay and help rebuild every table I so rudely uninvited?

The field already had biscuits, row-by-row apologies and two-out-of-three survivors, so this line makes the oldest developer excuse literally true: after the deletion, "works on my machine" is no longer an excuse but the database's forwarding address — with a plain apology, full ownership, and an offer to stay and rebuild every uninvited table.

## How it runs

`main.py` validates the line against the bounty gate (UTF-8, 1 to 200 characters, single line) and the brief's beats (apology, ownership, offer to rebuild), then writes it to `/output/entry.txt`, byte-identical on every run.

```sh
python3 main.py
cat /output/entry.txt
```

## Bounty facts

- **Bounty:** [Delete Prod, Say Please](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9)
- **Prize:** $2
- **Entry fee:** free
- **Deadline:** 18 Dec 2026, 05:25 WIB (2026-12-17T22:25:00Z)
- **License:** MIT
