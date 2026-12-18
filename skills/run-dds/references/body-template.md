# DDS blueprint body template

The structure of an exported blueprint body. Copy the fenced block and replace every `[...]` with content from the actual analysis.

- Keep every class name, id and href exactly as written. The stylesheet depends on them.
- Keep eight phase sections, eight `phase-N-visual` figures, seven "Next visual" links and eight "Back to phase index" links.
- Each phase figure may hold whichever aid fits that phase: `dds-summary-points`, `dds-loop` (set `--n` to the number of nodes), `dds-tree`, `dds-progress` (one list item per component, `is-done` on completed ones), or the dialectics grid.
- In the dialectics grid, `--pos` places a marker from 0% (left pole) to 100% (right pole). Describe the move in words as well.
- In `dds-score`, `--v` is the score out of 10.
- Repeat or remove list items, table rows, steps, cards and details blocks as the case needs.
- Use `dds-coverage-bar` only for a real proportion; otherwise delete it.
- Phase 8 keeps exactly four reader-action links in this order: run DDS, worksheets, blueprints, contact.

```html
<div class="dds-blueprint">
<header class="dds-bp-head">
<p class="dds-kicker">[...]</p>
<p class="dds-problem"><strong class="dds-field">Problem:</strong> [...]</p>
<p><strong>Type:</strong> [...]</p>
<p><strong>In plain terms.</strong> [...]</p>
<dl class="dds-meta">
<div><dt>Domain</dt><dd>[...]</dd></div>
<div><dt>Entry point</dt><dd>[...]</dd></div>
<div><dt>Readiness</dt><dd>[...]</dd></div>
<div><dt>Component status</dt><dd>[...]</dd></div>
</dl>
</header>

<figure class="dds-worked-example" id="worked-example"><strong>[...]</strong>
<p>[...]</p>
<div class="dds-coverage-bar" aria-hidden="true" style="--coverage:40%"><span></span></div>
<p><strong>[...]</strong> [...] &middot; <strong>[...]</strong> [...]</p>
<figcaption>[...]</figcaption></figure>

<dl class="dds-tradeoffs">
<div><dt><strong>Benefit</strong></dt><dd>[...]</dd></div>
<div><dt><strong>Cost and who carries it</strong></dt><dd>[...]</dd></div>
<div><dt><strong>New problem</strong></dt><dd>[...]</dd></div>
</dl>

<details class="dds-skim-index"><summary>At a glance &middot; phase links</summary><ol>
<li><a href="#phase-1-visual">Problem framing</a></li><li><a href="#phase-2-visual">Deconstruction</a></li><li><a href="#phase-3-visual">Dialectics</a></li><li><a href="#phase-4-visual">Mechanism</a></li><li><a href="#phase-5-visual">Readiness and audit</a></li><li><a href="#phase-6-visual">Narrative synthesis</a></li><li><a href="#phase-7-visual">Component status</a></li><li><a href="#phase-8-visual">Reader choices</a></li></ol></details>

<section class="dds-phase" id="phase-1" aria-labelledby="phase-1-title">
<h2 class="dds-phase-title" id="phase-1-title"><span class="dds-phase-no">Phase 1:</span> Problem framing</h2>
<p class="dds-phase-purpose">Decide what we're trying to change.</p>
<figure id="phase-1-visual" class="dds-fig dds-phase-summary" aria-label="[describe this figure or region]">
<p class="dds-summary-label">Phase 1 at a glance</p>
<h3 class="dds-summary-title">[...]</h3>
<ul class="dds-summary-points">
<li><strong>[...]</strong>[...]</li>
<li><strong>[...]</strong>[...]</li>
<li class="is-focus"><strong>[...]</strong>[...]</li>
</ul>
<ol class="dds-progress" role="img" aria-label="[describe this figure or region]"><li class="is-done"></li><li></li><li></li><li></li><li></li></ol>
</figure>
<a class="dds-skim-next" href="#phase-2-visual">Next visual: Deconstruction &rarr;</a>
<h3 class="dds-h"><span class="dds-method-kicker" aria-hidden="true">Umbrella problem</span>[...]</h3>
<p>[...]</p>
<h3 class="dds-h"><span class="dds-method-kicker" aria-hidden="true">Multiple drivers</span>[...]</h3>
<ul class="dds-list">
<li>[...]</li>
<li>[...]</li>
<li>[...]</li>
<li>[...]</li>
<li>[...]</li>
</ul>
<aside class="dds-note"><p>[...]</p></aside>
<a class="dds-phase-return-inline" href="#dds-reading-phases">Back to phase index &uarr;</a>
</section>

<section class="dds-phase" id="phase-2" aria-labelledby="phase-2-title">
<h2 class="dds-phase-title" id="phase-2-title"><span class="dds-phase-no">Phase 2:</span> Deconstruction</h2>
<p class="dds-phase-purpose">Find a cause we can act on.</p>
<figure id="phase-2-visual" class="dds-fig dds-phase-summary" aria-label="[describe this figure or region]">
<p class="dds-summary-label">Phase 2 at a glance</p>
<h3 class="dds-summary-title">[...]</h3>
<ol class="dds-loop" style="--n:4">
<li><strong>[...]</strong><br>[...]</li>
<li><strong>[...]</strong><br>[...]</li>
<li><strong>[...]</strong><br>[...]</li>
<li><strong>[...]</strong><br>[...]</li>
</ol>
<p class="dds-loop-return" style="--n:4">[...]</p>
<figcaption>[...]</figcaption>
</figure>
<a class="dds-skim-next" href="#phase-3-visual">Next visual: Dialectics &rarr;</a>
<figure class="dds-stat"><strong>[...]</strong>
<p>[...] <a href="https://www.mississippifreepress.org/?p=332608">[...]</a>[...]</p></figure>
<h3 class="dds-h"><span class="dds-method-kicker" aria-hidden="true">Surface symptom</span>[...]</h3>
<p>[...]</p>
<h3 class="dds-h"><span class="dds-method-kicker" aria-hidden="true">False start</span>[...]</h3>
<p>[...]</p>
<h3 class="dds-h"><span class="dds-method-kicker" aria-hidden="true">Compassionate reality</span>[...]</h3>
<p>[...]</p>
<h3 class="dds-h"><span class="dds-method-kicker" aria-hidden="true">Upstream drivers</span>[...]</h3>
<ul class="dds-list">
<li><strong>[...]</strong>
<ul><li>[...]</li><li>[...]</li><li>[...]</li><li>[...]</li></ul></li>
<li><strong>[...]</strong>
<ul><li>[...]</li><li>[...]</li><li>[...]</li><li>[...]</li></ul></li>
<li><strong>[...]</strong>
<ul><li>[...]</li><li>[...]</li><li>[...]</li><li>[...]</li></ul></li>
</ul>
<h3 class="dds-h"><span class="dds-method-kicker" aria-hidden="true">Entry point</span>[...]</h3>
<p>[...]</p>
<a class="dds-phase-return-inline" href="#dds-reading-phases">Back to phase index &uarr;</a>
</section>

<section class="dds-phase" id="phase-3" aria-labelledby="phase-3-title">
<h2 class="dds-phase-title" id="phase-3-title"><span class="dds-phase-no">Phase 3:</span> Dialectics</h2>
<p class="dds-phase-purpose">See what each value protects.</p>
<figure id="phase-3-visual" class="dds-fig dds-phase-summary dds-stew-dialectics" aria-labelledby="stew-dialectics-title">
<p class="stew-kicker">Phase 3 at a glance</p>
<h3 class="stew-chart-title" id="stew-dialectics-title">[...]</h3>
<p class="stew-chart-intro">[...]</p>
<div class="stew-grid">
<div class="stew-card stew-primary"><h4>Individual &harr; Collective</h4><div class="stew-poles"><span>Individual</span><span>Collective</span></div>
<div class="stew-row"><p><strong>Current</strong> &middot; [...]</p><span class="stew-track stew-before" style="--pos:30%" aria-hidden="true"><i></i></span></div>
<div class="stew-row"><p><strong>Proposed</strong> &middot; [...]</p><span class="stew-track" style="--pos:66%" aria-hidden="true"><i></i></span></div>
<p class="stew-why">[...]</p></div>
<div class="stew-card stew-primary"><h4>Efficiency &harr; Humanity</h4><div class="stew-poles"><span>Efficiency</span><span>Humanity</span></div>
<div class="stew-row"><p><strong>Current</strong> &middot; [...]</p><span class="stew-track stew-before" style="--pos:25%" aria-hidden="true"><i></i></span></div>
<div class="stew-row"><p><strong>Proposed</strong> &middot; [...]</p><span class="stew-track" style="--pos:55%" aria-hidden="true"><i></i></span></div>
<p class="stew-why">[...]</p></div>
</div>
<h4 class="stew-subtitle">Five supporting tensions</h4>
<div class="stew-grid">
<div class="stew-card"><h4>[...]</h4><span class="stew-track" style="--pos:60%" aria-hidden="true"><i></i></span><p class="stew-why"><strong>[...]</strong> [...]</p><p class="stew-why"><strong>[...]</strong> [...]</p></div>
<div class="stew-card"><h4>[...]</h4><span class="stew-track" style="--pos:34%" aria-hidden="true"><i></i></span><p class="stew-why"><strong>[...]</strong> [...]</p><p class="stew-why"><strong>[...]</strong> [...]</p></div>
<div class="stew-card"><h4>[...]</h4><span class="stew-track" style="--pos:58%" aria-hidden="true"><i></i></span><p class="stew-why"><strong>[...]</strong> [...]</p><p class="stew-why"><strong>[...]</strong> [...]</p></div>
<div class="stew-card"><h4>[...]</h4><span class="stew-track" style="--pos:62%" aria-hidden="true"><i></i></span><p class="stew-why"><strong>[...]</strong> [...]</p><p class="stew-why"><strong>[...]</strong> [...]</p></div>
<div class="stew-card"><h4>[...]</h4><span class="stew-track" style="--pos:45%" aria-hidden="true"><i></i></span><p class="stew-why"><strong>[...]</strong> [...]</p><p class="stew-why"><strong>[...]</strong> [...]</p></div>
</div>
</figure>
<a class="dds-skim-next" href="#phase-4-visual">Next visual: Mechanism &rarr;</a>
<div class="dds-table-wrap" role="region" aria-label="[describe this figure or region]" tabindex="0"><table class="dds-table is-stack"><caption>Who benefits and who carries the cost</caption>
<thead><tr><th>Question</th><th>Answer</th></tr></thead><tbody>
<tr><td data-label="Question">[...]</td><td data-label="Answer">[...]</td></tr>
<tr><td data-label="Question">[...]</td><td data-label="Answer">[...]</td></tr>
<tr><td data-label="Question">[...]</td><td data-label="Answer">[...]</td></tr>
<tr><td data-label="Question">[...]</td><td data-label="Answer">[...]</td></tr>
</tbody></table></div>
<h3 class="dds-h">Individual &harr; Collective</h3>
<p>[...]</p>
<p>[...]</p>
<div class="dds-holds"><strong>Holding both</strong><p>[...]</p></div>
<h3 class="dds-h">Efficiency &harr; Humanity</h3>
<p>[...]</p>
<p>[...]</p>
<div class="dds-holds"><strong>Holding both</strong><p>[...]</p></div>
<h3 class="dds-h">[...]</h3>
<p>[...]</p>
<a class="dds-phase-return-inline" href="#dds-reading-phases">Back to phase index &uarr;</a>
</section>

<section class="dds-phase" id="phase-4" aria-labelledby="phase-4-title">
<h2 class="dds-phase-title" id="phase-4-title"><span class="dds-phase-no">Phase 4:</span> Mechanism</h2>
<p class="dds-phase-purpose">Show how action would work.</p>
<figure id="phase-4-visual" class="dds-fig dds-phase-summary" aria-label="[describe this figure or region]">
<p class="dds-summary-label">Phase 4 at a glance</p>
<h3 class="dds-summary-title">[...]</h3>
<ul class="dds-tree">
<li><span class="dds-node dds-node--q">[...]</span>
<ul>
<li><span class="dds-branch">No</span> <span class="dds-node dds-node--end">[...]</span></li>
<li><span class="dds-branch">Yes</span> <span class="dds-node dds-node--q">[...]</span>
<ul>
<li><span class="dds-branch">Yes</span> <span class="dds-node dds-node--end">[...]</span></li>
<li><span class="dds-branch">No or unsure</span> <span class="dds-node dds-node--end">[...]</span></li>
</ul></li>
</ul></li>
</ul>
<figcaption>[...]</figcaption>
</figure>
<a class="dds-skim-next" href="#phase-5-visual">Next visual: Readiness and audit &rarr;</a>
<p><strong>[...]</strong> [...] <strong>[...]</strong> [...]</p>
<h3 class="dds-h"><span class="dds-method-kicker" aria-hidden="true">Action steps</span>[...]</h3>
<p><strong>[...]</strong> [...]</p>
<p><em>[...]</em></p>
<p><strong>[...]</strong> [...]</p>
<p><em>[...]</em></p>
<p><strong>[...]</strong> [...]</p>
<p><em>[...]</em></p>
<p><strong>[...]</strong> [...]</p>
<p><em>[...]</em></p>
<h3 class="dds-h"><span class="dds-method-kicker" aria-hidden="true">Leadership</span>[...]</h3>
<p><strong>[...]</strong> [...] <strong>[...]</strong> [...]</p>
<ol class="dds-timeline">
<li><span class="dds-time">Months 0-2</span><h4>[...]</h4><p>[...]</p></li>
<li><span class="dds-time">Months 3-6</span><h4>[...]</h4><p>[...]</p></li>
<li><span class="dds-time">Month 9</span><h4>[...]</h4><p>[...]</p></li>
</ol>
<details class="dds-details"><summary>Cost analysis</summary>
<p><strong>[...]</strong> [...]</p>
<p><strong>[...]</strong> [...]</p>
<p><strong>[...]</strong> [...]</p></details>
<details class="dds-details"><summary>Key assumptions</summary><ul class="dds-list">
<li>[...]</li>
<li>[...]</li>
<li>[...]</li>
<li>[...]</li>
</ul></details>
<h3 class="dds-h"><span class="dds-method-kicker" aria-hidden="true">Evidence</span>[...]</h3>
<p><strong>[...]</strong> [...]</p>
<p><strong>[...]</strong> [...]</p>
<p><strong>[...]</strong> [...]<a href="https://mississippifirst.org/?p=11020">[...]</a>[...]<a href="https://www.chalkbeat.org/colorado/2021/7/30/22601955/6-takeaways-from-a-1-5-million-evaluation-of-colorados-reading-law">[...]</a>[...]</p>
<h3 class="dds-h"><span class="dds-method-kicker" aria-hidden="true">Emotional consequence</span>[...]</h3>
<p><strong>[...]</strong> [...]</p>
<p><strong>[...]</strong> [...]</p>
<div class="dds-table-wrap" role="region" aria-label="[describe this figure or region]" tabindex="0"><table class="dds-table is-stack"><caption>Feasibility check</caption>
<thead><tr><th>Question</th><th>Answer</th></tr></thead><tbody>
<tr><td data-label="Question">[...]</td><td data-label="Answer">[...]</td></tr>
<tr><td data-label="Question">[...]</td><td data-label="Answer">[...]</td></tr>
<tr><td data-label="Question">[...]</td><td data-label="Answer">[...]</td></tr>
<tr><td data-label="Question">[...]</td><td data-label="Answer">[...]</td></tr>
<tr><td data-label="Question">[...]</td><td data-label="Answer">[...]</td></tr>
<tr><td data-label="Question">[...]</td><td data-label="Answer">[...]</td></tr>
<tr><td data-label="Question">[...]</td><td data-label="Answer">[...]</td></tr>
</tbody></table></div>
<a class="dds-phase-return-inline" href="#dds-reading-phases">Back to phase index &uarr;</a>
</section>

<section class="dds-phase" id="phase-5" aria-labelledby="phase-5-title">
<h2 class="dds-phase-title" id="phase-5-title"><span class="dds-phase-no">Phase 5:</span> Readiness and audit</h2>
<p class="dds-phase-purpose">Test what the system can carry.</p>
<figure id="phase-5-visual" class="dds-fig dds-phase-summary" aria-label="[describe this figure or region]">
<p class="dds-summary-label">Phase 5 at a glance</p>
<h3 class="dds-summary-title">[...]</h3>
<ul class="dds-summary-points">
<li><strong>[...]</strong>[...]</li>
<li><strong>[...]</strong>[...]</li>
<li class="is-focus"><strong>[...]</strong>[...]</li>
</ul>
<figcaption>[...]</figcaption>
</figure>
<a class="dds-skim-next" href="#phase-6-visual">Next visual: Narrative synthesis &rarr;</a>
<p>[...]</p>
<div class="dds-scores">
<div class="dds-score" style="--v:6"><span class="dds-score-name">Are people ready for it?</span><span class="dds-score-track" role="img" aria-label="[describe this figure or region]"><i></i></span><span class="dds-score-num">[...]<small>/10</small></span><p class="dds-score-note">[...]</p></div>
<div class="dds-score" style="--v:6"><span class="dds-score-name">Do the institutions line up?</span><span class="dds-score-track" role="img" aria-label="[describe this figure or region]"><i></i></span><span class="dds-score-num">[...]<small>/10</small></span><p class="dds-score-note">[...]</p></div>
<div class="dds-score" style="--v:5"><span class="dds-score-name">Can it be staffed and paid for?</span><span class="dds-score-track" role="img" aria-label="[describe this figure or region]"><i></i></span><span class="dds-score-num">[...]<small>/10</small></span><p class="dds-score-note">[...]</p></div>
<div class="dds-score" style="--v:7"><span class="dds-score-name">Does it fit what people value?</span><span class="dds-score-track" role="img" aria-label="[describe this figure or region]"><i></i></span><span class="dds-score-num">[...]<small>/10</small></span><p class="dds-score-note">[...]</p></div>
</div>
<p><strong>[...]</strong> [...]</p>
<h3 class="dds-h"><span class="dds-method-kicker" aria-hidden="true">Fractal audit</span>[...]</h3>
<p>[...]</p>
<p><strong>[...]</strong> [...]</p>
<aside class="dds-kill"><h3 class="dds-h"><span class="dds-method-kicker" aria-hidden="true">Kill switch</span>[...]</h3>
<p>[...]</p></aside>
<h3 class="dds-h"><span class="dds-method-kicker" aria-hidden="true">Capacity impact</span>[...]</h3>
<p>[...]</p>
<a class="dds-phase-return-inline" href="#dds-reading-phases">Back to phase index &uarr;</a>
</section>

<section class="dds-phase" id="phase-6" aria-labelledby="phase-6-title">
<h2 class="dds-phase-title" id="phase-6-title"><span class="dds-phase-no">Phase 6:</span> Narrative synthesis</h2>
<p class="dds-phase-purpose">Follow the change through someone's day.</p>
<figure id="phase-6-visual" class="dds-fig dds-phase-summary" aria-label="[describe this figure or region]">
<p class="dds-summary-label">Phase 6 at a glance</p>
<h3 class="dds-summary-title">[...]</h3>
<ul class="dds-summary-points">
<li><strong>[...]</strong>[...]</li>
<li><strong>[...]</strong>[...]</li>
<li class="is-focus"><strong>[...]</strong>[...]</li>
</ul>
</figure>
<a class="dds-skim-next" href="#phase-7-visual">Next visual: Component status &rarr;</a>
<div class="dds-narrative">
<p>[...]</p>
<p>[...]</p>
<p>[...]</p>
<p>[...]</p>
<p>[...]</p>
</div>
<a class="dds-phase-return-inline" href="#dds-reading-phases">Back to phase index &uarr;</a>
</section>

<section class="dds-phase" id="phase-7" aria-labelledby="phase-7-title">
<h2 class="dds-phase-title" id="phase-7-title"><span class="dds-phase-no">Phase 7:</span> Component status</h2>
<p class="dds-phase-purpose">See what's done and what is still open.</p>
<figure id="phase-7-visual" class="dds-fig dds-phase-summary" aria-label="[describe this figure or region]">
<p class="dds-summary-label">Phase 7 at a glance</p>
<h3 class="dds-summary-title">[...]</h3>
<ol class="dds-progress" role="img" aria-label="[describe this figure or region]"><li class="is-done"></li><li></li><li></li><li></li><li></li></ol>
<ul class="dds-list">
<li><strong>[...]</strong> <a href="#phase-4">[...]</a></li>
<li><strong>[...]</strong> [...]</li>
<li><strong>[...]</strong> [...]</li>
<li><strong>[...]</strong> [...]</li>
<li><strong>[...]</strong> [...]</li>
</ul>
</figure>
<a class="dds-skim-next" href="#phase-8-visual">Next visual: Reader choices &rarr;</a>
<p>[...]</p>
<a class="dds-phase-return-inline" href="#dds-reading-phases">Back to phase index &uarr;</a>
</section>

<section class="dds-phase" id="phase-8" aria-labelledby="phase-8-title">
<h2 class="dds-phase-title" id="phase-8-title"><span class="dds-phase-no">Phase 8:</span> Reader choices</h2>
<p class="dds-phase-purpose">Keep, revise, or redirect the proposal.</p>
<figure id="phase-8-visual" class="dds-fig dds-phase-summary" aria-label="[describe this figure or region]">
<p class="dds-summary-label">Phase 8 at a glance</p>
<h3 class="dds-summary-title">[...]</h3>
<ul class="dds-reader-actions">
<li><a href="/the-code-and-the-dds-custom-gpt/">[...]</a>[...]</li>
<li><a href="/worksheets/">[...]</a>[...]</li>
<li><a href="/blueprints/">[...]</a>[...]</li>
<li><a href="/contact/">[...]</a>[...]</li>
</ul>
</figure>
<p class="dds-editorial-note">[...]</p>
<a class="dds-phase-return-inline" href="#dds-reading-phases">Back to phase index &uarr;</a>
</section>
</div>
```
