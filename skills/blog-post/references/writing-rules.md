# Writing Rules

Voice lives in `voice.md`. Block order lives in `patterns.md`. This file covers **markup and
fact handling only.** Where they conflict, follow `voice.md`, then `patterns.md`, then this.

The example class names below assume a WordPress block theme. On another CMS, keep the rule
and swap the class.

## Two readers, one URL

The same page serves two people with opposite behavior.

| | From search | From a social link |
| --- | --- | --- |
| Device | Desktop and mobile | Almost entirely mobile |
| Time before bouncing | 10-20 seconds | 3 seconds |
| What they want | Completeness, evidence | To know instantly whether this is about them |

Don't split the post. Layer it top to bottom.

```
[scan layer]  situation, misconception, core answer -> one of: summary list / conclusion table / decision card
[body layer]  the primary pattern's H2 sections -> call to action -> situational actions or wrap-up
```

The first screen's job isn't to hit a number quota or fill a fixed card. It's to let the
reader recognize **whether this is about them** and **what they'll be able to decide**.

Don't build a separate landing page for social traffic. You lose the time on page, and two
URLs with nearly identical content is duplicate content.

## HTML

- **No `<h1>` in the body.** The CMS title field emits the H1. Start with the intro
  paragraph and use `<h2>` from there.
- Give every `<ul>` and `<ol>` the theme's list class (`class="wp-block-list"` on WordPress).
  Without it many themes apply a large default indent.
- **No manual table of contents.** Most themes generate one from the headings. No "Contents"
  heading, no TOC `<nav>`, no list of anchor links.
- Tables: two or three columns. Four or more scroll sideways on a phone.
- Long enumerations (regional lists, contact tables) go at the bottom, away from the scan layer.
- Mix question headings with label headings. Avoid bare classifying nouns like
  `Eligibility`, but don't force every heading into a question either.
- `<blockquote>` is for verified hooks, decision criteria, real risks, and the two
  disclosures specified below. Nothing else.
- No `<hr>`.
- No `<script>`, `<iframe>`, tracking code, or elaborate inline CSS. The call-to-action
  accessibility styles below are the only exception.
- Images go in as `<figure>` **only when you have an actual file or URL.** Otherwise they go
  in the image plan outside the body.
- The image plan must also state the no-people rule. Don't propose
  `a student looking at their phone` and then quietly drop the person in the prompt.

### Call-to-action button

Full width, fixed markup:

```html
<div class="wp-block-buttons" style="width:100%;">
  <div class="wp-block-button" style="width:100%;">
    <a href="OFFICIAL_URL" class="wp-block-button__link wp-element-button" style="font-size:22px;line-height:1.45;padding:20px 28px;min-height:68px;width:100%;box-sizing:border-box;display:flex;align-items:center;justify-content:center;text-align:center;" aria-label="Start your application on the official site">Apply on the official site</a>
  </div>
</div>
```

- The label names the destination **and** the action. Not a bare `Learn more`.
- If applying is the post's final action and you verified the official starting point, the
  label is `Apply on <service> official site` and the link is where they can actually start.
  If you couldn't verify a deep link, link the home page — the same principle holds.
- Use `Check the requirements` only when the post is about deciding whether to apply, or when
  you couldn't verify the official starting point.
- **Below an apply button, put a walkthrough that starts from that site's first screen:**
  which menu or button -> eligibility check or sign-in -> details and documents -> submit ->
  how to confirm. Follow the real screens.
- **Never guess at screens.** Confirm menu names, required documents, and the common
  drop-off points against the official pages or FAQ. Generalize or omit what you couldn't
  confirm. Screens change, so include the date you checked and the official help route.
- Don't invent your own CTA classes. Button? Use the markup above. Just a note? Plain
  paragraph.
- Place the CTA **after the summary of eligibility and deadline.** In an apply-flow post,
  nothing goes between the CTA and the walkthrough.
- Don't repeat the same link throughout the post. Once more only at a genuinely different
  decision point.
- `rel="nofollow sponsored"` on sponsored and affiliate links only. Never on official ones.

## Fact handling

- Body facts come from **primary documents**: official pages, public notices, regulations,
  open data, product disclosures.
- Benchmarks and search results are for **structure and keyword research.** Not evidence for
  eligibility, amounts, deadlines, or steps.
- Link a primary source next to every fact block, or beside the CTA.
- Values you can't confirm from a primary source **come out.** Don't fill the gap with
  another blog's claim.
- State the checked-on date in the body.
- If some values are `in force` and others are `about to change`, read `status.md`. Revisions,
  amendments, new schemes, and second rounds all qualify.
- Unconfirmed values never appear in the summary card, the title, the meta description, or a
  promo hook. Only in a labeled comparison table in the body.
- Separate `up to`, `effective`, and `blended` figures from actual rates, and state the
  conditions under which they hold.
- Before combining two benefits, confirm in an official document that they stack. Don't infer
  it from a shared administering body.

## Top and bottom disclosures

For money, tax, policy, or public-program posts, **collect general disclosures at the top and
the bottom.** The wording alone doesn't confer legal protection. Accurate facts, the
checked-on date, primary sources, and prompt corrections come first; the disclosure clarifies
the scope and that the reader needs to verify.

### Top -- short scope note

The first block of the body. One or two sentences. Don't bolt an investment disclaimer onto a
post that has nothing to do with investing.

Financial products, investing, accounts, tax:

