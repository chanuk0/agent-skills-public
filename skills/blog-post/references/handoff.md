# Handoff Prompt

When the post will be pasted into a CMS editor by a browser agent, hand it **this template,
filled in.** Replace only the bracketed slots. Don't delete or summarize the completion
conditions or the execution order.

**Don't write this prompt freehand.** Compose it fresh each time and instructions go missing;
missing instructions become publishing accidents. That's the whole reason it's a template.

Put everything the agent needs in one code block so the user doesn't have to assemble
messages.

```text
Write the following post in the CMS editor that is currently open.

Completion conditions:
- Do not publish. Save as a draft. Publish only if the user explicitly asks.
- Saving as a draft defers publication only. Do not change search visibility settings.
  Leave the robots meta on Index. Do not tick No Index, No Follow, or No Archive.
  If any of them is already ticked, untick it and report that you did.
- Set the slug to the value given below. A non-ASCII title must not become the URL.
- Reach at least [TARGET] on the SEO score, measured in the editor. Save and re-check until
  it does.
- When raising the score, do not edit body sentences. Use only the title, meta, and slug
  fields, the links, and image alt text. Do not stuff keywords into the body or pad the
  length. If you cannot reach the target, report exactly which items are blocking.
- If you adjust the title, every keyword listed under `keywords bundled into the title` must
  still be present. Do not reorder the words inside the bundle before the comma, and do not
  delete the tail after the comma.
- The title field emits the H1. Do not put an H1 in the body HTML.
- Do not build a manual table of contents. The site generates one.
- Do not finish before the lead image is actually set.
- Upload exactly the lead image file specified below. Do not create a new one in the editor.
  If no file is specified below, do not create one -- report that it is missing.
- Do not put people, faces, bodies, hands, silhouettes, crowds, or avatars in any image you
  create. Use objects, documents, UI, diagrams, icons, or typography.
- Do not guess at facts, URLs, or whether an image was inserted. Report what you observed.

SEO fields:
- Title: [TITLE]
- Keywords bundled into the title: [KEYWORD 1] / [KEYWORD 2] / [KEYWORD 3]
- Focus keyword: [PRIMARY KEYWORD]
- Meta description: [META]
- Slug: [lowercase-ascii-hyphenated-slug]

<ARTICLE_HTML>
[body HTML -- do not nest another markdown fence inside]
</ARTICLE_HTML>

Links and images:
- Lead image file: [absolute path to <slug>-featured.png]
- Lead image alt: [ALT], attribution: [SOURCE]
- This file is already built to the 1920x1080 spec. Upload it as is. Do not resize it or
  regenerate it in the editor.
- In-body images: [position, file or source, alt]
- Links: [real URLs, internal link positions]

Steps:
1. Put the title in the title field and the H1-free body HTML in the body field.
2. Enter the focus keyword and the meta description in the SEO fields.
3. Open the URL or permalink field in the sidebar and set the slug to the value above.
   After saving, if the address still contains percent-encoded characters, it did not take --
   do it again.
4. Insert the links and in-body images in their positions and save the alt text.
5. Upload and set the lead image.
6. Save as a draft, then read the SEO score and the failing items.
7. Open the advanced SEO tab and confirm with your own eyes that robots meta is Index.
8. Re-save and re-check until the target is met, respecting the completion conditions above.
9. Report the final measured score, the save state, the final slug exactly as it appears in
   the address, the robots meta state, whether the lead image is set, how many in-body images
   there are, the links you entered, the remaining warnings, and anything blocked.
```

## Before you hand it over

Run the checker against the prompt itself, not just the body:

```bash
python scripts/check_post.py <html> --pattern <pattern> --title "<title>" \
  --keywords "<keywords>" --slug "<slug>" --featured <image> --handoff <prompt file>
```

The checker looks for the completion conditions that go missing most often, and for
index-blocking language that must never appear in a handoff prompt.
