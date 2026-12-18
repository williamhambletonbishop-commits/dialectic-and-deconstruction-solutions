# Assembling a blueprint page

How to turn a finished blueprint body into a file. The plugin ships no scripts: assemble the file with the session's own file tools.

## Standalone styled page (default)

Write one HTML file with this structure. Replace each capitalised placeholder.

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>POST TITLE</title>
<style>
CONTENTS OF THE FENCED BLOCK IN references/page-stylesheet.md, UNCHANGED
</style>
</head>
<body>
<div class="wp-site-blocks"><main class="post-page dds-page">
<p class="dds-page-kicker">Dialectic and Deconstruction Solutions (DDS) blueprint</p>
<h1 class="dds-page-title">POST TITLE</h1>
<p class="dds-page-editorial"><strong>DDS Editorial</strong>THE ONE EDITORIAL PARAGRAPH</p>
<nav class="dds-page-nav" id="dds-reading-phases" aria-label="Phases"><a href="#phase-1">1. Problem framing</a><a href="#phase-2">2. Deconstruction</a><a href="#phase-3">3. Dialectics</a><a href="#phase-4">4. Mechanism</a><a href="#phase-5">5. Readiness and audit</a><a href="#phase-6">6. Narrative synthesis</a><a href="#phase-7">7. Component status</a><a href="#phase-8">8. Reader choices</a></nav>
<div class="wp-block-post-content entry-content">
THE FILLED BODY FROM references/body-template.md
</div>
<p class="dds-page-colophon">This blueprint was produced with Dialectic and Deconstruction Solutions (DDS), a method created by William Hambleton Bishop. The method, the book, and a library of published blueprints are free at <a href="https://solvesomething.com/">SolveSomething.com</a>.</p>
</main></div>
</body>
</html>
```

In the standalone page, write every site-relative link in the body as a full address: a link that begins with a slash becomes the same path on https://solvesomething.com.

Copy the stylesheet by file operation. Do not retype it and do not shorten it.

## SolveSomething WordPress fragment

Write one text file holding, in this order:

1. Two paragraphs: the label `DDS Editorial` in bold, then the editorial paragraph.
2. A `<style>` element holding only the part of the stylesheet between the comments `SUMMARY-BOX-START` and `SUMMARY-BOX-END`.
3. The filled body.

No colophon, no title, no phase menu: the site template supplies them. Keep site-relative links as they are.

## Checks before delivery

Read the finished body and confirm each point. Fix the body and reassemble if any fails.

- Eight `section.dds-phase` elements with ids `phase-1` to `phase-8`, in order, and no duplicate ids anywhere.
- Eight `figure.dds-phase-summary` elements with ids `phase-1-visual` to `phase-8-visual`, in order.
- Seven `a.dds-skim-next` links, one in each of phases 1 to 7, each pointing to the next phase's visual id and naming that phase.
- Eight `a.dds-phase-return-inline` links, one per phase, each pointing to `#dds-reading-phases`.
- One `ul.dds-reader-actions` inside phase 8 with exactly four links: run DDS, `/worksheets/`, blueprints, `/contact/`.
- One `p.dds-editorial-note` that states an AI system helped generate the blueprint, and labels fictional inputs as fictional when there are any.
- Inside the body: no colophon, no A-E menu, no "How would you like to proceed", no instruction to reply in chat.
- Every tag is closed.

State plainly in the reply that these are structural checks and that the rendered layout was not viewed, unless it was.
