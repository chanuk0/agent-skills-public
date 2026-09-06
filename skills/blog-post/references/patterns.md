# Patterns

Choose **one primary pattern** before writing, then attach only the supporting modules you
need. The primary pattern decides what the reader does at the end; supporting modules
resolve questions along the way.

## Choosing the primary pattern

| Pattern | Choose when | Reader's final action |
| --- | --- | --- |
| `single-benefit` | One offer, product, or program to understand and decide on | Apply or don't |
| `multi-benefit` | Three or more similar offers to skim and pick from | Pick one, maybe stack |
| `comparison` | The answer is a comparison, a split, a ranking, or a combination | Choose the right option for their case |
| `howto` | A fixed sequence to apply, switch, or check something | Execute the steps |
| `policy-change` | Current rules and proposed changes are tangled together | Judge the impact and respond |
| `explainer` | A phenomenon to understand through data, causes, and counterexamples | Hold a better mental model |

If two apply, choose by what the reader has to **do** after reading. A post about whether to
switch is `comparison` even if it contains steps; a post that walks through applying is
`howto` even if it contains a comparison.

## Common skeleton

1. Call up the reader's situation, feeling, or misconception, then give the core answer.
2. Before the first `<h2>`, place **one** of: a summary list, a conclusion table, or a
   decision card. Whichever fits most naturally.
3. Each major `<h2>` uses whatever structure it needs — list, table, repeated `<h3>` set,
   quote, call to action.
4. Never state the same fact in two different blocks.
5. End at the shortest version that resolves the search intent.
6. Mix question-form headings with label-form headings that preview the answer.

## Supporting modules

Use only what you need, positioned so the primary pattern's flow survives.

These five names are the complete list:

- `headline-number-audit`
- `scenario-decision`
- `now-vs-later`
- `stacked-calculation`
- `counterexample`

Don't report a primary pattern (`howto`, `comparison`) as a supporting module, and don't
coin near-synonyms (`current-vs-proposed`, `situation-branches`) for the names above.

### `headline-number-audit`

When an advertised or reported number creates a false impression.

1. The number everyone is quoting
2. What it precisely is: an actual rate / a blended figure / a maximum / one worked example
3. The conditions under which it holds
4. How it differs from the typical case

### `scenario-decision`

When the answer differs per reader, split into two to four situations. Each is
`quoted situation label -> one-line answer in a centered quote -> the reasoning`.

```html
<h3><mark>1) "I haven't opened an account yet"</mark></h3>
<blockquote class="wp-block-quote has-text-align-center decision-note">
  <p><em>Check the enrollment deadline and your actual contribution plan first.</em></p>
</blockquote>
<p>Whether simply holding an open account earns anything depends on the current rules and
on what you intend to contribute.</p>
```

Don't repeat bolded `Decision`, `Action`, `Situation`, `Reason` labels.

### `now-vs-later`

For anything unconfirmed or on a future round, split `check today` from
`decide once it's confirmed`.

### `stacked-calculation`

When multiple benefits combine, **confirm in an official document that they can be
combined**, then compute
`base amount -> first reduction -> what you actually pay -> later refund -> final cost`.

### `counterexample`

When a market or a product is leaving too clean an impression, attach a failure case or an
unfavorable condition. Follow the counterexample with a decision criterion, not a forecast.

## `single-benefit`

1. Situation, misconception, core benefit
2. Summary list or decision card
3. What's structurally different about it
4. The actual benefit, calculated
5. Why it's possible, or what it costs
6. Who qualifies and who doesn't
7. Steps and the official call to action — link the **official starting point**, then walk
   from that first screen
8. Unfavorable cases and up to three warnings
9. What to do today, what comes next

Add `headline-number-audit` if there's a much-quoted number, `scenario-decision` if the
conclusion splits.

## `multi-benefit`

1. The deadline, the count, or the shared problem
2. Shared requirements, summarized
3. The biggest differentiator, as a conclusion table, first
4. One numbered `<h2>` per item
5. The same `<h3>` set repeated: `benefit -> who -> how to apply -> watch out`
6. An official call to action per item
7. A two or three column comparison table
8. Priority by situation, plus a checklist

Use `stacked-calculation` if they can be combined. **If there's no evidence they combine,
don't combine them.**

## `comparison`

1. The strongest version of the dilemma, or the wrong answer people hold
2. Conclusion table
3. Comparison criteria and calculation assumptions
4. The same subheading set per option
5. `scenario-decision` for who should pick what
6. If there's a switching process, one action at a time
7. Loss, exit, and tax risks
8. Final decision criteria

Give the reader criteria to plug their own numbers into. Not a personalized recommendation.

## `howto`

1. What it costs to get the order wrong, or the deadline
2. Prerequisites, eligibility, current state
3. Numbered `<h2>` or an ordered list: **one action per item**
4. Official call to action — link the official starting point
5. Re-emphasize the step people most often get out of order
6. How to confirm it worked
7. What to check next

Write the walkthrough as the flow of someone who just clicked your link: first screen ->
menu or button -> eligibility check -> sign-in and input -> confirmation. **Keep only the
steps you actually verified.** Where people commonly get stuck, add the cause and the
official way through.

## `policy-change`

1. The real change hiding behind the friendly headline, or the impact on the reader
2. Checked-on date and status: current / proposed / effective date
3. A two or three column table of **only the items that change**
4. What gets better and what gets worse
5. The two to four situations most affected
6. `scenario-decision`
7. `now-vs-later`
8. The confirmation process and when you'll update

**Never establish the current rules from the document announcing the change.** Read
`status.md`. Never build a call to action on an unconfirmed value.

## `explainer`

1. The reader's current feeling and the confirmed situation
2. Pose the comparison question instead of asserting the conclusion
3. Data table with sources and the measurement window
4. Cases where the same cause produced different outcomes
5. `counterexample`
6. What to watch next, and general decision criteria
7. Downside risk, and the date the data was pulled

Don't convert past recovery into a future guarantee. Don't end on specific holdings,
allocations, or timing.

## Report with the output

Put this in front of the body HTML as production metadata. **Not in the body.**

- Primary pattern
- Supporting modules used
- Why this pattern
- Which references you read
