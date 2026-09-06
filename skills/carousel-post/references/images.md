# Images

The cover is the thumbnail that decides whether anyone stops. Before finalizing, build
**two covers under the same title** — a licensed non-AI stock photo and a people-free
photoreal AI image — and let the user pick. Body cards prefer real screenshots, stock, and
official images. **Never ask the user to go and shoot something.**

## 0. Cover priority

1. **Option A, free stock photo** — a non-AI photo whose licence and original page you can
   verify. Scenes where someone interacts with the object, place, or action work best;
   prefer hands, backs, and first-person framing over faces. A user-supplied photo is used
   only when they explicitly say to use it.
2. **Option B, people-free photoreal AI** — the subject's key object, place, or situation,
   made to look genuinely photographed. No people, as a rule. If unavoidable, hands or a
   back only, and **never a face**.
3. **Official screens and official supplied images** — first choice for body cards that need
   evidence. **Never put a notice or an app screen on the cover.**

The cover image does not replace the title. The visual makes the subject recognizable; the
card HTML title supplies the one or two facts — amount, audience, deadline, result — needed
to understand it. Don't drag conditions onto the cover every time.

## 1. No shoot requests

Option A always comes from a free image site. When the first search comes up short, widen in
this order:

1. Change the action: `exam registration` -> `hands studying` -> `laptop and notebook`.
2. Change the language of the query and try a different free site.
3. With no exact scene, take a neutral everyday scene close to the subject.
4. If no real image can carry the fact, use an official screenshot or a text card.

Under no circumstances write a shot list or ask the user to photograph anything. Put the same
title and layout on the stock and AI covers, and build the final set once they choose.

## 2. Four origins

### `shot` -- supplied by the user

Photos, app captures, or video frames the user handed over. Names, account numbers, national
ID numbers, addresses, phone numbers, barcodes, and QR codes are **covered completely**, not
blurred.

### `stock` -- licensed non-AI photography

Real photographs from sites where the original page and the terms are clear. Before
downloading, check that the detail page doesn't flag it as AI-generated. Record the
photographer, the original URL, the licence URL, and the date accessed in
`photos/sources.md`. Prefer hands, backs, and everyday scenes over prominent faces, and avoid
visible logos, personal data, and anything that could mislead. **Never download from a search
thumbnail or an unattributed re-host.**

### `official` -- captures and supplied images from the source

For anything that needs evidence — numbers, eligibility, deadlines, procedure — capture the
official page yourself. Official product and press images are fine where the source and the
usage terms are clear. Cut to the sentence or the table rather than using the whole page as
a backdrop.

**Capturing includes cropping so it reads big.** The card's screen frame is about 880x558px
and the image is `contain`, so a wider capture means smaller text.

- Keep one block; cut the page header, the whitespace, and the surrounding menus.
- Crop between 1:1 and 1.8:1, ideally about 1.6:1. Too tall or too wide and the letterboxing
  shrinks the text.
- The smallest body text in the crop is at least **1/34 of the crop width** in height (900px
  wide means 26px).
- Blurry? **Zoom the browser and re-capture larger.** Never upscale.
- Open the card PNG at 100% and confirm you can read it. If not, crop tighter or move it to
  a text card.

Record the URL and the date accessed in `photos/sources.md`, and put the source and the
checked-on date on the card itself.

### `ai` -- people-free photoreal support

AI is for the option B cover, or for **one** genuinely necessary body illustration. Make it
look like a real photograph, and don't put people in it. If a person is unavoidable, hands or
a back only — never a face. Leave room for the card copy.

**One AI image maximum in the final set.** Choose the AI cover and there are zero AI body
images.

AI images **explain**; they are never evidence. Do not generate:

- Result screens — a payment landing, a balance, an approval, a completed application
- UI that could be mistaken for the real thing: official notices, banking apps, SMS alerts
- Scenes that look like a photograph of a real person saying or doing something
- Logos, products, documents, or figures that don't exist, presented as real

That information comes from a user-supplied photo, an official capture, or a text card.

## 3. Third-party images

Don't take images from news articles, blogs, forums, or other accounts, and don't use images
of unclear origin. Photographs distributed by the organization or company itself, and
licensed non-AI stock, are usable with the URL, the photographer, the licence, and the date
accessed. **With no usable real image, choose a text card — don't add a mood-filler AI image.**

## 4. The source register

`photos/sources.md` records every user photo, stock image, official capture, and AI image.

```markdown
| File | Origin | What | Source / generation note | Checked |
|---|---|---|---|---|
| photos/01-cover.jpg | shot | cover photo | supplied by user | 2026-08-31 |
| photos/01-cover-stock.jpg | stock | studying scene | photographer - photo URL - licence URL | 2026-08-31 |
| photos/03-rule.png | official | eligibility paragraph | https://... | 2026-08-31 |
| photos/05-scene.png | ai | checking monthly costs | natural light - 50mm - no text or logos | 2026-08-31 |
```

