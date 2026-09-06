# Content Pipeline Skills for Claude Code

Four [Claude Code Skills](https://docs.claude.com/en/docs/claude-code/skills) that take a
content idea from *"I have nothing to post today"* to a published blog post and an
Instagram carousel — without inventing a single fact along the way.

These are extracted and generalized from a content operation I actually run. The domain
specifics are stripped out; the pipeline, the failure modes, and the guardrails are the
part worth reusing.

```
  topic-scout  ──▶  topic-brief  ──┬──▶  blog-post      (long-form, search traffic)
  find what to      verify it,     │
  cover today       one-pager      └──▶  carousel-post  (5-8 image cards + caption)
```

---

## Why these exist

I kept hitting the same four failures when I asked an LLM to help me publish things:

| What went wrong | Which skill fixes it | How |
| --- | --- | --- |
| It suggested topics I had already covered, or events that ended last month | `topic-scout` | Three-layer dedup script + a hard filter that drops any candidate without a live primary source |
| It filled gaps with plausible-sounding numbers | `topic-brief` | Every number needs a named primary source; anything unconfirmed stays literally `[unconfirmed]` |
| Drafts drifted into keyword soup and empty friendliness | `blog-post` | Write in three passes — fact map, reader-decision map, then sentences — with a checker script that fails the draft |
| Slide decks looked fine but were unreadable on a phone | `carousel-post` | A fixed 1080×1350 template, a legibility floor for screenshots, and a byte-identity check across export sets |

The common thread: **the model is good at producing text and bad at knowing when it
should stop.** Each skill is mostly a list of places to stop.

---

## The four skills

### 1. `topic-scout` — decide what to cover

Rotates through your beats on a fixed schedule so you don't mine the same vein for a week,
walks a curated source list, and scores survivors against a rubric you calibrate from your
own performance data.

- `scripts/axis.py` — deterministic beat rotation from the date. Same day, same answer, on
  any machine, with no state file.
- `scripts/dedup.py` — two-layer duplicate detection: name similarity with dates stripped,
  plus **rare-anchor sharing** so `"ISA tax change"` and `"new ISA rules announced"` get
  caught even though they barely share characters.

The rubric ships with a worked example that documents which "everybody knows" heuristics
did **not** survive measurement, and why they were removed from scoring.

### 2. `topic-brief` — verify it before anyone writes anything

Turns a pile of links into a one-page brief. The core idea is the **anchor**: before any
searching starts, you pin down who the organizer is, what the benefit is, which round or
edition this is, and when it expires. Every search result that contradicts an anchor gets
discarded rather than blended in.

That one rule kills the most common research failure I hit — the model wanders off, finds
a *similar* thing from a competitor or from last quarter, and quietly merges it in.

### 3. `blog-post` — long-form draft, keyword to checker

Keyword selection (publication volume **and** search demand, never one axis alone), one
primary structural pattern out of six, three-pass drafting, then a checker script that
looks at markup, disclosure blocks, title/keyword agreement, and slug format.

- `scripts/check_post.py` — 20+ mechanical checks. It is deliberately narrow: it verifies
  only what can be verified mechanically, and the skill says so, so the model can't claim
  a pass it didn't earn.

### 4. `carousel-post` — image cards plus caption

A fixed card template (13 patterns, one CSS file copied byte-for-byte into every output)
so posts stay visually consistent, plus a headless-Chrome capture pipeline.

- `scripts/capture.py` — HTML → PNG via headless Chrome or Edge. No Puppeteer, no install.
- `scripts/make_preview.py` — numbered contact sheet, rendered as HTML and screenshotted by
  that same browser, so the pack needs no imaging library at all.
- `scripts/export_sets.py` — builds two ready-to-post sets (cover A vs cover B) and
  **fails** if anything after the cover differs between them.
- `scripts/check_cards.py` — template drift, card count, caption structure, and CTA
  agreement between the last card and the caption.

---

## Install

Skills live in `~/.claude/skills/` (personal) or `.claude/skills/` (per project).

```bash
git clone https://github.com/chanuk0/agent-skills-public.git
cp -r agent-skills-public/skills/* ~/.claude/skills/
```

Then just describe what you want — Claude Code loads a skill when your request matches its
`description`. You never call them by name.

```
"find me something to post about today"        → topic-scout
"check this link and write it up"              → topic-brief
"turn that brief into a blog post"             → blog-post
"make a carousel out of it"                    → carousel-post
```

**No dependencies.** Python 3.8+ standard library only — PNG dimensions are read straight
out of the file header, and the contact sheet is rendered as HTML and screenshotted by the
same headless browser that captures the cards. `carousel-post` needs Chrome or Edge
installed (it finds them on its own; `--chrome` or `CAROUSEL_BROWSER` if not).

---

## Configure before first use

These skills are domain-neutral, which means three files are **templates you fill in**,
not settings you can leave alone:

| File | What you put there |
| --- | --- |
| `topic-scout/references/beats.md` | Your beats and the primary sources for each one |
| `topic-scout/references/scoring.md` | Your scoring rubric, calibrated on your own numbers |
| `carousel-post/templates/patterns.html` | Your handle, description, and profile image in the three CTA cards |

`beats.md` is the source of truth for `axis.py` — the script parses that file rather than
holding its own copy of the list, so the two can't drift apart.

---

## How these are built

A few conventions that carried across all four:

**Write down what failed, not just what to do.** Every skill opens with the specific ways
that job goes wrong. `"Don't invent numbers"` is ignorable. `"The most common accident in
this skill is searching from a thin row and coming back with a different topic entirely"`
is not.

**Put the judgment in a script when a script can hold it.** Duplicate detection, image
dimensions, byte-identity between export sets — these are decisions a model makes
inconsistently and a script makes the same way every time.

**Distinguish "didn't run" from "passed".** Every skill requires reporting `not run` plus
a reason instead of claiming a check passed. This one line changed more output quality
than any amount of prompt tuning.

**Route to one place.** Each skill states which sibling skill handles the adjacent job, so
requests land in one place rather than being half-handled in three.

**Keep the source of truth single.** Source lists, colors, card patterns, and CSS each live
in exactly one file that the others read or copy verbatim.

---

## What's not in here

The private repo these came from also carries drafts, competitor research collected from
other people's sites, and brand assets. None of that is here — the research isn't mine to
republish, and the brand assets aren't useful to anyone else. What's left is the pipeline.

Example content in the reference files is illustrative. Where a number appears in a rubric,
it's there to show the *shape* of the calibration, not because it's true for your account.

---

## License

MIT — see [LICENSE](LICENSE). Use them, fork them, rip one apart for a piece you need.
