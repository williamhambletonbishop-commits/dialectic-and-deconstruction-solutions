# Visual Blueprint Output · 1.4

This is the mandatory presentation companion to DDS Engine v12.0. Apply it to full Blueprint Mode and Analysis Mode outputs as they are generated. It also governs rendering an existing completed analysis. It changes presentation and verification. The eight phases, evidence protocol, voice, mode, colophon and User Choice gate remain governed by the Engine.

## Design the aids from the reasoning

| Phase | Reader question | Use |
| --- | --- | --- |
| 1 | What is the larger problem and which piece can we change? | A concise diagnosis panel or system map with the umbrella, active driver and entry point. |
| 2 | What keeps it happening? | A labeled reinforcing loop showing cause, response and the route back. Use an upstream-driver table or map when several independent drivers converge. Keep actors, constraints, behaviors and reinforcement visible. |
| 3 | What moves and who absorbs the cost? | In chat, apply the Engine’s Blueprint Mode weights. For WordPress, use paired qualitative Current and Proposed ranges with both poles and explicit plain-language descriptions. Publish exact values only when sourced or measured. Include who benefits, who pays, sacrifice, and the redistributed emotional burden in nearby text or a table. In Analysis Mode, use a qualitative continuum, comparison or relationship map with clear labels and omit invented numeric weights. |
| 4 | Who does what, when, and what happens if a gate fails? | Show the sequence as a timeline or flow. Add a decision tree where an actual decision branches. Name the decision-maker, the trigger, and the consequence. Keep assumptions and feasibility available in labeled sections or accessible disclosure panels. |
| 5 | What would count as readiness, success or harm? | Show scored readiness with numbers and reasons, and use a compact callout for a specific stop condition. Where it adds clarity, map the recurring consequence separately. |
| 6–8 | What does this protect, how much is done, and what do I choose next? | Give the narrative room to read in prose. Show progress only when the completed and remaining component counts are known. Use the Engine’s full User Choice in chat and the reader actions specified below for WordPress. |

Every substantive full blueprint must include at least three topic-specific explanatory aids: a causal aid in Phase 2, a tension aid in Phase 3, and an implementation or audit aid in Phase 4 or 5. Use both a timeline and the readiness score display when the corresponding values exist. Add further aids only where they clarify an otherwise difficult relationship. A cover image, boxes around prose, and section numbers do not meet this requirement.

Choose each aid for a specific question a reader needs to answer. Extract its data from the same blueprint and verify labels, direction, scale, role, dates, units, thresholds and totals against the prose. Clearly distinguish a hypothesis, design target, illustrative placement and measured outcome. Keep citations and qualifications close to the claim. Use visible labels and an accessible text equivalent or caption for relationships that depend on arrangement or color. Preserve the reasoning, implementation details, sources and phase order. Use short headings and navigation to help readers move through long material.

## Read in chat first, take the HTML at the end

For a complete blueprint or full Analysis Mode run, deliver both formats by default. Prepare the analysis once and use the same substantive findings, numbers, assumptions, and sources in both. An explicit single-format request or a narrow follow-up controls what to deliver.

