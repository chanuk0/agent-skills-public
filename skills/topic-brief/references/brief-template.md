# Brief Template

One topic, one file, updated in place. Downstream skills read sections by name, so keep the
headings and their order exactly as written.

Filename: `YYYY-MM-DD_<slug>.md`, where the date is when the brief was **first** written and
the slug is lowercase words joined by hyphens. **Do not rename it on later updates** — posts
already reference the path.

---

```markdown
# <Topic name>

Written YYYY-MM-DD / Checked YYYY-MM-DD / Status: confirmed | conditions unverified | no primary source

## Summary

<One sentence: who does what and receives what.>

## Primary sources

- <URL> (checked YYYY-MM-DD / found via: given link | search / read with: fetch | browser / what it confirmed)

## Key terms

| Item | Detail | Source |
| --- | --- | --- |
| Benefit | | |
| Form | cash / credit / points / voucher / access | |
| Who qualifies | | |
| Window | state the closing date | |
| Arrives | | |
| Required steps | | |

> The source column names **which** official document: `official (main page)`,
> `official (FAQ)`, `official (press release)`. Secondary sources never appear in this table.

## Search log

- Anchor: A1 <organization> / A2 <benefit> / A3 <edition> / A4 <expiry>
- Purpose <A|B|C>: `<the actual query>` -> <what it filled, or not found>
- Discarded: <one line each for what was thrown out and why. "none" if nothing was>
- (If no search ran, this section is one line: "no search -- <reason>")

## Risk notes

- If the benefit is in a variable-value asset, the post must say the value moves
- Anything that can lose principal, incur debt, auto-renew, or lock funds
- Figures that read as guaranteed but aren't ("up to X" with no confirmation)
- Anything that changes what a reader should actually do

## Handoff

- Suggested angle: explainer | first-hand test | comparison (+ one line of why)
- Suggested call to action: <short keyword or action>
- Evidence to capture: <if a first-hand test, what has to be screenshotted>
- Timing: <days until the deadline> or ongoing

## Secondary sources (never cited for figures)

- <URL> -- <what it is: forum / likely-sponsored blog / news> / <found via: given link | search>

## Changes

- YYYY-MM-DD first written
```

---

## Filling it in

**Status** is one of three values, chosen mechanically:

| Status | When |
| --- | --- |
| `confirmed` | Every row in Key terms has a primary source and no `[unconfirmed]` remains |
| `conditions unverified` | Primary source exists, but one or more fields are `[unconfirmed]` |
| `no primary source` | Nothing official found. Every figure is unverified — say so at the top |

**`[unconfirmed]` is written literally**, in the cell. An empty cell reads as "nothing to
say here"; `[unconfirmed]` reads as "this was looked for and not found", which is what
downstream skills need to know.

**Key terms is the contract.** `blog-post` and `carousel-post` build their fact maps from
this table and nothing else. A number that isn't here doesn't get published.

**Risk notes are not boilerplate.** Only list things that change what a reader would
actually do. Generic disclaimers ("terms may change", "investing carries risk") add
nothing that the checked-on date and the primary link don't already convey — leave them out.

**Changes is append-only.** Each update adds one line describing what changed. Never
rewrite history: a published post carries the old number, and someone will need to work out
why it no longer matches.

Where the description you were handed disagrees with the primary source, record it
explicitly, since that discrepancy tends to recur:

```markdown
- YYYY-MM-DD given description said "<original>" -- primary source confirms "<actual>"
```