## 5. Placement

- The cover is chosen by the user from the stock and AI options under the same title.
- On a photo card the image occupies at least 55% of the card.
- Two images per card maximum, and never the same photo on consecutive cards.
- For app and official screens use `object-fit: contain` or a partial crop so nothing
  important is cut off.
- If small text, a logo, or a face appears in an AI image, **regenerate it.** Don't retouch.

## 6. HTML markers

Every `<img>` parent records its origin and a description.

```html
<figure class="photo" data-photo-origin="shot" data-photo-src="supplied by user 2026-08-31">
<figure class="photo" data-photo-origin="stock" data-photo-src="photographer - photo URL - licence (accessed 2026-08-31)">
<figure class="photo" data-photo-origin="official" data-photo-src="agency https://... (accessed 2026-08-31)">
<figure class="photo" data-photo-origin="ai" data-photo-src="AI generated 2026-08-31 - natural light, desk">
```

Allowed values are `shot`, `stock`, `official`, `ai`. `check_cards.py` enforces this.

## 7. Brand assets

Logos, characters, and the CTA box appear on the last CTA card only. Copy whatever you use
into `photos/` at the start of the job and reference `../photos/` from the HTML. Never write
a personal absolute path into a skill or an output. With no assets, build the CTA in text.

---

# Generating the AI image

## Cover option B -- photoreal, no people

The goal is a **natural photograph** whose subject reads even at feed thumbnail size. Keep
the framing and the lived-in detail of a real photo, and leave the people out.

- One main subject, large: the benefit, the audience's object, the key item, or the twist.
- One main subject plus one or two supporting elements. Keep the background simple.
- Prefer objects, places, and situations that stand for the subject.
- **Never render exact amounts, dates, or product names into the image.** The HTML title
  carries those.
- Natural light, as if shot on a 35mm or 50mm lens, with slight sensor noise and realistic wear.
- No people. If the scene demands one, part of a hand or arm, or a back. **Never a face.**
- Leave the bottom 35-45% dark or simple so the title sits on it.

```text
one sentence of the subject + one main object that stands for it + one or two supporting
elements + a real everyday space + 35mm or 50mm photograph + natural light + slightly
off-center framing as if handheld + 4:5 vertical + bottom 40% left clear for a title +
no people + no text, numbers, logos, or watermarks in the image
```

Avoid:

- Faces, front-facing people, AI models, anyone smiling at nothing
- More props than subject, so it isn't clear where to look
- Infographics made of many small icons
- Fake UI that could be mistaken for a real app, statement, or payment screen
- Generated text, amounts, dates, or brand logos inside the image

## Body AI -- one, and only if the cover isn't AI

Aim for the natural on-location photograph that accompanies a good feature article, not an
advertising render. Solve the body with real captures, official images, and text first.
**Pick the AI cover and body AI is banned.** Only when the stock cover is chosen and no other
method can carry the explanation do you generate one body image.

```text
subject and action + a real location + time of day and natural light + 35mm or 50mm
photograph + unstaged observer viewpoint + realistic signs of use + 4:5 vertical + no people +
clear space at the bottom or left for the title + no text, logos, or watermarks in the photo
```

Good texture:

- Soft window light on an overcast day, slight sensor noise, restrained depth of field
- A desk that isn't perfectly tidy, natural creases and wear
- Signs of use with nobody present, slightly asymmetric framing
- A real space that fits the subject

Avoid:

- Studio advertising light, plastic skin, over-cooked HDR, bokeh, or sharpening
- Dead-center symmetry, a showroom where everything is new, a model smiling at nothing
- Illegible generated text, fake bank or government logos, distorted phone UI
- Faces, front-facing people, AI models, contradictory reflections and shadows
- Generating the card's title or numbers into the image

Text and shapes go on in the card HTML, never at the image generation step.

## After generating

Open each image at full size and check:

1. Are there no people? If a hand or a back was unavoidable, is there any distortion at the
   edges of the body or the objects?
2. Is there anything that looks like text, numbers, a logo, or a watermark?
3. Do the light direction, the reflections, and the shadows agree with each other?
4. Do the setting, the season, the clothing, and the space look natural together?
5. Is there actually clear space where the card title goes?
6. Could anything here be mistaken for a real result or an official screen?
7. For a cover: does the subject read within a second, or does it look like generic stock?
8. For a cover: is there one clear main subject, with no small props stealing attention?
9. No faces at all — if a person crept in, is it only hands or a back, face fully out of frame?

**Anything off, regenerate. Don't retouch it away.** Put the final image in `photos/` and
record the date and a prompt summary in `photos/sources.md`.
