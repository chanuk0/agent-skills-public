# Beats and Sources

**This file is the single source of truth for both the beat list and the source list.**
`scripts/axis.py` parses it — the script holds no copy of its own, so the two can't drift
apart. Edit here, and the rotation updates.

Everything below is an **example**. Replace the beats and the URLs with your own before
first use. The structure is what matters.

## How to read this

- Beats are grouped into tiers. The tier sets the base score in `scoring.md` and how often
  the rotation picks the beat.
- Open a beat's sources **from the top down**. Put the sources that actually produce new
  items most often at the top.
- `index` sources are list pages — new items are visible immediately.
  `announcement` sources are press releases or notices — you have to read dates.
  `search` sources have no public index; you find items by searching and then
  **confirm them on the official domain**.
- Whatever the source, **a candidate needs the primary-source URL for that specific item.**
  The URL of a list page is not a source.

## Format rules for this file (`axis.py` depends on them)

- Tier heading: `## Tier A (base 60)` — letter then base score in parentheses.
- Beat heading: `### Beat name` — directly under its tier.
- Source table: three columns, in this order — `Source | Type | URL`.
- A `> ` blockquote directly under a beat heading becomes a note printed with that beat.

---

## Tier A (base 60)

Beats that reliably perform. The rotation picks from here most often.

### Funding and grants

> Narrow this to your specific audience. A general funding roundup performs like any other
> roundup; the same funding filtered to one clearly-named group is a different post.

| Source | Type | URL |
| --- | --- | --- |
| National opportunities portal | index | https://example.gov/opportunities |
| Regional program directory | index | https://example.gov/regional/programs |
| Department newsroom | announcement | https://example.gov/news/releases |

### Deadlines and application windows

| Source | Type | URL |
| --- | --- | --- |
| Official application calendar | index | https://example.org/calendar |
| Program announcement board | announcement | https://example.org/notices |

### Rule and policy changes

| Source | Type | URL |
| --- | --- | --- |
| Regulator newsroom | announcement | https://example.gov/regulator/news |
| Official register of changes | announcement | https://example.gov/register |

---

## Tier B (base 50)

Beats that work but need a sharper angle to land.

### Promotions and limited offers

> **The only beat with no public index.** Every company runs its own promo page and they
> never aggregate. Rules for this beat are different:
>
> - Search, but **put the company name in the query**. A generic query returns affiliate
>   blogs and nothing else.
> - Confirm every hit on **that company's own domain**. Blogs and forums are how you found
>   it, not the source.
> - This is the beat where **user tips work best.** If someone hands you a link, process
>   it before walking the source list.

| Source | Type | URL |
| --- | --- | --- |
| Company promotions page | search | official domain only |

### Tools and services

| Source | Type | URL |
| --- | --- | --- |
| Vendor changelog or release notes | announcement | https://example.com/changelog |
| Vendor status and pricing page | index | https://example.com/pricing |

### Jobs and qualifications

| Source | Type | URL |
| --- | --- | --- |
| Public employment portal | index | https://example.gov/jobs |
| Certification body notices | announcement | https://example.org/exams/notices |

---

## Tier C (base 40)

Below average in your measurements, or too small a sample to tell.
**Mine these only when the rotation lands on them.**

| Beat | Source | Type | URL |
| --- | --- | --- | --- |
| Housing and loans | Housing authority listings | index | https://example.gov/housing |
| Investing | Exchange or market notices | announcement | https://example.org/market/notices |
| Consumer products | Trade association notices | announcement | https://example.org/association |

---

## Competitor and benchmark data

If you keep exported performance data from accounts you benchmark against:

- **Don't scrape platforms directly.** Login walls, terms violations, unreliable data.
- Use exports as a **static snapshot** answering "which beats land", not "what did they
  post this week". That output is the base scores above.
- When you add a new export, read the new rows' captions and look for a **subject that
  isn't in your beat list yet**. That's the signal worth acting on.
- A link a user sends you directly is a **user tip**, handled ahead of the source walk.
