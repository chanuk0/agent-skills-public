# Design Spec -- Carousel Template v3

`templates/base.css` and `templates/patterns.html` are the executable source of truth. This
document is for choosing a pattern and for the eye-check at the end.

## Tokens that don't change

| Item | Value |
| --- | --- |
| Canvas | **1080 x 1350px**, 4:5 |
| Safe padding | 72px sides, 72px top, 96px bottom |
| Font | Inter, then Pretendard, then the system stack |
| Dark ground | `#172137` |
| Paper | `#F5F2EA` |
| Ink | `#1A1D22` |
| Lime | `#50F878` |
| Gold | `#FAD64A` |
| Soft yellow | `#FFE98A` |
| Muted grey | `#6B7280` |
| Rule | `#D8D3C6` |

Swap these hex values for your own brand once, in `base.css`, and leave them alone after
that. The layout assumes one dark ground, one paper tone, and two accents.

- No rounded corners, card shadows, or decorative shapes. The circular step numbers and the
  circular profile image are the only exceptions.
- Two or three colors per card. **Lime** marks categories, steps, and CTAs. **Gold** marks
  one decisive number, rate, or deadline. **Soft yellow** is for secondary categories and the
  save button.
- Never recolor a photograph away from reality.
- Never override a token with inline CSS or an extra `<style>` block.

## Type scale and volume

| Element | Size | Volume |
| --- | ---: | --- |
| Cover title | 92px | 2 lines, about 22 characters per line |
| Photo and official title | 62px | 2 lines, about 26 characters per line |
| Text card title | 68px | 2 lines |
| CTA title | 76px | 2-3 lines |
| Body | 38px | 2 sentences maximum |
| Checklist item | 42px | 3-5 items, one line each |
| Comparison headline number | 84px | one per option |
| Single-number card | up to 240px | one number |
| Single-number caption | 56px name, 50px detail | 1-2 lines each |
| Source and page number | 30px | 1 line |
| Absolute minimum | 28px | official-screenshot helper text only |

## The patterns

### `card--cover` -- first card only

- The photo occupies the top 940px, `cover`.
- The gradient runs from y=380px to the bottom. Never lay an opaque black box over it.
- Text is pinned to 72px sides and 96px bottom.
- The eyebrow is one 30px label on lime. Don't list audiences, conditions, or product names.
- The title is 92px over two lines, ideally under about 45 characters total. One hook, no
  supporting sentence, from: benefit, result, deadline, news, twist. **One piece of concrete
  detail**, with the rest pushed to card two. Conditions and risk only when they are the
  story. Gold goes on one verified number or deadline, once.
- Page number top right.
- **No document screenshots.** Compare a stock cover with a people-free AI cover under the
  same title and let the user choose. If a person is unavoidable in the AI image, no face.

### `card--photo` -- photo body card

- Top 810px (60%) photo, bottom 540px (40%) information panel.
- The panel keeps 56px top, 72px sides, 96px bottom.
- Order: 56px circular step number plus 32px lime category, 62px title, 38px body.
- Source bottom left, page number bottom right.

### `card--official` -- screenshot of a real screen

- Top 810px is paper with 72px padding, a white screen frame, and a 1px rule.
- The frame's interior is roughly **880x558px** and the image is `contain`. A full-page
  screenshot dropped in here is unreadable. Crop **one block** — the table or the sentence —
  to **1:1 to 1.8:1, ideally 1.6:1**.
- The smallest body text in the crop must be at least **1/34 of the crop width** in height.
  Below that, crop tighter or zoom the browser and re-capture. **Never upscale.**
- Cropping must not remove a condition or its context. If the sentences you need are far
  apart, use `card--official-zoom`.
- Open the PNG at 100% and read it before shipping.
- An 8px gold underline may mark the one sentence to look at.
- The bottom panel is the same dark structure as `card--photo`.
- **No AI images.** Only real captures with `data-photo-origin="official"`.

### `card--official-zoom` -- screenshot with a callout

- In the top 810px: the original on the left, an arrow in the middle, the excerpt on the right.
- The original is `contain` to keep the context, with a gold border marking the excerpt's
  location. If the original is so wide the text mushes, crop to that section and move the
  words that must be read into the excerpt on the right.
