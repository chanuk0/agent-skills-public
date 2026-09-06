# Status

**Read this when you aren't certain a value is currently true.** Two axes, handled the same
way.

- **Legal or operational status** — proposals, amendments, new schemes, draft rules. Things
  that aren't in force yet are mixed in with things that are.
- **Round or intake** — a second round, additional intake, or next window that isn't
  confirmed.

One topic can hit both.

---

## 1. Label the status

Fix a checked-on date, then classify each variable value — eligibility, amount, cap, window,
schedule, documents, procedure — one at a time.

| Status | Meaning | Evidence required | Usable? |
| --- | --- | --- | --- |
| `in force` | Working right now | The rule itself, or a live official page | Freely |
| `passed, not yet in effect` | Enacted with a start date | The enactment plus the start date | With the date attached |
| `announced, not final` | A proposal or draft. Still needs approval | The announcement | **Only labeled as a proposal** |
| `under discussion` | Press coverage, review stage | none | Don't use, or say only that it's under discussion |
| `unsupported` | Not in any official document | none | Cut it |

For rounds, read the same table this way: `in force` means the current round is confirmed,
`announced, not final` means the current round is provisional, and a previous round's
confirmed values may be used **only labeled `round 1 basis`**.

## 2. These words force `announced, not final`

If any of these appear in the source's title, table header, or column name, classify
mechanically. Don't reason about it.

> `proposal` `draft` `bill` `amendment` `(proposed)` `pending` `planned` `under review`
> `to be introduced` `effective from` `reform package`

**A label on a column header governs the whole column.** Values in a
`Standard account (proposed)` column are proposals, not current rules — even where the value
looks identical to the current one.

Official documents conventionally underline or bold the parts that change. Useful as a hint,
never as evidence.

## 3. Two sources, minimum

For a topic where rules **change**, one source is not enough.

- **A source that establishes the current rules** — the regulation itself, or the official
  page operating today
- **A source that establishes the change** — the announcement, the proposal, the notice

> **Never establish the current rules from the document announcing the change — not even
> when the current values are printed inside it.**

A proposal table mixes changed and unchanged cells in one column. From that document alone
you can't tell which is which. This isn't a problem you read your way out of; it's a problem
caused by having one source.

Split the queries too. Searching the topic name returns only the announcement.

| Purpose | Example query |
| --- | --- |
| The change | `<program> reform proposal`, `<year> policy package <program>` |
| **The current rules** | `current <program> limit`, `<regulation number>`, the administering body's page |

If you can't find a current-rules source, **don't build the comparison table.** Cover the
proposal, labeled as a proposal, instead. Narrow the scope rather than abandoning the post.

## 4. How to write it

Give the present first, then what changes.

> The cap is 2,000 today. (state the checked-on date)
> A proposal in this year's package would change that.

Split into a two or three column table.

```html
<h2>What's actually changing?</h2>
<p>Checked on 4 August 2026. The proposal below still has to pass.</p>
<table>
  <thead>
    <tr><th>Item</th><th>Current</th><th>Proposed</th></tr>
  </thead>
  <tbody>
    <tr><td>Rate above the cap</td><td>9.9%</td><td>9%</td></tr>
    <tr><td>Minimum holding</td><td>3 years</td><td>3 years (extendable to 5)</td></tr>
  </tbody>
</table>
```

- Link the **current-rules source** in the current column and the **announcement** in the
  proposed column.
- Leave unchanged items out of the table. Only the changes make it readable.
- For rounds, rename the columns `round 1, confirmed` and `round 2, current status`.
- Never just write `check back later`. Say **what** to check, **where**, and **what they can
  prepare now**.

## 5. Never

- **Use a proposed figure as if it were current.** This is the reason this document exists.
- **Put an unconfirmed value in the summary card.** Even labeled.
- **Put an unconfirmed value in the title, meta description, lead image, or promo hook.**
  The sole exception is when the body explicitly promises `proposed` or `round 1 basis` and
  the label sits next to the number.
- **Present an unconfirmed procedure as steps to follow now.** Rename it
  `for reference` or `what you can prepare`.
- **Qualify every sentence.** State the status **once** at the start of the block, label the
  table, and then write confirmed facts as plain statements.

## 6. Summary cards and calls to action

- Only `in force` values go in a summary card.
- If nothing qualifies, make the card this one line:
  `Current status - proposal under review (as of 4 August 2026)`
  That's an exception to prevent an empty card, not a licence to put unconfirmed numbers in it.
- At the unconfirmed stage the CTA is `Check the official announcement`. Never `Apply now`.
- Promo messages carry `in force` facts only. With no usable number, open with
  `Not confirmed yet`.

## 7. Promotion, and breaks in continuity

- When a proposal passes, promote it to `passed, not yet in effect`; once the start date has
  passed, promote it to `in force`. Swap the evidence source at each promotion.
- If the current notice **explicitly states** it continues the previous rules, promote that
  item to `in force`.
- If the structure genuinely changed, treat the old version as historical context only, and
  don't suggest the new one will be similar.
