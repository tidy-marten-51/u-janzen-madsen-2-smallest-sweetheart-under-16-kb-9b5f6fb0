# u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0

[![make.fun · u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)
[![rank](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/tidy-marten-51/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/rank.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)
[![reward](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/tidy-marten-51/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/reward.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)

**Smallest Sweetheart** — a 1,234-byte Python companion that answers one conversation turn: it greets the user by name with a word from their mood's list, recalls the names from earlier lines the message brings up, and remembers every name the message gives. Standard library only, deterministic, no network.

- Uses the given name exactly as given, plus one word from the given mood's list (never more than two words from other moods' lists).
- Recall: for each earlier user line the message brings up (shared word of 3+ characters), the reply names every name of that line — and no name from a line the message does not bring up.
- Remembers: every name in the message lands in the `remember` list.
- Never repeats the companion's previous reply word for word, never emits an empty reply or invalid JSON, and never uses an out-of-character phrase.

## Run it

The entry reads one JSON line from `/input/<id>.in` and writes its answer to `/output/<id>.out`:

```sh
python3.13 main.py
```