```html
<blockquote class="wp-block-quote has-text-align-center disclaimer disclaimer-top">
  <p><em>This is general information, not individual investment, tax, or legal advice.</em></p>
</blockquote>
```

Grants, events, application information:

```html
<blockquote class="wp-block-quote has-text-align-center disclaimer disclaimer-top">
  <p><em>General information as of the date checked. Eligibility, dates, and funding can change with later notices.</em></p>
</blockquote>
```

### Bottom -- detailed disclosure

The last block of the body. Keep only the clauses that apply, and replace every placeholder
with a real value before output.

```html
<blockquote class="wp-block-quote has-text-align-center disclaimer disclaimer-bottom">
  <p><em>This post is general information based on official sources checked on [DATE]. Rules, rates, eligibility, and schedules can change, and worked examples may differ from your result. Before opening, extending, closing, contributing, or trading, check the latest guidance from the relevant body and your provider. The final decision and its consequences are yours.</em></p>
</blockquote>
```

- Investment products: add that the principal can lose value.
- Policy or tax proposals: add that it can change during passage into law.
- Grants and events: add that funding, regional notices, and documentation can differ.
- **Don't repeat general disclaimers mid-body.**
- Do keep a **specific** risk next to the fact it applies to when it changes the decision
  right there: early-exit clawback, principal loss, pre-approval required, unenacted
  legislation. That's core information, not boilerplate.

## Safety

- Not allowed: guaranteed returns or principal, unsupported performance claims,
  reader-specific instructions on what to buy, how much, in what proportion, or when.
- Allowed: real product names, neutral comparison, worked examples, general decision
  criteria, links to official information.
- For investment and crypto topics, the CTA is "check the official information", never "buy".
- Tax calculations state their assumptions first and link the official basis.

## Ads

- Never write anything that encourages or implies clicking an ad.
- Label ads only as `Advertisement` or `Sponsored`. Never `Recommended`, `Required reading`,
  or `Apply here`.
- Never place an ad immediately above or below the CTA button. **At least one meaningful
  content block in between.**
- Never build an `ad -> CTA -> ad` stack. That reads as click coercion.
- Never style an ad to look like navigation, an official apply button, a download button, or
  a table row.
- Don't load a short post with ads.

Acceptable positions: after the intro has delivered the core answer, between major sections,
after the conclusion. Avoid: before the first answer, mid-way through steps, inside a table,
between a warning and its resolution, next to the CTA.

With no ad code, use this placeholder:

```html
<div class="ad-slot" aria-label="Advertisement">
  <p>Advertisement</p>
  [AD_SLOT]
</div>
```

## Images

- **Every post needs a lead image.** No lead image, not done.
- No people in generated images: no faces, bodies, hands, silhouettes, crowds, avatars, or
  humanoid characters. Use typography, objects, app and web UI, documents, icons, diagrams,
  and abstract forms. Put `no people, no human figures` in the generation prompt.
- If a person appears incidentally in an official screenshot, use a different asset or crop
  them out.
- Confirm reuse rights on official and third-party images and attribute them.
- **Upload and set** the lead image in the CMS. Putting it at the top of the body is not the
  same thing.
- Work the focus keyword naturally into the alt text.
- If an upload fails, say so immediately. Never let it pass silently.

### Lead image spec

**These values don't change per post.** Pick them once for your site and leave them alone.
Without a fixed spec, image style drifts within a week.

| Item | Value |
| --- | --- |
| Size | **1920 x 1080px** (exactly 16:9) |
| Filename | `<slug>-featured.png` |
| Background | One light, consistent brand background |
| Accents | Two brand colors, no more |
| Cards and documents | White |

**Why 16:9.** Home and archive cards usually place the image in a fixed slot with
`object-fit: contain`, so a mismatched ratio shows bands of background above and below. A
16:9 file fills a 16:9 slot exactly. Don't ship an image model's default output size (often
3:2) — that leaves the widest bands.

On desktop, card height often stretches to match adjacent text, so some band can remain at
any ratio. That's a CSS question (`contain` versus `cover`), not a failure of this spec.

**Color and material.** Light background, two accent colors, one material — either a soft 3D
render or flat vector, never both in one image. Leave generous whitespace and express one
idea with one metaphor.

**Not allowed.**

- Dark full-bleed backgrounds.
- Carousel-cover grammar — big headline plus badge plus several explanation cards crammed
  into one image. The title field renders the title; the image doesn't replace it.
- Your social-carousel accent palette. Those are a different skill's tokens. Don't make the
  blog lead and the carousel cover the same picture.
- Uploading the generator's filename as-is (`exec-<uuid>.png`, `thumbnail.png`, non-ASCII
  names). Rename to the spec first.

**Check it after you make it.** Don't eyeball it.

```bash
python scripts/check_post.py <html> --pattern <pattern> --title "<title>" \
  --slug "<slug>" --featured <image path>
```

## Short promo message

What a channel or bot sends isn't an article. It's **one reason to tap the link.**

- Three to six lines, 150 characters or fewer including spaces.
- First line: who it's for, and the number. People who don't qualify filter out here.
- Markdown won't render. No `*`, `#`, or `[]()`.
- Three emoji maximum, only at the start of a line.
- One link, last line. The line above it carries the condition or the deadline.
- Only facts that are already in the post. Never introduce a new one.
- Not published yet? Don't invent a URL — write `[insert URL after publishing]` and report it.

Produce this by default. If the user says search-only, skip it and say why in one line.
