# Tracker I/O

Two lists, and the rule that separates them.

| List | Who writes it | What it holds |
| --- | --- | --- |
| **Idea tracker** | this skill | Scored suggestions waiting for a human to choose |
| **Production queue** | humans, and later skills | Topics actually being made |

**This skill writes only to the idea tracker.** It reads the production queue for the
duplicate check and never modifies it. A human promoting an idea from tracker to queue is
the gate that keeps unverified topics out of production.

Any tool works — a database in your notes app, a spreadsheet, a markdown table in the repo.
What matters is that both lists exist separately and that you can pull every row name.

## Idea tracker fields

| Field | Type | Notes |
| --- | --- | --- |
| `name` | text | The topic, as you would say it out loud. Keep it stable — dedup matches on it |
| `beat` | select | Must be one of the beats in `beats.md` |
| `score` | number | 0-100, from `scoring.md` |
| `source` | url | **The primary-source URL for this specific item.** Not a list page |
| `deadline` | date or text | The real deadline, or `ongoing`. Where urgency lives |
| `summary` | text | One line. Who does what and gets what. Scouting stops here |
| `dedup` | text | `new`, or `similar to <existing row>` with what differs |
| `found` | date | Run date |
| `status` | select | `suggested` then, by a human, `promoted` or `dropped` |

## Writing a row

- **One row per item.** If the same program has two rounds with different terms, that is
  two rows, and the round has to be visible in the name.
- `name` is what the duplicate check compares. Write it the way you would naturally refer
  to it — do not stuff it with qualifiers you would never say.
- Never write a row without `source`. That is filter F1 and it has no exceptions.
- `summary` is one line. The moment you want a second line, you want `topic-brief`.
- Anything you could not confirm goes in as `[unconfirmed]`, literally. An empty cell reads
  as "nothing to say"; `[unconfirmed]` reads as "go check this", which is the truth.

## Pulling existing names for the duplicate check

`dedup.py` takes a JSON array — plain strings, or objects with a `name`, `title`, or `Name`
key. Export both lists, concatenate, and pass the file:

```bash
python scripts/dedup.py --existing existing.json "candidate one" "candidate two"
python scripts/dedup.py --existing existing.json --candidates candidates.json
cat candidates.json | python scripts/dedup.py --existing existing.json --candidates -
```

Pull **every row regardless of status**. A dropped idea from three weeks ago is still one
you already considered, and re-suggesting it wastes the run.

## Reading the verdicts

| Verdict | What to do |
| --- | --- |
| `duplicate` | Drop it. Do not record |
| `similar` | Keep it, and write what it is similar to and what differs in the `dedup` field |
| `new` | Record normally |

`similar` is deliberately noisy. The script raises a candidate to `similar` when it shares a
rare anchor token with an existing row even if the names barely overlap, because that is how
the same program shows up under two different names. False positives cost you one extra
line of writing; a miss costs you a duplicate post.