- Use it only when seeing the location speeds up comprehension. A plain screenshot is better
  served by `card--official`.
- **No AI images.** Real captures only.

### `card--checklist` -- requirements and documents

- Dark ground, fixed padding.
- Lime label top left, page number top right, 68px title.
- Three to five items, 40px number plus a one-line 42px sentence.
- Gold-underline exactly one decisive item.
- Source bottom left, under the rule.

### `card--compare` -- A against B

- Top structure matches the checklist.
- The middle is two columns on the dark ground with a 1px divider. Labels 34px, headline
  numbers 84px, conditions 36px.
- The bottom resolves it in one 42px sentence: **who should pick which**.
- The reader should see who chooses what at a glance, not merely which number is bigger.

### `card--steps` -- the sequence

- Three or four steps stacked under the 68px title.
- Step boxes are 72px transparent squares with a border; numbers are lime. The final,
  decisive step may take a gold border.
- Step titles 44px, notes 34px.

### `card--number` -- one number

- Dark ground, number and unit separated, one number in gold at up to 240px.
- Its precise name in white at 56px; the audience or stacking conditions at 50px. Two lines
  each, maximum. The number stays at 240px — **don't shrink it to make room.**
- Several numbers at once means you want the comparison or checklist pattern instead.

### `card--caution` -- a caveat that costs

- Dark ground, gold-bordered label, 68px title, two or three 42px items.
- Use at most once, and only where loss of principal, debt, fees, auto-renewal, long lock-in,
  or irreversibility genuinely changes the decision. **It is not a device for making ordinary
  conditions look like warnings.**

### `card--myth` -- correcting a belief

- The belief on top, faded, at 52px; a lime downward arrow; the confirmed fact below at 62px.
- Only when the gap between a widely-held belief and the official fact is itself the value.

### `card--cta-channel` -- channel CTA

- Dark ground, lime arrow top left, page number top right.
- 76px CTA title with only the closing phrase in lime.
- Save and follow buttons, with your real profile image and account details pinned at the
  bottom.

### `card--cta-comment` -- comment for a resource

- Show the comment keyword and exactly what you will send.
- Only when the resource and the delivery method both exist.

### `card--cta-reply` -- comment to be answered

- Show what to write and how you will respond.
- Only when you have the capacity to actually answer.

## Set rules

- First card `card--cover`, last card one of the three CTAs.
- Five to eight cards, default five or six. Delete any card that doesn't change a judgment or
  an action.
- Prefer real screenshots, licensed non-AI stock, and official images; use text patterns
  where the information density is high.
- One AI image maximum in the final set, and none in the body if the cover is AI.
- Never run three photo cards or three text cards in a row.
- One message per card, and never the same photo on two consecutive cards.
- Never repeat the same requirement or caution across a card and the caption. One dedicated
  caution card, maximum.
- Every information card carries its source bottom left as
  `Source: <body or product> official material - checked YYYY.MM.DD`.
- Page numbers: top right on the cover and the CTA, bottom right everywhere else.

## Eye-check

Open the PNGs. Actually open them.

- Scaled down to 375px wide, are the title, body, and source still readable?
- Is the cover title two lines, and does it avoid covering the subject of the photo?
- Do the two full previews differ only in the cover image — same cards, same order, same
  pixels from card two on?
- Did chat get two links to the **full previews**, not two bare cover images?
- Is the finished set at one AI image or fewer, with no people and no faces? If a person was
  unavoidable, is it only hands or a back, with the face fully out of frame?
- Does the cover title alone deliver both the core of the topic and a reason to swipe?
- Is the 810:540 split and the fixed padding intact on photo and official cards?
- Are lime and gold still doing separate jobs, with gold used exactly once?
- Have any rounded cards, shadows, or stray decorations appeared?
- Is the official screenshot uncropped of its meaning, and not swapped for an AI image?
- Is there any personal data left in a screenshot — names, account numbers, addresses, phone
  numbers, barcodes?
- In the AI image: no faces, no garbled text, no invented logos, and do the objects,
  reflections, and shadows look right?
- Are the page numbers and the denominator correct on every card?
- Does the last card's ask match how the account actually operates?
- Have conditions or risks been inflated into the subject, or repeated across cards?
