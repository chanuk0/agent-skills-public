# Card Structure

## Default skeleton

| Slot | Cards | Role | Pattern |
| --- | --- | --- | --- |
| 1 - cover | 1 | User picks stock or AI, plus a two-line hook title | `card--cover`, required |
| 2 - lead with the answer | 1 | How much, who, by when | `card--number` or `card--photo` |
| 3+ - body | 2-5 | One card, one message. Real screenshots and official images first | any bundled body pattern |
| caution | 0-1 | Only a caveat that would cost real money or access | `card--caution` |
| last - CTA | 1 | Channel intro / resource by comment / reply by comment | one of the three CTA patterns |

**Five to eight cards, default five or six.** If five carries the point, don't extend. Go to
seven only when there is an independent message that gets blurred by merging, and to eight
only when a genuinely complex comparison or procedure needs it. Never add a summary, a
warning, or a mood shot to hit a count. Mix stock photos with real screenshots, official
images, and text cards, and keep AI-generated images to **one** in the finished set.

The five-card default is `cover -> the answer -> who and what conditions -> how to do it,
including anything serious -> CTA`. The middle two can change roles by topic, but every card
except the cover and the CTA has to change what the reader thinks or does, once each.

## Four types

Decide first: **what does the reader of this topic have to decide?**

| Type | When | Body flow |
| --- | --- | --- |
| **Explainer** | A new notice, grant, or scheme | how much -> who -> by when -> where -> what to do now |
| **First-hand test** | You did it yourself | I did it -> the process -> the result -> how long -> the verdict |
| **Comparison** | Two or more options | the criteria -> A -> B -> side by side -> who picks which |
| **Checklist** | Several things to do | why now -> items 1-5 (one per card) -> the order |

A first-hand test is strong when you have real result screenshots. **Never dress up a test
with AI images when you have no evidence.** Switch to explainer and carry the facts with
official sources and text.

## Rules for card one

The cover is the only card the feed shows. It all ends here.

- Two cover options carrying the same title: **A, licensed non-AI stock; B, people-free
  photoreal AI.** Body cards are built once. The user chooses from two full previews.
  For A, prefer a real scene of someone interacting with the subject; for B, show objects,
  places, or situations without people. If a person is unavoidable in an AI image, hands or a
  back only, never a face.
- **Never put a document screenshot on the cover.**
- `preview-a.png` and `preview-b.png` differ on card one only. Don't touch body copy, order,
  or design mid-comparison.
- The title is **two lines maximum** and carries the core of the topic. Someone should
  understand from the cover alone what they gain or learn.
- Curiosity is not concealment. Lead with the benefit or the result, then create the reason
  to swipe out of a deadline, a piece of news, a twist, or a comparison. Conditions and risks
  belong here only when they are the story.
- Put a number in. **Name the number accurately** (`7.0% fixed` versus
  `7.0% including the bonus`).
- If the audience changes the decision, put it in the title or the eyebrow: `under 35`,
  `first-time buyers`, `students`.
- Don't build a title out of `full guide`, `must see`, `this is huge`, or `most people miss
  this` alone. Those cannot replace the number, the audience, or the result.
- One line gold, one line white, to create hierarchy.
- Page number bottom right (`1/8`). Knowing the length reduces drop-off.

Write **three** cover title candidates in `plan.md`, then pick one.

1. Benefit-led — what you get is immediately visible.
2. Timing-led — a deadline or an update makes it urgent now.
3. Twist-led — the interesting gap between expectation and reality.

All three must show the core of the topic rather than hide it. Choose the most concrete one
with the cleanest relationship to the facts.

```text
no    Grants for students, a full guide      -> no what, no how much
yes   300 for anyone under 35, closes 5 Sept

no    This savings account is unreal          -> no number
yes   Advertised at 7%. Here is what actually landed

no    You will regret missing this            -> no subject
yes   50 credit for new signups, in two steps
```

## Rules for body cards

- **One card, one message.** Two messages means two cards.
- One line of title, two or three lines of body. More than that and the image dies.
- Numbers go in the **title or as large type**, not into body text. This is a medium people
  skim.
- Change the image on every photo card. Never run the same photo twice in a row.
- Prefer real screenshots, licensed non-AI stock, and clearly-sourced official images. With
  no image, a text pattern is fine. **Never generate an AI image just to fill space.**
- One AI image maximum across the finished set, and none in the body if the cover is AI. AI
  images have no people as a rule; hands or a back if unavoidable, never a face.
- Every card carries its source and checked-on date at the bottom. Mandatory on any card
  using an official screenshot.

## Choosing a body pattern

| What the reader needs to see | Pattern |
| --- | --- |
| A real scene, and one conclusion | `card--photo` |
| The actual evidence in a notice, app, or product page | `card--official` |
| The original location and the key sentence together | `card--official-zoom` |
| Three to five requirements, documents, or checks | `card--checklist` |
| Two options, with numbers and conditions | `card--compare` |
| A three or four step sequence | `card--steps` |
| One number that deserves the whole card | `card--number` |
| A caveat that would cost real money or access | `card--caution` |
| The gap between a widely-held belief and the confirmed fact | `card--myth` |

Write these class names verbatim in the `plan.md` card table. **Never invent a pattern name
that isn't in the bundle.**

## The last CTA card

Exactly one of the three. Keep your real profile image and account details.

| Purpose | Pattern | Use when |
| --- | --- | --- |
| Say what the account is for | `card--cta-channel` | The default |
| Send a resource for a comment keyword | `card--cta-comment` | Only with a real resource and a way to send it |
| Ask for a reply | `card--cta-reply` | Only if you will actually read and answer |

- One line encouraging a save (`save this for when you apply`)
- One comment keyword — a number or a short word. Only when you have something to send.
- One line on the follow — what this account is, in a sentence
- Sending people to an article? Point at the caption's link. **URLs printed on an image
  aren't tappable.**

Don't include all three CTAs. `card--cta-channel` is the default. Use the comment-resource
variant only when the resource exists, and the reply variant only when you will reply.

## Placing conditions and cautions

- Eligibility and process are what someone needs in order to act. State them neutrally on the
  card they belong to.
- `card--caution` is not a disclaimer card attached to every money topic. Use it only where
  missing the point changes the decision: loss of principal, debt, fees, auto-renewal, long
  lock-in, irreversibility.
- **Never repeat a condition** across cover, body, CTA, and caption. One place is enough.
- Don't promote a minor exception or a clause of the terms into a card of its own. If it
  doesn't change behavior, an official link covers it.

## Cutting cards

When the content is thin, cut in this order. **Never ask the user to shoot more photos.**
Cover, answer, and CTA survive to the end.

1. The summary card. In a 5-8 card set it's almost always a repeat.
2. The dedicated caution card. Delete it unless it's genuinely serious; fold what remains
   into a line on the relevant card.
3. The body card that is all explanation and has no real image behind it.