1. **Native chat blueprint.** Put all eight phases directly in the message. Use the editorial opening where appropriate, meaningful section headings, concise prose, and visual aids in the phases where they explain something. Use [Team Workload](https://solvesomething.com/team-workload-rewarding-reliability-and-protecting-the-people-who-provide-it/) as the reference for making the reasoning easy to follow. Show how the pattern reinforces itself, what each side protects, who carries the cost, and how the proposed rule plays out in a real decision. Use Markdown tables for tradeoffs and measures and supported diagrams for loops or branching. If diagrams are unavailable, use a labeled sequence or decision table. Keep depth, source links, readable narrative, and the Engine’s in-chat Phase 8 choices. A cover paragraph, summary, or file card alone does not satisfy the chat deliverable.
2. **HTML handoff.** Put a single clearly labeled download link after Phase 8 as the last item. If file creation is unavailable, end with the complete export in an HTML code fence. When both file and source are explicitly requested, derive both from the same body. Never substitute raw HTML for the readable chat version. A user asking for WordPress-ready HTML still gets both unless they request a single format.

### Choose the HTML destination

- **SolveSomething WordPress.** Follow the publication contract below. Use [Stewardship](https://solvesomething.com/oil-and-gas-well-cleanup-bond-review/) for the eight-visual path and Team Workload for branching decisions. Export semantic HTML using the existing DDS classes and site navigation. The single-post template supplies the public credit. See the Phase 8 reader actions below.
- **Another host or no specified destination.** Produce readable standalone HTML using semantic headings, lists, figures, tables, text labels, and working internal links. Include the Engine attribution once when there is no template credit. Keep the export portable, with no reliance on SolveSomething CSS, remote fonts or scripts. Use the target host’s supported features when it is specified.

## Short DDS Editorial for SolveSomething

Use the voice and reasoning of William Hambleton Bishop's DDS Editorial Production Code v11.6 in this short format. The length and structure here apply to the opening paragraph of a blueprint. Standalone editorials can still use their longer editorial format. Draft this opening after the reasoning is complete, within the same run, and place it above the complete blueprint in the final output.

Use one public-facing paragraph of roughly 100–140 words, in inclusive, grounded prose. Start with the actual human or public conflict and make what each side protects intelligible. Hold the real cost or remaining tension. Then move upstream to the one condition, decision or responsibility that gives the strongest workable point of intervention. Name the proposed response and give one concise reason it fits this specific complexity. Calibrate the conclusion to the evidence and readiness of the blueprint. For analysis without a defensible intervention, name what the analysis makes more accurately navigable.

Keep statistics, citations, technical mechanics, steps and metrics in the full blueprint. The opening is longer than the post excerpt and serves a different purpose. Keep the existing post title, excerpt and Phase 6 synthesis separate. Avoid moralizing, manufactured symmetry, decorative openings, framework jargon and promises of resolution.

In the WordPress output emit the visible label `DDS Editorial` and the one paragraph before `.dds-blueprint`. They can be separate native paragraph blocks followed by the existing blueprint Custom HTML block. Preserve the site's Editorial and Full DDS blueprint reading paths. Do not add a competing `id="editorial"` when the site's post template already supplies it. Verify that readers encounter the opening before Phase 1 and can still jump straight to the full blueprint.

## WordPress publication contract

This section governs any deliverable targeting the SolveSomething Single Posts template, including private tests, fictional cases, and unscheduled drafts. Destination determines markup. Privacy determines whether it may be shared or published. Keep the Engine’s analytical requirements, meaningful numerical data, and eight phase gates. The in-chat colophon and interactive User Choice stay outside the WordPress HTML.

### Opening and navigation

- Use a searchable question followed by the proposed solution or, for an existing solution audit, its main evidence-supported finding. Qualify a mixed or unresolved finding plainly. Start with the short DDS Editorial. In the header, state the problem in a sentence and add a one-line “In plain terms” definition of the key concept. Use the title’s plain terms throughout. Give precise source terminology where it matters and keep uncertainty with the claim it qualifies.
- Near the opening, show one worked example in `figure.dds-worked-example`. Use actual quantities from the analysis where available, or use explicitly hypothetical quantities with visible arithmetic, units, and limits. Use a concrete branch or sequence if amounts would imply unsupported precision. Use a `dds-coverage-bar` only for a real proportional relationship, with visible text for all amounts. An illustrative split is decorative and can use `aria-hidden="true"` with `--coverage`. Link back to the worked example where the mechanism depends on it.
- Use one `dl.dds-tradeoffs` with the terms **Benefit**, **Cost and who carries it**, and **New problem**. Pull the entries from the actual analysis. Carry the same new problem into Phase 5 as a testable risk.
- Keep the existing template’s Editorial, Full blueprint and phase navigation. Use one `details.dds-skim-index` starting closed for all eight visual targets. Use `dds-skim-next` between visuals, with descriptive link text such as “Next visual: Dialectics,” and a separate `dds-phase-return-inline` at the end of each phase for `#dds-reading-phases`. Keep the stable phase and visual IDs.

### Each phase

| Public heading | Plain purpose beside the heading |
| --- | --- |
| Problem framing | Decide what we’re trying to change. |
| Deconstruction | Find a cause we can act on. |
| Dialectics | See what each value protects. |
| Mechanism | Show how action would work. |
| Readiness and audit | Test what the system can carry. |
| Narrative synthesis | Follow the change through someone’s day. |
| Component status | See what’s done and what is still open. |
| Reader choices | Keep, revise, or redirect the proposal. |

Emit the same phase names in the headings and links. Render the purpose as `p.dds-phase-purpose`. Use a small `dds-method-kicker` for the method term, followed by a case-specific heading that states what the section says. Use sentence case and plain hyphens in authored text. Figures and tables may stay wide. Use the shared left-aligned serif treatment for the editorial, Phase 6 and the Holding both statements.

Every phase begins with a self-contained `figure.dds-fig.dds-phase-summary` with ID `phase-N-visual` and a descriptive visible heading. Its summary alone should advance the argument. Use `dds-summary-label`, `dds-summary-title`, and `dds-summary-points` as appropriate. Each figure needs visible text for the relationship it conveys. Put a striking sourced number in a `dds-stat` callout only with its date, population and limits nearby.

Phase 1 marks the selected driver in `dds-progress`. Phase 7 uses the same number and order of components and distinguishes what has been designed from what has been tested or implemented. Use the actual count, including five segments when there are five components. Phase 2 uses one canonical loop, with the same nodes and order wherever it is discussed. Explain the return and where it can be interrupted. Avoid repeated announcements from decorative numerals.

Phase 3 uses `dds-stew-dialectics`, `stew-grid`, `stew-card`, `stew-primary`, and `stew-track`. Show Current and Proposed positions for the two primary tensions and all five supporting tensions with case-specific reasons. State when Current is a hypothesis. Put the qualitative key above the tracks. Describe the direction and relative degree of the shifts in words. Use `--pos` only to place a decorative marker. Publish exact numbers on the dial only if they represent measured or sourced data and are labeled accordingly. Explain that the essay develops the two main tensions and call the both-value conclusion **Holding both**.

Phase 4 uses branching when the actual mechanism branches and a sequence when order matters. State who decides, what triggers action, and what happens under uncertainty. Phase 5 preserves provisional readiness scores where required, with an explicit key and a plain question for each dimension. Distinguish evaluation targets from observed results. For a proposed solution give the harm signal and stop condition when a live test is warranted. For an existing solution audit show the recorded outcome, the main limit on attribution, and separate judgments for continued use and reuse. When the judgment rules out a trial, show the reason and safe next inquiry instead of an implementation visual. Describe the human capacities the proposal actually affects and how. Phase 6 keeps the complete narrative as readable prose under `dds-narrative`.

Phase 8 contains one `ul.dds-reader-actions` with four actual links:
1. A verified open component or `https://solvesomething.com/the-code-and-the-dds-custom-gpt/`.
2. `https://solvesomething.com/worksheets/`.
3. `https://solvesomething.com/blueprints/` or a specific relevant published blueprint.
4. `https://solvesomething.com/contact/`.

Keep one `p.dds-editorial-note` with accurate AI provenance. Label fictional inputs as fictional and give a source-check date only for a check that occurred. Omit the body colophon for the Single Posts template, including Phase 6 and Phase 8. The template supplies the public credit and sharing surface. Include the full Engine credit only in a genuinely standalone export without a template credit. Never put the A–E menu, “How would you like to proceed?”, “reply here,” or local substitutes for the worksheets or contact page in the WordPress body.

### Required WordPress read-back

Check the exact HTML file or code block the user receives. If supplying both, use the same body for both. Fix the export before delivery if any check fails.

- Eight ordered phase sections with unique IDs, eight corresponding visual IDs, seven separately labeled next-phase links, and eight returns to the theme’s phase menu.
- One `dds-reader-actions` list with the four real destinations. One `dds-editorial-note`. Zero in-body colophons, chat-only decision menus, or private reply instructions.
- The opening worked example, tradeoffs, substantive reasoning, sources, and caveats are intact.

### Before delivery

Check the eight phase targets and return links, the full narrative and source links, all values against the original analysis, and whether the visuals alone tell the full story. Check desktop, tablet, and phone layouts at 1440, 768, and 390 CSS px when editor access is authorized. Verify headings land clear of the floating header, tables retain their labels, and the public preview has one credit.

## SolveSomething HTML patterns

Wrap the body in `<div class="dds-blueprint">…</div>`. Begin with `<header class="dds-bp-head">`, a `dds-kicker`, a factual problem statement, a visible type label matching the Engine header, and optionally a `dds-meta` definition list for domain, entry point, readiness disposition and known component status.

Use eight `<section class="dds-phase" id="phase-N" aria-labelledby="phase-N-title">` sections with descriptive H2s. Example:

```html
<h2 class="dds-phase-title" id="phase-2-title"><span class="dds-phase-no">Phase 2:</span> Deconstruction</h2>
```

Preserve the actual heading text and conventional phase numbering so the site's automatic jump menu can recognize it. Use `dds-h` on H3 headings. Use `dds-panel` for a structural diagnosis, `dds-note` for the bounded scope, `dds-holds` for the position, and `dds-narrative` around the narrative. For an editorial or narrative anchor, rely on the site’s reader navigation when it already supplies one.

### Mechanism and audit patterns

- Loop: `<figure class="dds-fig" role="group" aria-label="…"><ol class="dds-loop" style="--n:4"><li>…</li>…</ol><p class="dds-loop-return" style="--n:4">Return to the starting condition and explain why.</p><figcaption>…</figcaption></figure>`. Set the count to the actual number of nodes.
- System map: in a `dds-fig`, add a `dds-system` containing a `dds-system-col` of upstream drivers, a `dds-system-core` for the entry point and a `dds-system-col` of results. Give each column a `dds-label`.
- Dialectical ranges: in WordPress use `<span class="stew-track" aria-hidden="true" style="--pos:73%"><i></i></span>` plus visible copy describing the direction and degree. `73%` positions an illustrative marker. It is not a published relative weighting. In chat, preserve the Engine format.
- Decision tree: inside a `dds-fig`, use nested `ul.dds-tree` and ordinary nested lists. Label the question `dds-node dds-node--q`, each terminal action `dds-node dds-node--end` and each branch `dds-branch`.
- Timeline: `<ol class="dds-timeline"><li><span class="dds-time">…</span><h4>…</h4><p>…</p></li>…</ol>`. Use the actual timing from the mechanism.
- Readiness: inside `dds-scores`, use `<div class="dds-score" style="--v:6"><span class="dds-score-name">…</span><span class="dds-score-track" role="img" aria-label="6 out of 10"><i></i></span><span class="dds-score-num">6<small>/10</small></span><p class="dds-score-note">…</p></div>`. Use the actual score and preserve the reason. Use `dds-kill` for the stop condition, with the measurable trigger and responsible actor in text.
- Exact comparisons: use `<div class="dds-table-wrap" role="region" aria-label="…" tabindex="0"><table class="dds-table is-stack">…</table></div>`. Include captions, column headers, and `data-label` on body cells so comparisons remain legible on a narrow screen. Use `dds-details` with a meaningful summary when grouping supporting detail. Preserve all of that detail.
- Component progress: use an `ol.dds-progress` with an `aria-label` stating the completed and total count. Use `is-done` on each completed item's `li`. Keep the names of remaining components in visible text.

## Completion check

Before completing a default dual-format run, verify all eight phases are readable in chat before the HTML handoff. Then verify the HTML has the eight phases in order, visuals with readable labels, consistent numbers and substantive conclusions, preserved source links, and the credit and reader choice appropriate to its destination. For authorized WordPress draft work, save as Draft, reopen the editor to confirm the markup was retained, and inspect the front-end preview at ordinary and narrow widths to confirm the visuals render, navigation reaches the right sections and nothing clips or becomes unreadable. Fix any lost visual in the body or preview before claiming completion. Saving or testing an output does not authorize publishing, scheduling, emailing or social sharing.


