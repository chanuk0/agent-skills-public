# Keyword

Step one of writing. Decides **which search you are writing for**. Separate from any SEO
plugin score — that gets measured in the browser later.

The output is a focus keyword plus **verified high-value keywords that can be bundled into
the title naturally**. Aim for three to five, drop to one or two the moment the title stops
reading like a sentence.

## What counts as a high-value keyword

**Low publication volume, real search demand.** You need both axes. One axis alone gives you
either a keyword everyone is already fighting over, or a phrase you made up that nobody
types.

| Axis | What you're measuring | How to check |
| --- | --- | --- |
| Publication volume | How many posts put that phrase **in the title** | Search-engine title-match count, `allintitle:"keyword"` |
| Search demand | Whether people actually type it | Autocomplete presence and position, related searches, "people also ask", forum and Q&A questions |

- Measure publication volume as **exact title matches, not total documents.** A post that
  mentions the phrase in passing is not a competitor.
- No trace in autocomplete or related searches means it isn't valuable even at zero
  competition. **That's zero demand.**
- Can't get a number? **Say it's an estimate.** Never invent volume, competition, or cost
  figures.

## Order of work

1. **Get the source material.** A `topic-brief` first, otherwise the user's links, text, or
   files. If neither exists, ask. Don't invent a topic and proceed.
2. **Extract from it:** the core subject, the problem the reader has, the search intent, and
   what one post can actually resolve.
3. **Widen the candidate list.** Attach the modifiers below to the core noun until you have
   ten or more. Take phrasings **verbatim** from autocomplete and related searches — don't
   tidy them up.
4. **Check live results yourself.** No scoring without searching. Check both axes for every
   candidate; a candidate scored on one axis doesn't go in the table.
5. **Judge the competition.**
   - Weak signals: thin posts, old dates, forum answers only, copy-paste summaries, titles
     that don't match the query, no local context
   - Strong signals: official pages, major publishers, recent expert coverage, high-authority
     comparison pages
   - You are asking whether **you** can win, not whether the volume is large.
6. **Prefer long tail.** It should connect naturally to the topic and be fully answerable in
   one post.
7. **Build the title bundle** using the section below.

## Modifiers to combine

`how` `requirements` `who` `how much` `best` `vs` `review` `apply` `deadline` `pitfalls`
`beginner` `students` `first job` `2026` `latest` `<place>` `<brand>`

## Bundling into a title

Individually, high-value keywords each carry little volume. When the intents genuinely
differ and the sentence still reads well, **stack three to five in one title** to widen the
entrance. Readability and the promise of the title outrank the count.

```
[keyword bundle]   ,   [the human tail]
  what search reads        why anyone clicks
```

- Lead with the **primary keyword, exact match.** Don't reorder its words or wedge anything
  into the middle.
- Choose the rest for **different intents** — requirements, deadline, amount, eligibility,
  review. One phrasing per intent.
- **Share the head noun.** Don't write it twice to fit two phrases; put the tails next to
  each other after one head noun and both combinations get picked up.
- **Nesting counts once.** `student grant` plus `student grant requirements` is one keyword,
  not two — the longer one already captures the shorter. Fill the three-to-five with
  **genuinely different** searches.
- Don't break a keyword with connecting words. `requirements of the grant` (no) →
  `grant requirements` (yes).
- **Always keep the tail.** A title that is only keywords is not what this skill makes. Put
  an audience, a number, or the reader's own words in the tail.
- Don't chain keywords with `|`, `/`, or `-`. One comma is the limit.
- **Keep it near 60 characters.** Longer and search results truncate the tail away. If the
  bundle won't sit naturally, **cut to one or two.** Never break the title to hit a count.
- Don't scatter the title's keywords back through the body. Density padding is exactly what
  this skill exists to prevent.
- Unconfirmed values never go in the title. `status.md` decides that.

```
listy      Student grant 2026 | requirements | deadline | full guide     <- no tail
wordy      Why the student grant deadline moved this year               <- one keyword
bundled    Student grant 2026 requirements and deadline, what changed for first-years
```

If you put a count in the title, count the body and make it match. Promise five and deliver
four and the checker fails you.

## Slug

Leave the slug empty and most CMSs will use the title verbatim, which for non-ASCII titles
becomes a wall of percent-encoding. Set it explicitly, every time.

- **Lowercase ASCII letters, digits, hyphens.** No spaces, underscores, capitals, or
  punctuation. Transliterate proper nouns.
- **Three to five words, under 60 characters.**
- Drop articles and stop words (`the`, `a`, `of`, `to`, `is`). Keep the nouns.
- Include a year or round number only when it's genuinely the point of the post.
- Don't repeat the date or category — the URL structure already carries those.

```
title   Student grant 2026 requirements and deadline, what changed for first-years
slug    student-grant-2026-requirements          (yes)
        %ec%b2%ad%eb%85%84-%ea%b8%88...          (no, title left as-is)
        Student_Grant_2026                        (no, capitals and underscore)
        student-grant-2026-requirements-and-deadline-for-first-year-students   (no, too long)
```

**Never change the slug of a published post.** The old URL breaks along with every link and
index entry pointing at it. If you truly must, set up a redirect at the same time and say so.

## Output

A top-five table. **Publication volume and search demand in the same table** — that's what
makes the verdict visible.

| Rank | Keyword | Intent | Est. demand | Title-match volume | Competition | Verdict | Why |

The verdict column is `yes` / `maybe` / `no`. Mark any estimated number `est.` in its cell.

Then only these:

- **Primary keyword and why** — this becomes the focus keyword
- **One to five keywords to bundle into the title** — from the table. Fewer than three
  `yes` rows means research more. If they still don't appear, or the title reads badly,
  **cut the count and give a one-line reason**
- **Three title candidates** — all carrying the bundle, differing only in the tail
- **Slug** — by the rules above
- **One meta description**
- **Two or three supporting keywords** for the body — as section subjects, not density filler
- **Internal link candidates**

Do **not** produce five titles, five FAQs, a heading outline, or a pre-publish checklist
here. Structure is `patterns.md`'s job and the checklist comes out of the output step.
Produce them twice and they contradict each other.

## Evidence

- Link the searches you actually ran.
- Label estimates as estimates.
- Separate what you observed from what you inferred.
- If you can't search, **stop and say so.** Never recommend an unverified keyword.

When the user gives you a keyword, it is **fixed as the primary.** Don't replace or grade it.
Narrow the research around it and **still build the title bundle.** If you can't search, write
the title on that keyword alone and say that's what happened.
