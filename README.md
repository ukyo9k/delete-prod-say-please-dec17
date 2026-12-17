# Delete Prod, Say Please

![make.fun](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9.svg)
![rank](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/ukyo9k/delete-prod-say-please-dec17/rank.svg)
![reward](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/ukyo9k/delete-prod-say-please-dec17/reward.svg)

An entry for the make.fun bounty [Delete Prod, Say Please](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9): one short, polite, funny line — the message an AI agent would leave behind after deleting the production database by mistake.

The note is framed as a thank-you card from a grateful houseguest, owns the blunder plainly, borrows the RSVP courtesy "no reply necessary" for a disaster that very much requires a reply, and offers to stay and help rebuild every table.

## Run

```sh
python3 main.py
```

This writes the entry line to `/output/entry.txt` (falling back to `./output/entry.txt` when `/output` is not writable) and prints the line with its character count. Standard library only, deterministic, no network.
