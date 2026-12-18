# DDS blueprint page stylesheet

The stylesheet for an exported blueprint page, taken from the SolveSomething.com blueprint styles. It is plain CSS with system fonts and loads nothing from the internet. Copy the contents of the fenced block, unchanged, into the `<style>` element of the page as `references/page-assembly.md` describes.

```css
/* Dialectic and Deconstruction Solutions (DDS) - portable blueprint stylesheet.
   Derived from the SolveSomething.com blueprint styles, December 2026.
   Self-contained: system font stacks, no remote fonts, no scripts. */
:root{
--ink:#12181d;--paper-2:#e7e8e2;--line:rgba(18,24,29,.18);--muted:#667079;--signal:#e58a45;--signal-2:#f0b27f;
--display:Inter,"Inter Tight",-apple-system,BlinkMacSystemFont,"Segoe UI","Helvetica Neue",Arial,sans-serif;
--serif:"Source Serif 4","Source Serif Pro",Charter,"Iowan Old Style",Georgia,serif;
--mono:"IBM Plex Mono",ui-monospace,Menlo,Consolas,monospace;
--ss-surface:#fff;--ss-text-2:#626b73;--ss-border:#e0e5e3;--ss-accent:#a66b42;--ss-accent-text:#8d5935;--ss-accent-soft:#f6ebe1;--ss-serif:var(--serif);
--dds-prose-width:44rem;--dds-jump-clearance:5.5rem;
--dds-ink:#203d44;--dds-accent:#365668;--dds-brown:#8d5935;--dds-line:#cbdad5;--dds-paper:#f3f7f6;--dds-warm:#f8f2eb;--dds-navy:#1f3447;--dds-card:#fffdf9;--dds-soft:rgba(18,24,29,.11);
--dds-blue-bg:#e8eef3;--dds-blue:#4f7491;--dds-blue-ink:#2f4d63;--dds-sage-bg:#e5eee3;--dds-sage:#6c8f72;--dds-sage-ink:#3b5a42;
--dds-amber-bg:#f7edd6;--dds-amber:#c99b3c;--dds-amber-ink:#70520f;--dds-terra-bg:#f6e6de;--dds-terra:#b9684c;--dds-terra-ink:#873f2c;
--dds-gray-bg:#ebe8e1;--dds-gray:#a39d92;--dds-gray-ink:#625e56;--dds-r:10px;--dds-gap:clamp(20px,2.6vw,30px);--dds-read:68ch}
*,*::before,*::after{box-sizing:border-box}
html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{margin:0;background:#fbfaf7;color:var(--ink);font-family:var(--display);font-size:17px;line-height:1.6}
.dds-page{max-width:1080px;margin:0 auto;padding:clamp(20px,5vw,56px) clamp(16px,4vw,40px) 72px}
.dds-page-title{font-family:var(--display);font-weight:700;font-size:clamp(1.7rem,4.2vw,2.6rem);line-height:1.15;letter-spacing:-.01em;margin:0 0 .5em;color:var(--dds-navy)}
.dds-page-kicker{font-size:.82rem;font-weight:600;color:var(--ss-accent-text);margin:0 0 .6rem}
.dds-page-editorial{font-family:var(--serif);font-size:1.14rem;line-height:1.65;max-width:var(--dds-prose-width);margin:0 0 2rem}
.dds-page-editorial strong{display:block;font-family:var(--display);font-size:.82rem;color:var(--ss-accent-text);margin-bottom:.35rem}
.dds-page-nav{position:sticky;top:0;z-index:5;background:rgba(251,250,247,.94);backdrop-filter:blur(6px);border-bottom:1px solid var(--ss-border);margin:0 calc(-1*clamp(16px,4vw,40px)) 1.6rem;padding:.55rem clamp(16px,4vw,40px);display:flex;gap:.3rem .9rem;flex-wrap:wrap;font-size:.84rem}
.dds-page-nav a{color:var(--dds-accent);text-decoration:none;white-space:nowrap}
.dds-page-nav a:hover{text-decoration:underline}
.dds-page-colophon{max-width:var(--dds-prose-width);margin:3rem 0 0;padding-top:1rem;border-top:1px solid var(--ss-border);font-size:.9rem;color:var(--ss-text-2)}
img,svg{max-width:100%;height:auto}
a{color:var(--dds-accent)}
@media print{.dds-page-nav{display:none}body{background:#fff}}
.dds-blueprint dd{margin-left:0}
.dds-blueprint{max-width:100%}
/* SUMMARY-BOX-START */
/* phase summary box: the "at a glance" figure that opens every phase */
.dds-blueprint figure.dds-phase-summary{box-sizing:border-box;margin:0 0 1.7rem;padding:clamp(.9rem,3vw,1.55rem);border:1px solid #cdd8d6;border-top:4px solid #54716d;border-radius:12px;background:#f3f7f6;color:#203c39;max-width:none}
.dds-blueprint .dds-summary-label{margin:0 0 .35rem;font-size:.78rem;font-weight:750;letter-spacing:.08em;text-transform:uppercase;color:#365b55}
.dds-blueprint .dds-summary-title{margin:0 0 .85rem;font-size:clamp(1.16rem,3vw,1.42rem);line-height:1.22;color:#203c39}
.dds-blueprint .dds-summary-points{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,15rem),1fr));gap:.6rem;list-style:none;margin:0;padding:0}
.dds-blueprint .dds-summary-points>li{padding:.68rem .78rem;background:#fff;border:1px solid #cbdad5;border-radius:7px;line-height:1.38;margin:0}
.dds-blueprint .dds-summary-points>li.is-focus{background:#e0ebe7}
.dds-blueprint .dds-summary-points>li>strong{display:block;margin-bottom:.18rem}
.dds-blueprint .dds-phase-summary>figcaption{margin-top:.8rem;font-size:.9rem;color:#3f5a55}
.dds-blueprint [id],.dds-page [id]{scroll-margin-top:var(--dds-jump-clearance)}
@media (max-width:640px){:root{--dds-jump-clearance:4rem}.dds-page-nav{font-size:.8rem;flex-wrap:nowrap;overflow-x:auto;-webkit-overflow-scrolling:touch}}

/* SUMMARY-BOX-END */
/* ---- blueprint components ---- */
.dds-month-block{
    margin-bottom: 40px; 
}
.dds-month-title{
    font-size: 1.2rem;
    text-transform: uppercase;
    letter-spacing: 1px;
    color: #888;
    margin-bottom: 15px;
    font-weight: 600;
}
.dds-post-list{
    list-style: none;
    padding: 0;
    margin: 0;
}
.dds-post-item{
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    padding: 12px 0;
    border-bottom: 1px solid #f0f0f0; 
    transition: background-color 0.2s ease;
}
.dds-post-item:hover{
    background-color: #fafafa;
    padding-left: 10px; 
}
.dds-post-item a{
    text-decoration: none;
    color: #2c3e50;
    font-size: 1.1rem;
    font-weight: 500;
    flex-grow: 1;
    margin-right: 20px;
}
.dds-post-item a:hover{
    color: #000;
}
.dds-post-date{
    font-size: 0.85rem;
    color: #aaa;
    white-space: nowrap;
}
@media (max-width: 600px){.dds-post-item{
        flex-direction: column;
    }}
.post-page .dds-phase-index summary{
  min-height: 44px;
  padding: .6rem .9rem;
  border: 1px solid #718a99;
  border-radius: 999px;
  background: #edf3f5;
  color: #233b49;
  font-weight: 700;
}
.post-page .dds-phase-index ol{
  grid-template-columns: repeat(auto-fit, minmax(min(100%, 13rem), 1fr));
  gap: .5rem;
  margin-top: .65rem;
  counter-reset: blueprint-phase;
}
.post-page .dds-phase-index li{
  counter-increment: blueprint-phase;
}
.post-page .dds-phase-index li::marker{
  content: "";
}
.post-page .dds-phase-index li > a{
  display: flex;
  align-items: center;
  gap: .55rem;
  box-sizing: border-box;
  min-height: 44px;
  padding: .4rem .7rem;
  border: 1px solid #8197a4;
  border-radius: 999px;
  background: #fff;
  color: #233b49 !important;
  font-weight: 650;
  line-height: 1.25;
  text-decoration: none !important;
}
.post-page .dds-phase-index li > a::before{
  content: counter(blueprint-phase);
  display: grid;
  flex: 0 0 1.5rem;
  width: 1.5rem;
  height: 1.5rem;
  place-items: center;
  border-radius: 50%;
  color: #fff;
  background: #365668;
  font-size: .8rem;
  font-variant-numeric: tabular-nums;
}
.post-page .dds-phase-index li > a:hover,
.post-page .dds-phase-index li > a:focus-visible{
  background: #e6eff2;
  text-decoration: underline !important;
}
.post-page .dds-phase-index summary:focus-visible{
  outline: 2px solid #8d5935;
  outline-offset: 3px;
}
.dds-visual-page{--dds-ink:#203d44;--dds-accent:#365668;--dds-brown:#8d5935;--dds-line:#cbdad5;--dds-paper:#f3f7f6;--dds-warm:#f8f2eb;box-sizing:border-box;max-width:74rem;margin-inline:auto;padding:clamp(1rem,3.5vw,3rem);color:var(--dds-ink)}
.dds-visual-page :where(h2[id],h3[id]){scroll-margin-top:9rem}
.dds-visual-page :where(p,li,dd,figcaption){overflow-wrap:break-word}
.dds-visual-page :where(a,summary):focus-visible{outline:2px solid var(--dds-brown);outline-offset:4px}
.dds-visual-page .dds-v-hero{display:grid;grid-template-columns:1.05fr 1fr;gap:clamp(1.25rem,4vw,3.4rem);align-items:center;margin:0 0 1.25rem;padding:clamp(1.2rem,3vw,2.4rem);border:1px solid var(--dds-line);border-radius:1rem;background:var(--dds-paper)}
.dds-visual-page .dds-v-hero h1{margin:0 0 .9rem;color:var(--dds-ink);font-size:clamp(2rem,4.6vw,3.65rem);letter-spacing:-.035em;line-height:1.07;max-width:15ch}
.dds-visual-page .dds-v-hero p{margin:0;font-size:1.02rem;line-height:1.57;max-width:56ch}
.dds-visual-page .dds-v-hero figure{margin:0;min-width:0}
.dds-visual-page .dds-v-hero img{display:block;width:100%;height:auto;border:1px solid var(--dds-line);border-radius:.6rem;background:white}
.dds-visual-page .dds-v-hero figcaption{margin:.45rem 0 0;color:#415b5d;font-size:.83rem;line-height:1.4}
.dds-visual-page .dds-v-nav{display:flex;flex-wrap:wrap;gap:.5rem;margin:0 0 2.2rem}
.dds-visual-page .dds-v-nav a{display:inline-flex;align-items:center;min-height:44px;padding:.55rem .95rem;box-sizing:border-box;border:1px solid var(--dds-line);border-radius:99px;background:white;color:var(--dds-ink);text-decoration:none;font-weight:650;font-size:.92rem}
.dds-visual-page .dds-v-nav a:hover,.dds-visual-page .dds-v-map a:hover{background:#e6eff2;text-decoration:underline}
.dds-visual-page .dds-v-section{margin:clamp(2.55rem,5vw,4.5rem) 0 0;padding-top:clamp(1.05rem,2.5vw,1.8rem);border-top:1px solid var(--dds-line)}
.dds-visual-page .dds-v-section:first-of-type{margin-top:0}
.dds-visual-page .dds-v-section>h2{margin:0 0 .95rem;color:var(--dds-ink);font-size:clamp(1.55rem,3.2vw,2.4rem);letter-spacing:-.025em;line-height:1.13}
.dds-visual-page .dds-v-section>p{max-width:72ch;margin:0 0 1rem}
.dds-visual-page .dds-v-map,.dds-visual-page .dds-v-walk{list-style:none;margin:0;padding:0}
.dds-visual-page .dds-v-map{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:.68rem}
.dds-visual-page .dds-v-map li{display:flex;min-width:0;margin:0}
.dds-visual-page .dds-v-map a{display:flex;align-items:flex-start;gap:.62rem;width:100%;padding:.8rem;box-sizing:border-box;border:1px solid var(--dds-line);border-radius:.6rem;color:var(--dds-ink);background:var(--dds-paper);text-decoration:none;line-height:1.28}
.dds-visual-page .dds-v-map small{display:block;margin:.24rem 0 0;color:#42595b;font-size:.82rem}
.dds-visual-page .dds-v-number{display:inline-grid;place-items:center;width:1.7rem;height:1.7rem;flex:none;border-radius:50%;background:var(--dds-accent);color:#fff;font-size:.82rem;font-weight:750;line-height:1}
.dds-visual-page .dds-v-lessons,.dds-visual-page .dds-v-cases{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:1rem;margin:1rem 0}
.dds-visual-page .dds-v-cases{grid-template-columns:repeat(3,minmax(0,1fr))}
.dds-visual-page .dds-v-lesson,.dds-visual-page .dds-v-case{min-width:0;box-sizing:border-box;border:1px solid var(--dds-line);border-radius:.8rem;background:#fff}
.dds-visual-page .dds-v-lesson{padding:clamp(.88rem,2.3vw,1.35rem)}
.dds-visual-page .dds-v-lesson>h3{display:flex;align-items:center;gap:.6rem;margin:0 0 .35rem;color:var(--dds-ink);font-size:1.19rem;line-height:1.25}
.dds-visual-page .dds-v-caption{margin:0 0 .75rem;color:#3e595e;font-size:.91rem}
.dds-visual-page .dds-v-diagram{padding:.75rem;border-radius:.55rem;background:var(--dds-paper);font-size:.89rem;line-height:1.4}
.dds-visual-page .dds-v-diagram p{margin:0 0 .5rem}
.dds-visual-page .dds-v-diagram p:last-child{margin-bottom:0}
.dds-visual-page .dds-v-scope{padding:.55rem;border:1px dashed #769390;border-radius:.45rem}
.dds-visual-page .dds-v-scope div,.dds-visual-page .dds-v-result{margin:.42rem 0 0;padding:.48rem .55rem;border-radius:.35rem;background:#dcebe6}
.dds-visual-page .dds-v-result strong,.dds-visual-page .dds-v-scope span{display:block}
.dds-visual-page .dds-v-flow{display:flex;flex-wrap:wrap;gap:.35rem;margin:0;padding:0;list-style:none}
.dds-visual-page .dds-v-flow li{flex:1 1 5.4rem;margin:0;padding:.45rem;border:1px solid var(--dds-line);border-radius:.35rem;background:white}
.dds-visual-page .dds-v-branches li{flex-basis:8rem}
.dds-visual-page .dds-v-poles{display:flex;justify-content:space-between;gap:1rem;line-height:1.23}
.dds-visual-page .dds-v-poles strong:last-child{text-align:right}
.dds-visual-page .dds-v-range{height:.55rem;margin:.48rem 0;background:linear-gradient(90deg,#a87656 0,#cba887 45%,#8eafa3 55%,#365f55 100%);border-radius:12px}
.dds-visual-page .dds-v-gates{display:grid;gap:.34rem;margin:0}
.dds-visual-page .dds-v-gates>div{display:grid;grid-template-columns:4.25rem 1fr;gap:.5rem;margin:0;padding:.35rem .5rem;border-radius:.35rem;background:white}
.dds-visual-page .dds-v-gates dt{font-weight:750}
.dds-visual-page .dds-v-gates dd{margin:0}
.dds-visual-page .dds-v-detail{margin:.8rem 0 0;padding:0;border:1px solid var(--dds-line);border-radius:.45rem;background:#fff}
.dds-visual-page .dds-v-detail summary{padding:.55rem .7rem;min-height:44px;box-sizing:border-box;cursor:pointer;font-size:.9rem;font-weight:700;color:var(--dds-ink);line-height:1.5}
.dds-visual-page .dds-v-detail ul{margin:0;padding:.35rem 1rem .7rem 1.8rem;font-size:.93rem}
.dds-visual-page .dds-v-detail li+li{margin-top:.45rem}
.dds-visual-page .dds-v-overview{display:grid;gap:.7rem;margin:0;padding:.35rem 1rem 1rem}
.dds-visual-page .dds-v-overview div{border-left:3px solid var(--dds-line);padding:.2rem 0 .2rem .65rem}
.dds-visual-page .dds-v-overview dd{margin:.3rem 0 0}
.dds-visual-page .dds-v-case{padding:0;overflow:hidden}
.dds-visual-page .dds-v-case img{display:block;width:100%;height:auto;aspect-ratio:2.2;object-fit:cover}
.dds-visual-page .dds-v-case>div{padding:1rem}
.dds-visual-page .dds-v-case h3{margin:.6rem 0;font-size:1.18rem;line-height:1.27}
.dds-visual-page .dds-v-case p{margin:0;font-size:.93rem;line-height:1.55}
.dds-visual-page .dds-v-case .dds-v-tension{display:flex;align-items:center;justify-content:space-between;gap:.4rem;padding:.5rem .55rem;border-radius:.35rem;background:var(--dds-warm);color:#663f29;font-size:.79rem;font-weight:750;line-height:1.28}
.dds-visual-page .dds-v-walk{display:grid;gap:.65rem}
.dds-visual-page .dds-v-walk li{display:flex;align-items:flex-start;gap:.8rem;padding:.77rem .95rem;border:1px solid var(--dds-line);border-radius:.5rem;background:var(--dds-paper)}
.dds-visual-page .dds-v-walk h3{margin:0 0 .2rem;font-size:1.02rem;line-height:1.25}
.dds-visual-page .dds-v-walk p{margin:.25rem 0 0;max-width:72ch;font-size:.94rem;line-height:1.45}
.dds-visual-page .dds-v-choice{padding:clamp(.9rem,2.5vw,1.55rem);border:1px solid var(--dds-line);border-radius:.75rem;background:var(--dds-paper)}
.dds-visual-page .dds-v-choice p{margin:0 0 1rem;max-width:75ch}
.dds-visual-page .dds-v-choice p:last-child{margin:0}
.dds-visual-page .dds-v-choice blockquote{margin:.75rem 0 1rem;padding:.75rem 1rem;border-left:4px solid var(--dds-brown);background:var(--dds-warm);color:var(--dds-ink)}
.dds-visual-page .dds-v-choice blockquote p{font-size:1rem;line-height:1.55}
.dds-visual-page .dds-v-related ul{margin:0;padding-left:1.3rem;max-width:77ch}
.dds-visual-page .dds-v-related li+li{margin-top:.65rem}
@media(max-width:850px){.dds-visual-page .dds-v-hero{grid-template-columns:1fr}.dds-visual-page .dds-v-hero figure{max-width:34rem}.dds-visual-page .dds-v-map{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:620px){.dds-visual-page .dds-v-lessons,.dds-visual-page .dds-v-cases{grid-template-columns:minmax(0,1fr)}.dds-visual-page .dds-v-hero h1{max-width:none}}
.dds-visual-page .dds-v-map a>span:last-child{min-width:0;overflow-wrap:anywhere}
.dds-visual-page .dds-v-hero figcaption a{display:inline-block;margin-top:.25rem;color:var(--dds-ink)}
@media(max-width:390px){.dds-visual-page .dds-v-map{grid-template-columns:minmax(0,1fr)}}
.dds-blueprint .dds-problem .dds-field::after{ content: none; }
.dds-blueprint .dds-fig.dds-phase-summary{ display: block !important; }
.dds-blueprint .dds-phase-summary > figcaption{ text-align: left; width: 100%; max-width: none; }
.dds-blueprint .dds-phase-summary > .dds-loop{ width: 100%; max-width: none; min-height: 0; height: auto; margin-inline: auto; }
.dds-blueprint .dds-phase-summary .dds-progress{ width: 100%; max-width: none; margin: .5rem 0 .85rem; }
.dds-blueprint .dds-phase-summary .dds-progress li:not(.is-done){ background: #b2c2bb; }
.dds-blueprint .dds-details p:empty{ display: none; }
.dds-blueprint .dds-phase > p,
.dds-blueprint .dds-phase > :is(ul, ol):not([class]),
.dds-blueprint .dds-narrative,
.dds-blueprint .dds-phase > .dds-holds{ max-width: min(100%, 46rem); margin-inline: 0; }
.dds-blueprint .dds-narrative p{ font-family: "Source Serif 4", Georgia, serif; font-size: clamp(1.0625rem, 1.02rem + .21vw, 1.1875rem); line-height: 1.7; }
.dds-blueprint .dds-system-col li{ box-sizing: border-box; max-width: 100%; overflow-wrap: anywhere; }
.dds-blueprint .dds-phase-return-inline{ display: inline-flex; align-items: center; min-height: 44px; margin-block: .75rem 0; }
body:has(.dds-phase-return-inline) a[href="#dds-reading-phases"]:not(.dds-phase-return-inline){ display: none !important; }
.dds-blueprint .dds-reader-actions{ display: grid; gap: .55rem; grid-template-columns: repeat(auto-fit,minmax(min(100%,15rem),1fr)); padding: 0; list-style: none; }
.dds-blueprint .dds-reader-actions > li{ margin: 0; padding: .8rem; border: 1px solid #cdd8d6; border-radius: .55rem; background: #fff; }
.dds-blueprint .dds-reader-actions a{ display: block; margin-bottom: .25rem; font-weight: 700; }
.dds-blueprint .dds-editorial-note{ margin-top: 1rem; font-size: .9rem; }
.dds-visual-page figcaption, .dds-blueprint figcaption, .entry-content figure.wp-block-image figcaption{ font-size: max(13px, .85rem); }
.dds-visual-page .dds-v-walk li{ border-inline-start: 3px solid var(--dds-line, #cdd8d6); }
@media (min-width: 761px){.dds-blueprint .dds-phase-summary > .dds-loop{ display: grid; grid-template-columns: repeat(3,minmax(0,1fr)); grid-template-rows: auto; gap: 1.1rem; padding: 0; }.dds-blueprint .dds-phase-summary > .dds-loop > li{ grid-area: auto; position: relative; width: auto; min-width: 0; min-height: 0; height: auto; margin: 0; }.dds-blueprint .dds-phase-summary > .dds-loop > li:not(:last-child)::after{ content: "→"; position: absolute; inset: 50% -1.05rem auto auto; transform: translateY(-50%); width: 1rem; height: auto; font-size: .9rem; }.dds-blueprint .dds-phase-summary > .dds-loop > li:last-child::after{ content: none; }}
@media (max-width: 760px){.dds-blueprint .dds-table.is-stack caption{ display: block; width: 100%; box-sizing: border-box; text-align: left; }}
.dds-phase-index{margin-top:0;margin-bottom:1.65rem;}
.dds-phase-index summary{box-sizing:border-box;padding:.62rem 1rem !important;min-height:2.85rem;max-width:100%;line-height:1.35;cursor:pointer;}
.dds-phase-index ol{gap:.55rem;margin-top:.65rem;}
.dds-phase-index ol li{min-width:0;}
.dds-phase-index ol a{box-sizing:border-box;padding:.53rem .85rem;min-height:2.75rem;line-height:1.35;overflow-wrap:anywhere;}
.dds-phase-index summary:focus-visible,.dds-phase-index a:focus-visible,.dds-phase-return:focus-visible{outline:2px solid #315e55;outline-offset:3px;}
.dds-phase-return{padding:.57rem .9rem;}
.dds-blueprint .dds-stew-dialectics{box-sizing:border-box;margin:0 0 1.8rem;padding:clamp(1rem,3vw,1.7rem);border:1px solid #cdd8d6;border-top:4px solid #54716d;border-radius:12px;background:#f3f7f6;color:#203c39;max-width:none;}
.dds-stew-dialectics .stew-kicker{margin:0 0 .38rem;color:#365b55;font-size:.78rem;font-weight:750;letter-spacing:.08em;text-transform:uppercase;}
.dds-stew-dialectics .stew-chart-title{margin:0 0 .38rem;color:#203c39;font-size:clamp(1.25rem,3vw,1.6rem);line-height:1.23;}
.dds-stew-dialectics .stew-chart-intro{margin:0 0 1rem;font-size:.94rem;line-height:1.48;}
.dds-stew-dialectics .stew-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:.8rem;}
.dds-stew-dialectics .stew-card{min-width:0;margin:0;padding:clamp(.8rem,2vw,1rem);border:1px solid #c6d7d0;border-radius:9px;background:#fff;}
.dds-stew-dialectics .stew-primary{border-top:3px solid #567f6e;background:#edf4f0;}
.dds-stew-dialectics .stew-card h4{margin:0 0 .7rem;color:#203c39;font-size:clamp(.98rem,2vw,1.14rem);line-height:1.3;}
.dds-stew-dialectics .stew-poles{display:flex;justify-content:space-between;gap:.2rem .65rem;margin:0 0 .38rem;color:#2d4a43;font-size:.83rem;font-weight:700;line-height:1.2;}
.dds-stew-dialectics .stew-track{position:relative;display:block;height:.38rem;margin:.35rem .26rem .56rem;border-radius:20px;background:#99afa7;}
.dds-stew-dialectics .stew-track::before{content:"";position:absolute;inset:-3px auto -3px 50%;border-left:1px solid #506f64;}
.dds-stew-dialectics .stew-track i{position:absolute;top:50%;left:var(--pos);width:.72rem;height:.72rem;transform:translate(-50%,-50%);border:2px solid #fbfdfc;border-radius:50%;background:#295e50;box-shadow:0 0 0 1px #295e50;}
.dds-stew-dialectics .stew-before{background:#c3d1ca;}
.dds-stew-dialectics .stew-before i{background:#845132;box-shadow:0 0 0 1px #845132;}
.dds-stew-dialectics .stew-row{margin:.55rem 0 .7rem;}
.dds-stew-dialectics .stew-row p{margin:0 0 .3rem;font-size:.82rem;line-height:1.35;}
.dds-stew-dialectics .stew-card .stew-why{margin:.65rem 0 0;font-size:.93rem;line-height:1.47;}
.dds-stew-dialectics .stew-subtitle{margin:1.25rem 0 .6rem;font-size:1.08rem;color:#203c39;}
.dds-stew-dialectics .stew-card .stew-lean{display:block;margin:.62rem 0 0;font-size:.82rem;color:#31584c;line-height:1.3;}
.dds-stew-dialectics figcaption{margin:.9rem 0 0;font-size:.88rem;line-height:1.45;color:#314c47;}
@media (max-width:670px){.dds-stew-dialectics .stew-grid{grid-template-columns:minmax(0,1fr);}.dds-phase-index ol a{max-width:100%;}}
.dds-stew-dialectics .stew-primary .stew-track{height:.64rem;margin-inline:.08rem;background:linear-gradient(to right,#83958c 0 var(--pos),#d0ded6 var(--pos) 100%);}
.dds-stew-dialectics .stew-primary .stew-before{background:linear-gradient(to right,#ad886b 0 var(--pos),#e0d4c5 var(--pos) 100%);}
.dds-stew-dialectics .stew-primary .stew-track:not(.stew-before){background:linear-gradient(to right,#86a399 0 var(--pos),#437563 var(--pos) 100%);}
.dds-stew-dialectics .stew-subtitle{margin:1.15rem 0 .65rem;}
.dds-stew-dialectics .stew-primary .stew-row + .stew-row{margin-top:.8rem;}
.dds-stew-dialectics .stew-subtitle{ margin-block: 1.15rem .65rem !important; }
.dds-stew-dialectics .stew-subtitle + .stew-grid > :last-child{ grid-column: 1 / -1; }
body:has(.dds-phase-return-inline) .dds-phase-return:not(.dds-phase-return-inline){ display: none !important; }
body:has(.dds-blueprint) .wp-block-post-content > .sharedaddy{ display: none; }
.dds-blueprint .dds-kicker{ text-transform: none; letter-spacing: .02em; }
.dds-blueprint .dds-skim-index{ margin-block: 0 1.5rem; }
.dds-blueprint .dds-skim-index summary{ cursor: pointer; padding: .5rem 0; font-weight: 650; }
.dds-blueprint .dds-skim-index ol{ display: grid; grid-template-columns: repeat(auto-fit,minmax(min(100%,13rem),1fr)); gap: .25rem 1.25rem; }
.dds-blueprint .dds-skim-next{ display: inline-flex; align-items: center; min-height: 44px; margin-block: -.75rem .5rem; }
.dds-blueprint .dds-phase-summary[id]{ scroll-margin-top: 8rem; }
.dds-blueprint .dds-fig.dds-phase-summary > figcaption{ max-width: none !important; width: 100% !important; margin-inline: 0 !important; text-align: left !important; }
@media (min-width: 761px){.dds-blueprint .dds-fig.dds-phase-summary > ol.dds-loop{ display: grid !important; grid-template: auto / repeat(3,minmax(0,1fr)) !important; gap: 1.1rem !important; aspect-ratio: auto !important; height: auto !important; min-height: 0 !important; width: 100% !important; max-width: none !important; padding: 0 !important; margin: .25rem 0 0 !important; list-style: none; }.dds-blueprint .dds-fig.dds-phase-summary > ol.dds-loop::before, .dds-blueprint .dds-fig.dds-phase-summary > ol.dds-loop::after{ content: none !important; }.dds-blueprint .dds-fig.dds-phase-summary > ol.dds-loop > li{ grid-area: auto !important; position: relative !important; inset: auto !important; transform: none !important; translate: none !important; width: auto !important; max-width: none !important; margin: 0 !important; min-height: 0 !important; height: auto !important; }.dds-blueprint .dds-fig.dds-phase-summary > ol.dds-loop > li::after{ content: none !important; }.dds-blueprint .dds-fig.dds-phase-summary > ol.dds-loop > li:not(:last-child)::after{ content: "→" !important; position: absolute !important; inset: 50% -1rem auto auto !important; transform: translateY(-50%) !important; background: none !important; border: 0 !important; width: auto !important; }}
@media (max-width: 760px){.dds-blueprint .dds-table.is-stack > caption{ display: block !important; width: 100% !important; max-width: none !important; text-align: left !important; }}
.dds-blueprint .dds-fig.dds-phase-summary{ box-sizing: border-box; max-width: none; margin: 0 0 1.7rem; padding: clamp(.9rem, 3vw, 1.55rem); border: 1px solid #cdd8d6; border-top: 4px solid #54716d; border-radius: .75rem; background: #f3f7f6; color: #203c39; }
.dds-blueprint .dds-phase-summary > .dds-summary-label{ margin: 0 0 .35rem; color: #365b55; font-size: .85rem; font-weight: 700; }
.dds-blueprint .dds-phase-summary > .dds-summary-title{ margin: 0 0 .85rem; color: #203c39; font-size: clamp(1.16rem, 3vw, 1.42rem); line-height: 1.25; }
.dds-blueprint .dds-phase-summary > figcaption{ margin-top: .8rem; font-size: .95rem; line-height: 1.45; }
.dds-blueprint .dds-phase-summary > .dds-summary-points{ display: grid; grid-template-columns: repeat(auto-fit,minmax(min(100%,14rem),1fr)); gap: .65rem; margin: 0; }
.dds-blueprint .dds-summary-points > div{ min-width: 0; padding: .7rem .8rem; border: 1px solid #cbdad5; border-radius: .45rem; background: #fff; }
.dds-blueprint .dds-summary-points dt{ font-weight: 700; }
.dds-blueprint .dds-summary-points dd{ margin: .2rem 0 0; }
.dds-blueprint .dds-problem span.dds-field::after{ content: ":"; }
.dds-visual-page [id], .dds-blueprint [id], #dds-reading-phases{ scroll-margin-top: var(--dds-jump-clearance); }
.dds-blueprint .dds-phase > :is(p, h3, ul:not([class]), ol:not([class])),
.dds-blueprint .dds-phase > :is(.dds-panel, .dds-note, .dds-kill, .dds-holds, .dds-details) > :is(p, ul, ol),
.dds-blueprint .dds-bp-head > p{ max-width: var(--dds-prose-width); }
.dds-blueprint .dds-narrative, .dds-blueprint .dds-holds{ font-family: Georgia, serif; font-size: 1.1875rem; text-align: left; }
.dds-blueprint .dds-narrative{ max-width: var(--dds-prose-width); margin-inline: 0; padding-inline: 0; background: transparent; }
.dds-blueprint .dds-narrative .dds-h{ font-family: inherit; }
.dds-blueprint .dds-method-kicker{ display: block; margin-bottom: .3em; color: #365b55; font: 700 .84rem/1.35 system-ui, sans-serif; }
.dds-blueprint .dds-phase-purpose{ color: #365b55; margin-top: -.3rem; }
.dds-blueprint .stew-subtitle{ margin-top: 1.4rem !important; }
.dds-blueprint .dds-skim-next + .dds-phase-return-inline{ display: table; margin-top: .75rem; }
.dds-blueprint .dds-phase-summary > ol.dds-loop > li{ list-style: none; }
.dds-blueprint .dds-phase-summary > ol.dds-loop > li::before, .dds-blueprint .dds-phase-summary > ol.dds-loop > li::after{ speak: never; }
.dds-blueprint .dds-tradeoffs{ display: grid; grid-template-columns: repeat(auto-fit,minmax(min(100%,13rem),1fr)); gap: .75rem; margin-block: 1.25rem; }
.dds-blueprint :is(.dds-tradeoffs > div, .dds-worked-example, .dds-stat){ padding: .9rem 1rem; border: 1px solid #cbdad5; border-radius: .55rem; background: #f3f7f6; color: #203c39; }
.dds-blueprint :is(.dds-worked-example, .dds-stat){ margin: 1rem 0; max-width: var(--dds-prose-width); }
.dds-worked-example > :is(p,figcaption){ margin: .55rem 0 0; }
.dds-coverage-bar{ display: flex; min-height: .8rem; margin-top: .7rem; border: 1px solid #54716d; border-radius: 99px; overflow: hidden; background: #e6ccb0; }
.dds-coverage-bar > span{ width: var(--coverage); background: #365b55; }
.dds-blueprint .dds-progress .is-selected{ background: #365b55; }
.dds-blueprint .dds-actions{ display: flex; flex-wrap: wrap; gap: .5rem 1rem; margin-block: 1rem; }
.dds-blueprint .dds-fig.dds-phase-summary > ol.dds-loop > li::before{ content: none !important; }
.dds-visual-page :is(.dds-v-section[id], .dds-v-section [id]){ scroll-margin-top: var(--dds-jump-clearance) !important; }
.post-page .dds-blueprint #phase-6 > p:not(.dds-phase-purpose),
.post-page .dds-blueprint #phase-6 > .dds-narrative p{
  max-inline-size: 68ch;
  margin-inline: 0;
  font-family: "Source Serif 4", Georgia, serif !important;
  font-size: clamp(1.0625rem, 1.02rem + .21vw, 1.1875rem);
  line-height: 1.7;
  text-align: start;
}
.post-page .dds-blueprint #phase-6 > .dds-narrative{ max-inline-size: 44rem; margin-inline: 0; }
.dds-visual-page .dds-v-branches + .dds-v-result{ margin-block-start: 1rem; }
body .dds-blueprint .dds-stew-dialectics .stew-grid + .stew-subtitle{
  margin-block-start: 1.4rem !important;
  margin-block-end: .65rem !important;
}
@media (max-width: 600px){body .dds-blueprint .dds-reader-actions a{ min-height: 44px; display: flex; align-items: center; }body .dds-blueprint .dds-table-wrap > table.dds-table:has(> thead > tr > :nth-child(2):last-child){
    min-width: 0 !important; width: 100%; table-layout: auto;
  }body .dds-blueprint .dds-table-wrap > table.dds-table:has(> thead > tr > :nth-child(2):last-child) :is(th, td){
    white-space: normal; overflow-wrap: anywhere;
  }}
.post-page .wp-block-post-content .dds-kicker{margin:0 0 26px!important;font-family:var(--mono);font-size:.66rem;font-weight:600;letter-spacing:.13em;text-transform:uppercase;color:var(--muted)}
.post-page .wp-block-post-content .dds-editorial{max-width:66ch;font-size:1.24rem;line-height:1.48;color:var(--ink)}
.post-page .wp-block-post-content .dds-editorial+.dds-editorial{margin-top:18px}
.post-page .wp-block-post-content .dds-field{display:inline-block;margin-right:.6em;vertical-align:.1em;font-family:var(--mono);font-size:.64rem;font-weight:600;letter-spacing:.1em;text-transform:uppercase;color:#9d4f19}
.post-page .wp-block-post-content figure.dds-figure{clear:both;max-width:none;width:100%;margin:38px 0 44px}
.post-page .wp-block-post-content figure.dds-figure a{display:block}
.post-page .wp-block-post-content figure.dds-figure img{display:block;width:100%;height:auto;border:1px solid var(--line);background:#f6f1e7}
.post-page .wp-block-post-content figure.dds-figure figcaption{margin:12px 0 0;font-family:var(--mono);font-size:.64rem;line-height:1.5;letter-spacing:.08em;text-transform:uppercase;text-align:left;color:var(--muted)}
.post-page .wp-block-post-content .dds-sources{margin-top:40px;font-size:.9rem;color:var(--muted)}
.post-page .wp-block-post-content .dds-disclaimer{max-width:72ch;margin-top:46px;padding-top:18px;border-top:1px solid var(--line);font-size:.92rem;line-height:1.5;color:var(--muted)}
.dds-blueprint{--dds-navy:#1f3447;--dds-accent:#9d4f19;--dds-card:#fffdf9;--dds-warm:#f9f2e4;--dds-soft:rgba(18,24,29,.11);--dds-blue-bg:#e8eef3;--dds-blue:#4f7491;--dds-blue-ink:#2f4d63;--dds-sage-bg:#e5eee3;--dds-sage:#6c8f72;--dds-sage-ink:#3b5a42;--dds-amber-bg:#f7edd6;--dds-amber:#c99b3c;--dds-amber-ink:#70520f;--dds-terra-bg:#f6e6de;--dds-terra:#b9684c;--dds-terra-ink:#873f2c;--dds-gray-bg:#ebe8e1;--dds-gray:#a39d92;--dds-gray-ink:#625e56;--dds-r:10px;--dds-gap:clamp(20px,2.6vw,30px);--dds-read:68ch;max-width:none!important;width:100%;color:var(--ink);font-family:var(--serif);font-size:1.12rem;line-height:1.7;box-sizing:border-box}
.dds-blueprint *,.dds-blueprint *::before,.dds-blueprint *::after{box-sizing:border-box}
.dds-blueprint p{max-width:var(--dds-read);margin:0}
.dds-blueprint p+p{margin-top:1em}
.dds-blueprint a{color:inherit;text-decoration:underline;text-decoration-color:var(--signal);text-underline-offset:.18em}
.dds-blueprint a:hover,.dds-blueprint a:focus-visible{color:var(--dds-accent)}
.dds-blueprint :focus-visible{outline:2px solid var(--signal);outline-offset:3px;border-radius:4px}
.dds-blueprint .dds-vh{position:absolute!important;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}
.dds-blueprint .dds-label{max-width:none;margin:0 0 10px!important;font-family:var(--display);font-size:.86rem;font-weight:600;line-height:1.35;letter-spacing:0;text-transform:none;color:var(--dds-accent)}
.dds-blueprint.dds-blueprint .dds-kicker{max-width:none;margin:0 0 18px!important;font-family:var(--display);font-size:.86rem;font-weight:500;line-height:1.4;letter-spacing:.01em;text-transform:none;color:var(--muted)}
.dds-blueprint.dds-blueprint .dds-field{display:inline;margin-right:.45em;font-family:var(--display);font-size:.9em;font-weight:600;letter-spacing:0;text-transform:none;vertical-align:baseline;color:var(--dds-accent)}
.dds-blueprint .dds-field::after{content:":"}
.dds-blueprint .dds-bp-head{margin:0 0 var(--dds-gap);padding:0 0 var(--dds-gap);border-bottom:1px solid var(--dds-soft)}
.dds-blueprint p.dds-bp-title{max-width:24ch;margin:0 0 16px;font-family:var(--display);font-size:clamp(1.8rem,3.4vw,2.7rem);font-weight:600;line-height:1.06;letter-spacing:-.03em}
.dds-blueprint p.dds-problem{max-width:62ch;margin:0;font-size:1.26rem;line-height:1.55}
.dds-blueprint .dds-meta{display:flex;flex-wrap:wrap;gap:14px 34px;margin:26px 0 0;padding:0;border:0;background:none}
.dds-blueprint .dds-meta>div{flex:1 1 200px;min-width:0;margin:0;padding:0 0 0 14px;border:0;border-left:3px solid var(--signal-2)}
.dds-blueprint .dds-meta dt{margin:0 0 2px;font-family:var(--display);font-size:.8rem;font-weight:500;letter-spacing:0;text-transform:none;color:var(--muted)}
.dds-blueprint .dds-meta dd{margin:0;font-family:var(--display);font-size:1rem;font-weight:600;line-height:1.3}
.dds-blueprint .dds-phase{clear:both;margin:clamp(56px,7vw,88px) 0 0;padding-top:0;border-top:0}
.dds-blueprint .dds-phase>*+*{margin-top:var(--dds-gap)!important}
.dds-blueprint .dds-phase>p+p{margin-top:1em!important}
.dds-blueprint .dds-phase>.dds-phase-title+*{margin-top:26px!important}
.dds-blueprint .dds-phase>h3.dds-h+*{margin-top:14px!important}
.dds-blueprint .dds-phase>h3.dds-h+.dds-timeline{margin-top:26px!important}
.dds-blueprint .dds-phase>p.dds-note{margin-top:14px!important}
.dds-blueprint .dds-phase>.dds-progress-head+.dds-progress{margin-top:12px!important}
.dds-blueprint .dds-phase h2.dds-phase-title.dds-phase-title{max-width:20ch;margin:0!important;padding:0;border:0;font-family:var(--display)!important;font-size:clamp(2rem,3.6vw,2.9rem)!important;font-weight:600!important;line-height:1.05!important;letter-spacing:-.03em!important;text-transform:none!important;color:var(--ink)!important}
.dds-blueprint .dds-phase-title .dds-phase-no{display:block;width:max-content;margin-bottom:14px;padding:5px 13px;border-radius:999px;background:var(--signal-2);font-family:var(--display);font-size:.84rem;font-weight:600;line-height:1.3;letter-spacing:0;text-transform:none;color:var(--ink)}
.dds-blueprint h3.dds-h.dds-h{max-width:32ch;margin:calc(var(--dds-gap) + 22px) 0 0!important;font-family:var(--display)!important;font-size:1.5rem!important;font-weight:600!important;line-height:1.18!important;letter-spacing:-.015em!important;color:var(--ink)!important}
.dds-blueprint.dds-blueprint h4{margin:0 0 6px!important;font-family:var(--display)!important;font-size:1.08rem!important;font-weight:600!important;line-height:1.3!important;letter-spacing:0!important;color:inherit}
.dds-blueprint .dds-lead{max-width:58ch;font-size:1.3rem;line-height:1.5}
.dds-blueprint .dds-note{max-width:var(--dds-read);font-size:.95rem;line-height:1.6;font-style:italic;color:var(--muted)}
.dds-blueprint ul.dds-list{max-width:var(--dds-read);margin:0;padding:0;list-style:none}
.dds-blueprint ul.dds-list>li{position:relative;margin:0;padding:6px 0 6px 26px;border:0}
.dds-blueprint ul.dds-list>li::before{content:"";position:absolute;left:4px;top:.95em;width:8px;height:8px;border-radius:50%;background:var(--signal)}
.dds-blueprint .dds-panel{padding:clamp(20px,2.8vw,30px);border:0;border-radius:var(--dds-r);background:var(--dds-blue-bg)}
.dds-blueprint .dds-panel>*+*{margin-top:14px}
.dds-blueprint .dds-panel .dds-label{color:var(--dds-blue-ink)}
.dds-blueprint .dds-panel--night{background:var(--dds-blue-bg);color:var(--ink)}
.dds-blueprint .dds-panel.is-relief{background:var(--dds-sage-bg)}
.dds-blueprint .dds-panel.is-relief .dds-label{color:var(--dds-sage-ink)}
.dds-blueprint .dds-panel.is-burden{background:var(--dds-terra-bg)}
.dds-blueprint .dds-panel.is-burden .dds-label{color:var(--dds-terra-ink)}
.dds-blueprint .dds-panel.is-relief p:not(.dds-label),.dds-blueprint .dds-panel.is-burden p:not(.dds-label){font-size:1.08rem;line-height:1.65}
.dds-blueprint .dds-diagnosis{margin:0;border:0}
.dds-blueprint .dds-diagnosis>div{display:grid;grid-template-columns:minmax(150px,24%) 1fr;gap:4px 26px;padding:14px 0;border:0;border-top:1px solid rgba(47,77,99,.16)}
.dds-blueprint .dds-diagnosis>div:first-child{border-top:0;padding-top:4px}
.dds-blueprint .dds-diagnosis>div:last-child{padding-bottom:0}
.dds-blueprint .dds-diagnosis dt{margin:0;padding-top:.12em;font-family:var(--display);font-size:.98rem;font-weight:600;line-height:1.4;letter-spacing:0;text-transform:none;color:var(--dds-blue-ink)}
.dds-blueprint .dds-diagnosis dd{margin:0;max-width:62ch}
.dds-blueprint .dds-pair{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:var(--dds-gap)}
.dds-blueprint .dds-pair>*{margin:0}
.dds-blueprint .dds-holds{max-width:62ch;padding:4px 0 4px 22px;border-left:3px solid var(--signal);background:none;font-size:1.2rem;line-height:1.55}
.dds-blueprint blockquote.dds-rule{max-width:58ch;margin:0;padding:26px 30px;border:0;border-radius:var(--dds-r);background:var(--dds-warm);font-family:var(--serif);font-size:1.34rem;font-weight:500;line-height:1.45;letter-spacing:0;font-style:normal;color:var(--ink)}
.dds-blueprint blockquote.dds-rule p{max-width:none;margin:0}
.dds-blueprint .dds-reflect{max-width:780px;padding:clamp(24px,3.4vw,40px);border-radius:14px;background:var(--dds-warm)}
.dds-blueprint .dds-reflect>*+*{margin-top:1em}
.dds-blueprint .dds-reflect p:not(.dds-label){max-width:60ch;font-size:1.2rem;line-height:1.65}
.dds-blueprint .dds-reflect .dds-label{font-size:1.5rem;letter-spacing:-.015em;line-height:1.18;color:var(--ink);margin-bottom:14px!important}
.dds-blueprint .dds-cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px;margin:0;padding:0;list-style:none;border:0}
.dds-blueprint .dds-cards>*{margin:0;padding:18px 20px;border:0;border-radius:var(--dds-r);background:var(--dds-sage-bg)}
.dds-blueprint .dds-cards dt{margin:0 0 6px;font-family:var(--display);font-size:1rem;font-weight:600;letter-spacing:0;text-transform:none;color:var(--dds-sage-ink)}
.dds-blueprint .dds-cards dd{margin:0;font-size:1rem;line-height:1.5}
.dds-blueprint figure.dds-fig{max-width:none;margin:0;padding:clamp(20px,3vw,34px);border:0;border-radius:14px;background:var(--dds-card);box-shadow:0 0 0 1px var(--dds-soft)}
.dds-blueprint figure.dds-fig>figcaption{max-width:64ch;margin:22px auto 0;padding:0;border:0;font-family:var(--serif);font-size:.98rem;font-style:italic;line-height:1.5;letter-spacing:0;text-transform:none;text-align:center;color:var(--muted)}
.dds-blueprint figure.dds-fig svg{display:block;width:100%;height:auto}
.dds-blueprint .dds-loop{--n:4;position:relative;display:grid;gap:30px;max-width:420px;margin:0 auto;padding:0;list-style:none;counter-reset:ddsloop}
.dds-blueprint .dds-loop>li{position:relative;margin:0;padding:14px 16px 15px 52px;border:0;border-radius:var(--dds-r);background:var(--dds-blue-bg);font-family:var(--display);font-size:1rem;line-height:1.35;counter-increment:ddsloop}
.dds-blueprint .dds-loop>li::before{content:counter(ddsloop);position:absolute;left:14px;top:13px;display:grid;place-items:center;width:26px;height:26px;border-radius:50%;background:var(--dds-blue);font-family:var(--display);font-size:.82rem;font-weight:600;color:#fff}
.dds-blueprint .dds-loop>li+li::after{content:"";position:absolute;left:50%;top:-22px;width:14px;height:12px;margin-left:-7px;background:var(--dds-blue);clip-path:polygon(0 0,100% 0,50% 100%)}
.dds-blueprint p.dds-loop-return{position:relative;max-width:420px;margin:22px auto 0;padding:14px 16px 14px 52px;border:2px dashed var(--dds-blue);border-radius:var(--dds-r);background:none;font-family:var(--display);font-size:.98rem;font-weight:500;line-height:1.4;letter-spacing:0;text-transform:none;text-align:left;color:var(--dds-blue-ink)}
.dds-blueprint p.dds-loop-return::before{content:"";position:absolute;left:14px;top:14px;width:24px;height:24px;background:no-repeat center/contain url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%234f7491' stroke-width='2.2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M20 12a8 8 0 1 1-2.6-5.9'/%3E%3Cpath d='M20 3.5v5h-5'/%3E%3C/svg%3E")}
.dds-blueprint .dds-flow{display:flex;flex-wrap:wrap;gap:14px 34px;margin:0;padding:0;list-style:none;counter-reset:ddsflow}
.dds-blueprint .dds-flow>li{position:relative;flex:1 1 150px;margin:0;padding:16px 18px;border:0;border-radius:var(--dds-r);background:var(--dds-blue-bg);font-family:var(--display);font-size:.98rem;line-height:1.35;counter-increment:ddsflow}
.dds-blueprint .dds-flow>li::before{content:counter(ddsflow);display:grid;place-items:center;width:24px;height:24px;margin-bottom:10px;border-radius:50%;background:var(--dds-blue);font-family:var(--display);font-size:.78rem;font-weight:600;color:#fff}
.dds-blueprint .dds-flow>li+li::after{content:"";position:absolute;left:-25px;top:50%;width:16px;height:14px;margin-top:-7px;background:var(--dds-gray);clip-path:polygon(0 38%,55% 38%,55% 0,100% 50%,55% 100%,55% 62%,0 62%)}
.dds-blueprint .dds-flow>li.is-decision{background:var(--dds-amber-bg)}
.dds-blueprint .dds-flow>li.is-decision::before{background:var(--dds-amber);color:var(--ink)}
.dds-blueprint .dds-flow>li.is-end{background:var(--dds-sage-bg);font-weight:600}
.dds-blueprint .dds-flow>li.is-end::before{background:var(--dds-sage)}
.dds-blueprint .dds-flow>li.is-risk{background:var(--dds-terra-bg);font-weight:600}
.dds-blueprint .dds-flow>li.is-risk::before{background:var(--dds-terra)}
.dds-blueprint .dds-tree,.dds-blueprint .dds-tree ul{margin:0;padding:0;list-style:none}
.dds-blueprint .dds-tree ul{margin-left:20px;padding-left:24px;border-left:2px solid var(--dds-gray)}
.dds-blueprint .dds-tree li{position:relative;margin:0;padding:14px 0 0}
.dds-blueprint .dds-tree ul>li::before{content:"";position:absolute;left:-24px;top:38px;width:20px;border-top:2px solid var(--dds-gray)}
.dds-blueprint .dds-tree ul>li:last-child::after{content:"";position:absolute;left:-27px;top:40px;bottom:0;width:6px;background:var(--dds-card)}
.dds-blueprint .dds-node{display:inline-block;max-width:min(100%,50ch);padding:12px 16px;border:0;border-radius:var(--dds-r);background:var(--dds-gray-bg);font-family:var(--display);font-size:1rem;line-height:1.35;text-align:left}
.dds-blueprint .dds-node--q{background:var(--dds-amber-bg);font-weight:600}
.dds-blueprint .dds-node--end{background:var(--dds-sage-bg);color:var(--ink)}
.dds-blueprint .dds-branch{display:block;width:max-content;max-width:100%;margin:0 0 8px;padding:2px 10px;border-radius:999px;background:var(--dds-card);font-family:var(--display);font-size:.78rem;font-weight:600;letter-spacing:0;text-transform:none;color:var(--dds-gray-ink)}
@media(min-width:1000px){.dds-blueprint .dds-tree{display:flex;justify-content:center}.dds-blueprint .dds-tree ul{position:relative;display:flex;justify-content:center;margin:0;padding:28px 0 0;border:0}.dds-blueprint .dds-tree li{display:flex;flex:0 1 auto;flex-direction:column;align-items:center;padding:28px 10px 0}.dds-blueprint .dds-tree>li{padding:0}.dds-blueprint .dds-tree ul::before{content:"";position:absolute;left:50%;top:0;height:28px;margin-left:-1px;border-left:2px solid var(--dds-gray)}.dds-blueprint .dds-tree ul>li::before{left:0;right:0;top:0;width:auto;border-top:2px solid var(--dds-gray)}.dds-blueprint .dds-tree ul>li:first-child::before{left:50%}.dds-blueprint .dds-tree ul>li:last-child::before{right:50%}.dds-blueprint .dds-tree ul>li:only-child::before{display:none}.dds-blueprint .dds-tree ul>li::after,.dds-blueprint .dds-tree ul>li:last-child::after{content:"";position:absolute;left:50%;top:0;bottom:auto;width:0;height:28px;margin-left:-1px;border-left:2px solid var(--dds-gray);background:none}.dds-blueprint .dds-tree .dds-node{width:220px;max-width:220px}}
.dds-blueprint .dds-system{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,.85fr) minmax(0,1fr);gap:0 56px;align-items:center}
.dds-blueprint .dds-system ul{position:relative;display:grid;gap:10px;margin:0;padding:0;list-style:none}
.dds-blueprint .dds-system li{position:relative;margin:0;padding:11px 15px;border:0;border-radius:var(--dds-r);background:var(--dds-blue-bg);font-family:var(--display);font-size:.96rem;line-height:1.3}
.dds-blueprint .dds-system-col>.dds-label{margin-bottom:10px!important;color:var(--dds-gray-ink)}
.dds-blueprint .dds-system-col:first-child li::after{content:"";position:absolute;left:100%;top:50%;width:20px;border-top:2px solid var(--dds-gray)}
.dds-blueprint .dds-system-col:first-child ul::after{content:"";position:absolute;left:calc(100% + 20px);top:21px;bottom:21px;border-left:2px solid var(--dds-gray)}
.dds-blueprint .dds-system-col:last-child li::before{content:"";position:absolute;right:100%;top:50%;width:20px;border-top:2px solid var(--dds-gray)}
.dds-blueprint .dds-system-col:last-child ul::before{content:"";position:absolute;right:calc(100% + 20px);top:21px;bottom:21px;border-left:2px solid var(--dds-gray)}
.dds-blueprint .dds-system-col:last-child li.is-cost{background:var(--dds-terra-bg)}
.dds-blueprint .dds-system-col:last-child li.is-benefit{background:var(--dds-sage-bg)}
.dds-blueprint .dds-system-col:last-child li{background:var(--dds-gray-bg)}
.dds-blueprint .dds-system-core{position:relative;padding:24px 20px;border-radius:14px;background:var(--dds-navy);color:#fff;text-align:center;font-family:var(--display);font-size:1.14rem;font-weight:600;line-height:1.28}
.dds-blueprint .dds-system-core .dds-label{color:var(--signal-2)}
.dds-blueprint .dds-system-core::before,.dds-blueprint .dds-system-core::after{content:"";position:absolute;top:50%;width:36px;height:14px;margin-top:-7px;background:var(--dds-gray);clip-path:polygon(0 43%,62% 43%,62% 0,100% 50%,62% 100%,62% 57%,0 57%)}
.dds-blueprint .dds-system-core::before{left:-36px}
.dds-blueprint .dds-system-core::after{right:-36px}
.dds-blueprint .dds-weights{display:grid;grid-template-columns:repeat(auto-fit,minmax(290px,1fr));gap:var(--dds-gap)}
.dds-blueprint .dds-weight{margin:0;padding:22px;border:0;border-radius:14px;background:var(--dds-card);box-shadow:0 0 0 1px var(--dds-soft)}
.dds-blueprint .dds-weight-poles{display:flex;justify-content:space-between;gap:16px;margin:0 0 16px;font-family:var(--display);font-size:1.12rem;font-weight:600;line-height:1.2}
.dds-blueprint .dds-weight-poles>:first-child{color:var(--dds-navy)}
.dds-blueprint .dds-weight-poles>:last-child{text-align:right;color:var(--dds-accent)}
.dds-blueprint .dds-weight-row{display:grid;grid-template-columns:1fr;gap:5px}
.dds-blueprint .dds-weight-row+.dds-weight-row{margin-top:14px}
.dds-blueprint .dds-weight-label{font-family:var(--display);font-size:.84rem;font-weight:500;letter-spacing:0;text-transform:none;color:var(--muted)}
.dds-blueprint .dds-bar{--a:50;display:grid;grid-template-columns:minmax(3.2em,calc(var(--a)*1%)) minmax(3.2em,1fr);gap:3px;min-height:30px;border:0;border-radius:999px;overflow:hidden}
.dds-blueprint .dds-bar>span{display:flex;align-items:center;padding:0 12px;font-family:var(--display);font-size:.86rem;font-weight:600;line-height:1}
.dds-blueprint .dds-bar>span:first-child{background:#9fb0bd;color:var(--ink)}
.dds-blueprint .dds-bar>span:last-child{justify-content:flex-end;background:#f6d9bf;color:var(--ink)}
.dds-blueprint .dds-weight-row.is-proposed .dds-weight-label{font-weight:600;color:var(--ink)}
.dds-blueprint .dds-weight-row.is-proposed .dds-bar{min-height:36px}
.dds-blueprint .dds-weight-row.is-proposed .dds-bar>span:first-child{background:var(--dds-navy);color:#fff}
.dds-blueprint .dds-weight-row.is-proposed .dds-bar>span:last-child{background:var(--signal);color:var(--ink)}
.dds-blueprint .dds-scores{display:grid;gap:22px;max-width:820px;margin:0;border:0}
.dds-blueprint .dds-score{--v:0;display:grid;grid-template-columns:minmax(0,1fr) auto;gap:8px 20px;align-items:baseline;padding:0;border:0}
.dds-blueprint .dds-score-name{font-family:var(--display);font-size:1.08rem;font-weight:600;line-height:1.25}
.dds-blueprint .dds-score-track{position:relative;grid-column:1/-1;grid-row:2;display:block;height:12px;border:0;border-radius:999px;background:var(--dds-gray-bg);overflow:hidden}
.dds-blueprint .dds-score-track>i{position:absolute;left:0;top:0;bottom:0;width:calc(var(--v)*10%);border-radius:999px;background:var(--dds-sage)}
.dds-blueprint .dds-score-num{grid-column:2;grid-row:1;font-family:var(--display);font-size:1.3rem;font-weight:600;line-height:1;text-align:right;letter-spacing:-.01em}
.dds-blueprint .dds-score-num small,.dds-blueprint .dds-total-num small{font-family:var(--display);font-size:.8rem;font-weight:500;letter-spacing:0;color:var(--muted)}
.dds-blueprint p.dds-score-note{grid-column:1/-1;grid-row:3;max-width:var(--dds-read);margin:0;font-size:1rem;line-height:1.5;color:var(--muted)}
.dds-blueprint .dds-total{--v:0;max-width:820px;display:grid;grid-template-columns:auto 1fr;gap:12px 34px;align-items:center;padding:clamp(22px,3vw,32px);border-radius:14px;background:var(--dds-sage-bg);color:var(--ink)}
.dds-blueprint .dds-total .dds-label{margin:0 0 6px!important;color:var(--dds-sage-ink)}
.dds-blueprint .dds-total-num{font-family:var(--display);font-size:clamp(2.8rem,6vw,4rem);font-weight:600;line-height:.95;letter-spacing:-.035em}
.dds-blueprint .dds-total-num small{font-size:1rem;color:var(--dds-sage-ink)}
.dds-blueprint .dds-total .dds-score-track{height:14px;background:rgba(255,255,255,.75)}
.dds-blueprint .dds-total .dds-score-track>i{background:var(--dds-sage)}
.dds-blueprint .dds-total-body>*+*{margin-top:14px}
.dds-blueprint .dds-verdict{display:inline-block;padding:8px 16px;border:0;border-radius:999px;font-family:var(--display);font-size:.94rem;font-weight:600;line-height:1.3;letter-spacing:0;text-transform:none}
.dds-blueprint .dds-verdict.is-proceed{background:var(--dds-sage);color:#fff}
.dds-blueprint .dds-verdict.is-pause{background:var(--dds-amber);color:var(--ink)}
.dds-blueprint .dds-verdict.is-redirect{background:var(--dds-terra);color:#fff}
.dds-blueprint .dds-table-wrap{max-width:920px;margin:0;overflow-x:auto;border:0;background:none;-webkit-overflow-scrolling:touch}
.dds-blueprint table.dds-table{width:100%;min-width:0;margin:0;border:0;border-collapse:collapse;background:none;font-family:var(--serif);font-size:1.02rem;line-height:1.5}
.dds-blueprint .dds-table caption{padding:0 0 10px;border:0;caption-side:top;text-align:left;font-family:var(--display);font-size:.92rem;font-weight:600;letter-spacing:0;text-transform:none;color:var(--dds-accent)}
.dds-blueprint .dds-table th,.dds-blueprint .dds-table td{padding:15px 22px 15px 0;border:0;border-bottom:1px solid var(--dds-soft);text-align:left;vertical-align:top;background:transparent}
.dds-blueprint .dds-table tr>:last-child{padding-right:0}
.dds-blueprint .dds-table tbody tr:last-child>*{border-bottom:0}
.dds-blueprint .dds-table thead th{padding-top:0;padding-bottom:10px;border-bottom:2px solid var(--ink);background:none;color:var(--muted);font-family:var(--display);font-size:.88rem;font-weight:600;line-height:1.35;letter-spacing:0;text-transform:none;white-space:normal}
.dds-blueprint .dds-table tbody th{width:24%;font-family:var(--display);font-size:1.02rem;font-weight:600;line-height:1.35;color:var(--ink)}
.dds-blueprint .dds-table td.is-benefit,.dds-blueprint .dds-table td.is-cost{position:relative;padding-left:20px;background:none}
.dds-blueprint .dds-table td.is-benefit::after,.dds-blueprint .dds-table td.is-cost::after{content:"";position:absolute;left:0;top:1.42em;width:9px;height:9px;border-radius:50%;background:var(--dds-sage)}
.dds-blueprint .dds-table td.is-cost::after{background:var(--dds-terra)}
.dds-blueprint .dds-table td.is-num{font-family:var(--display);font-weight:500;white-space:nowrap}
.dds-blueprint .dds-timeline{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:0;margin:0;padding:0;list-style:none}
.dds-blueprint .dds-timeline>li{position:relative;margin:0;padding:62px 24px 0 0}
.dds-blueprint .dds-timeline>li::after{content:"";position:absolute;left:0;right:0;top:21px;border-top:2px solid var(--dds-gray-bg)}
.dds-blueprint .dds-timeline>li:last-child::after{right:auto;width:44px}
.dds-blueprint .dds-timeline>li::before{content:"";position:absolute;left:0;top:0;z-index:1;width:44px;height:44px;border-radius:50%;background:var(--dds-blue-bg) no-repeat center/22px url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%232f4d63' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M6 21V4'/%3E%3Cpath d='M6 5h11l-2.5 4L17 13H6'/%3E%3C/svg%3E")}
.dds-blueprint .dds-timeline>li.is-build::before{background-color:var(--dds-amber-bg);background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%2370520f' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M12 3 3 8l9 5 9-5-9-5Z'/%3E%3Cpath d='m3 12 9 5 9-5'/%3E%3Cpath d='m3 16 9 5 9-5'/%3E%3C/svg%3E")}
.dds-blueprint .dds-timeline>li.is-review::before{background-color:var(--dds-gray-bg);background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23625e56' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Ccircle cx='11' cy='11' r='6'/%3E%3Cpath d='m20 20-4.6-4.6'/%3E%3C/svg%3E")}
.dds-blueprint .dds-timeline>li.is-decide::before{background-color:var(--dds-sage-bg);background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%233b5a42' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Ccircle cx='12' cy='12' r='9'/%3E%3Cpath d='m8 12.5 3 3 5-6'/%3E%3C/svg%3E")}
.dds-blueprint .dds-time{display:block;margin:0 0 4px;font-family:var(--display);font-size:.88rem;font-weight:600;letter-spacing:0;text-transform:none;color:var(--dds-accent)}
.dds-blueprint .dds-timeline p{margin:0;font-size:1rem;line-height:1.55}
.dds-blueprint .dds-steps{display:grid;gap:26px;max-width:780px;margin:0;padding:0;list-style:none;counter-reset:ddsstep;border:0}
.dds-blueprint .dds-steps>li{position:relative;margin:0;padding:2px 0 0 58px;border:0;counter-increment:ddsstep}
.dds-blueprint .dds-steps>li::before{content:counter(ddsstep);position:absolute;left:0;top:0;display:grid;place-items:center;width:38px;height:38px;border-radius:50%;background:var(--signal-2);font-family:var(--display);font-size:1.05rem;font-weight:600;line-height:1;letter-spacing:0;color:var(--ink)}
.dds-blueprint .dds-steps p{margin:0;font-size:1.06rem;line-height:1.6}
.dds-blueprint .dds-progress-head{display:flex;flex-wrap:wrap;align-items:baseline;gap:8px 18px;margin:0}
.dds-blueprint p.dds-progress-count{margin:0;font-family:var(--display);font-size:2.2rem;font-weight:600;line-height:1;letter-spacing:-.03em}
.dds-blueprint .dds-progress-count small{font-family:var(--display);font-size:1rem;font-weight:500;letter-spacing:0;text-transform:none;color:var(--muted)}
.dds-blueprint .dds-progress{display:flex;gap:6px;max-width:780px;margin:0;padding:0;list-style:none}
.dds-blueprint .dds-progress>*{flex:1 1 0;height:12px;margin:0;border:0;border-radius:999px;background:var(--dds-gray-bg)}
.dds-blueprint .dds-progress>.is-done{background:var(--dds-sage)}
.dds-blueprint .dds-progress>.is-unresolved{background:var(--dds-amber)}
.dds-blueprint .dds-status-list{max-width:780px;margin:0;padding:0;list-style:none;border:0}
.dds-blueprint .dds-status{display:grid;grid-template-columns:26px minmax(0,1fr) auto;gap:4px 14px;align-items:center;margin:0;padding:14px 0;border:0;border-bottom:1px solid var(--dds-soft)}
.dds-blueprint .dds-status:last-child{border-bottom:0}
.dds-blueprint .dds-status::before{content:"";width:22px;height:22px;margin:0;border:0;border-radius:50%;background:var(--dds-gray-bg) no-repeat center/12px}
.dds-blueprint .dds-status.is-done::before{background-color:var(--dds-sage);box-shadow:none;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23fff' stroke-width='3.4' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='m5 12.5 4.5 4.5L19 7'/%3E%3C/svg%3E")}
.dds-blueprint .dds-status.is-unresolved::before{border:0;background-color:var(--dds-amber);background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%2312181d' stroke-width='3.4' stroke-linecap='round'%3E%3Cpath d='M12 5v8'/%3E%3Cpath d='M12 18.5v.5'/%3E%3C/svg%3E")}
.dds-blueprint .dds-status-name{font-family:var(--display);font-size:1.08rem;font-weight:600;line-height:1.3}
.dds-blueprint .dds-status.is-pending .dds-status-name{font-weight:500;color:var(--dds-gray-ink)}
.dds-blueprint .dds-status-state{padding:4px 12px;border-radius:999px;background:var(--dds-sage-bg);font-family:var(--display);font-size:.84rem;font-weight:600;line-height:1.4;letter-spacing:0;text-transform:none;text-align:right;color:var(--dds-sage-ink)}
.dds-blueprint .dds-status.is-pending .dds-status-state{background:var(--dds-gray-bg);color:var(--dds-gray-ink)}
.dds-blueprint .dds-status.is-unresolved .dds-status-state{background:var(--dds-amber-bg);color:var(--dds-amber-ink)}
.dds-blueprint .dds-evidence{max-width:860px;padding:clamp(20px,2.8vw,30px);border:0;border-radius:14px;background:var(--dds-blue-bg)}
.dds-blueprint .dds-evidence>*+*{margin-top:14px}
.dds-blueprint .dds-evidence .dds-label{color:var(--dds-blue-ink)}
.dds-blueprint .dds-evidence .dds-field{color:var(--dds-blue-ink)}
.dds-blueprint .dds-evidence ul{max-width:var(--dds-read);margin:14px 0 0;padding:0;list-style:none}
.dds-blueprint .dds-evidence li{margin:0;padding:11px 0;border:0;border-top:1px solid rgba(47,77,99,.16);font-size:1.02rem;line-height:1.55}
.dds-blueprint .dds-kill{max-width:860px;padding:clamp(20px,2.8vw,28px);border:0;border-left:4px solid var(--dds-terra);border-radius:0 var(--dds-r) var(--dds-r) 0;background:var(--dds-terra-bg);color:var(--ink)}
.dds-blueprint .dds-kill .dds-label{color:var(--dds-terra-ink)}
.dds-blueprint .dds-kill p:not(.dds-label){font-family:var(--serif);font-size:1.14rem;line-height:1.55}
.dds-blueprint .dds-narrative{max-width:820px;margin-left:auto;margin-right:auto;padding:clamp(28px,5vw,64px) clamp(22px,5vw,72px);border:0;border-radius:16px;background:var(--dds-warm)}
.dds-blueprint .dds-narrative>*+*{margin-top:1.15em!important}
.dds-blueprint .dds-narrative p{max-width:none;font-size:1.24rem;line-height:1.7}
.dds-blueprint h3.dds-narrative-title.dds-narrative-title{max-width:18ch;margin:0!important;font-family:var(--display)!important;font-size:clamp(1.9rem,3.4vw,2.6rem)!important;font-weight:600!important;line-height:1.06!important;letter-spacing:-.03em!important}
.dds-blueprint .dds-narrative p.dds-good{padding:0 0 1.15em;border-bottom:1px solid rgba(157,79,25,.22);font-size:1.12rem;font-style:italic;line-height:1.6}
.dds-blueprint .dds-narrative .dds-good .dds-field{font-style:normal}
.dds-blueprint .dds-actions,.dds-blueprint .dds-choices{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px;margin:0;padding:0;list-style:none;border:0}
.dds-blueprint .dds-actions>li{margin:0;padding:0}
.dds-blueprint .dds-actions a{display:block;height:100%;padding:20px 22px;border-radius:14px;background:var(--dds-card);box-shadow:0 0 0 1px var(--dds-soft);text-decoration:none;font-size:1rem;line-height:1.5;color:var(--ink)}
.dds-blueprint .dds-actions a:hover,.dds-blueprint .dds-actions a:focus-visible{background:var(--signal-2);color:var(--ink)}
.dds-blueprint .dds-actions strong{display:block;margin-bottom:6px;font-family:var(--display);font-size:1.12rem;font-weight:600;line-height:1.25}
.dds-blueprint .dds-actions strong::after{content:" \2192";color:var(--dds-accent)}
.dds-blueprint .dds-choices{counter-reset:ddschoice}
.dds-blueprint .dds-choices>li{margin:0;padding:18px 20px;border:0;border-radius:var(--dds-r);background:var(--dds-gray-bg);font-size:.98rem;line-height:1.5;counter-increment:ddschoice}
.dds-blueprint .dds-choices>li::before{content:counter(ddschoice,upper-alpha);display:block;margin-bottom:6px;font-family:var(--display);font-size:.84rem;font-weight:600;color:var(--dds-accent)}
.dds-blueprint .dds-choices strong{display:block;margin-bottom:4px;font-family:var(--display);font-size:1.04rem;line-height:1.25}
.dds-blueprint .dds-colophon{clear:both;max-width:72ch;margin:clamp(40px,5vw,56px) 0 0;padding:24px 26px;border:0;border-left:4px solid var(--signal);border-radius:0 var(--dds-r) var(--dds-r) 0;background:var(--paper-2)}
.dds-blueprint.dds-blueprint p.dds-disclaimer{max-width:72ch;margin-top:clamp(40px,5vw,56px);padding-top:18px;border-top:1px solid var(--dds-soft);font-size:.92rem;line-height:1.6;color:var(--muted)}
.dds-blueprint details.dds-details{border:0;border-radius:var(--dds-r);background:var(--dds-gray-bg)}
.dds-blueprint .dds-details>summary{display:flex;justify-content:space-between;align-items:center;gap:16px;padding:16px 20px;cursor:pointer;list-style:none;font-family:var(--display);font-size:1.02rem;font-weight:600;line-height:1.4;letter-spacing:0;text-transform:none}
.dds-blueprint .dds-details>summary::-webkit-details-marker{display:none}
.dds-blueprint .dds-details>summary::after{content:"+";flex:none;display:grid;place-items:center;width:28px;height:28px;border-radius:50%;background:var(--dds-card);font-size:1.2rem;line-height:1;color:var(--dds-accent)}
.dds-blueprint .dds-details[open]>summary::after{content:"\2212"}
.dds-blueprint .dds-details-body{padding:6px 20px 22px}
.dds-blueprint .dds-details-body>*+*{margin-top:14px}
@media(max-width:860px){.dds-blueprint .dds-system{grid-template-columns:1fr;gap:44px 0}.dds-blueprint .dds-system-col li::after,.dds-blueprint .dds-system-col li::before,.dds-blueprint .dds-system-col ul::after,.dds-blueprint .dds-system-col ul::before{display:none}.dds-blueprint .dds-system-core::before,.dds-blueprint .dds-system-core::after{left:50%;right:auto;top:-40px;width:14px;height:30px;margin:0 0 0 -7px;clip-path:polygon(43% 0,57% 0,57% 62%,100% 62%,50% 100%,0 62%,43% 62%)}.dds-blueprint .dds-system-core::after{top:auto;bottom:-40px}.dds-blueprint .dds-pair{grid-template-columns:1fr}}
@media(max-width:640px){.dds-blueprint{font-size:1.06rem}.dds-blueprint .dds-flow{flex-direction:column;gap:30px}.dds-blueprint .dds-flow>li{flex:0 0 auto}.dds-blueprint .dds-flow>li+li::after{left:50%;top:-23px;margin:0 0 0 -8px;transform:rotate(90deg)}.dds-blueprint .dds-diagnosis>div{grid-template-columns:1fr}.dds-blueprint .dds-total{grid-template-columns:1fr}.dds-blueprint .dds-status{grid-template-columns:26px minmax(0,1fr)}.dds-blueprint .dds-status-state{grid-column:2;justify-self:start;text-align:left}.dds-blueprint .dds-steps>li{padding-left:52px}.dds-blueprint .dds-timeline{grid-template-columns:1fr;gap:0}.dds-blueprint .dds-timeline>li{padding:8px 0 28px 62px}.dds-blueprint .dds-timeline>li::after{left:21px;right:auto;top:0;bottom:0;width:0;border-top:0;border-left:2px solid var(--dds-gray-bg)}.dds-blueprint .dds-timeline>li:last-child::after{display:none}.dds-blueprint .dds-timeline>li:last-child{padding-bottom:0}.dds-blueprint .dds-narrative p{font-size:1.14rem}.dds-blueprint table.dds-table.is-stack thead{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}.dds-blueprint table.dds-table.is-stack,.dds-blueprint table.dds-table.is-stack tbody,.dds-blueprint table.dds-table.is-stack tr,.dds-blueprint table.dds-table.is-stack th,.dds-blueprint table.dds-table.is-stack td{display:block;width:auto}.dds-blueprint table.dds-table.is-stack tr{padding:14px 0;border-bottom:1px solid var(--dds-soft)}.dds-blueprint table.dds-table.is-stack tbody tr:last-child{border-bottom:0}.dds-blueprint table.dds-table.is-stack th,.dds-blueprint table.dds-table.is-stack td{border:0;padding:4px 0}.dds-blueprint table.dds-table.is-stack td.is-benefit,.dds-blueprint table.dds-table.is-stack td.is-cost{padding-left:20px}.dds-blueprint table.dds-table.is-stack td.is-benefit::after,.dds-blueprint table.dds-table.is-stack td.is-cost::after{top:.62em}.dds-blueprint table.dds-table.is-stack td[data-label]::before{content:attr(data-label);display:block;margin-bottom:1px;font-family:var(--display);font-size:.82rem;font-weight:600;letter-spacing:0;text-transform:none;color:var(--muted)}.dds-blueprint table.dds-table:not(.is-stack){min-width:560px}}
@media print{.dds-blueprint,.dds-blueprint *{-webkit-print-color-adjust:exact;print-color-adjust:exact}.dds-blueprint .dds-phase-title,.dds-blueprint .dds-h{break-after:avoid}.dds-blueprint .dds-panel,.dds-blueprint .dds-fig,.dds-blueprint .dds-weight,.dds-blueprint .dds-score,.dds-blueprint .dds-total,.dds-blueprint .dds-kill,.dds-blueprint .dds-evidence,.dds-blueprint .dds-status,.dds-blueprint .dds-steps>li,.dds-blueprint .dds-timeline>li,.dds-blueprint .dds-table tr,.dds-blueprint .dds-cards>*,.dds-blueprint .dds-actions>li,.dds-blueprint .dds-reflect{break-inside:avoid}.dds-blueprint .dds-table-wrap{overflow:visible}.dds-blueprint table.dds-table{min-width:0!important}.dds-blueprint .dds-details>summary::after{display:none}.dds-blueprint details.dds-details::details-content{display:block;content-visibility:visible;height:auto}.dds-blueprint a{text-decoration:none}}
.wp-site-blocks .future-stewardship,.wp-site-blocks .commons-section,.wp-site-blocks .dds-engine-page .engine-access,.wp-site-blocks [class*="-page"] .future-next[class*="-access"]{background:var(--ss-accent-soft)}
.post-page .wp-block-post-content .dds-editorial,.dds-blueprint .dds-narrative p,.dds-blueprint .dds-reflect p:not(.dds-label),.dds-blueprint blockquote.dds-rule,.dds-blueprint .dds-holds{font-family:var(--ss-serif)}
.dds-blueprint{--dds-navy:#4f7190;--dds-accent:#8d5935;--dds-card:#fff;--dds-warm:#f7f2ea;--dds-soft:#e0e5e3;--dds-blue-bg:#edf2f5;--dds-blue:#52758e;--dds-blue-ink:#3f5e76;--dds-sage-bg:#eaf0eb;--dds-sage:#648570;--dds-sage-ink:#4a6b54;--dds-amber-bg:#f7f0e4;--dds-amber:#b28a55;--dds-amber-ink:#7a5a2a;--dds-terra-bg:#f6ece8;--dds-terra:#b77d6c;--dds-terra-ink:#8a4e3e;--dds-gray-bg:#f0f1ee;--dds-gray:#a9aeab;--dds-gray-ink:#626b73;font-family:var(--display);font-size:1.03rem}
.dds-blueprint .dds-loop>li::before,.dds-blueprint .dds-flow>li::before{background:#4f7190}
.dds-blueprint .dds-flow>li.is-decision::before{background:var(--dds-amber);color:#1d2124}
.dds-blueprint .dds-flow>li.is-end::before,.dds-blueprint .dds-flow>li.is-risk::before{color:#1d2124}
.dds-blueprint .dds-verdict.is-proceed,.dds-blueprint .dds-verdict.is-redirect{color:#1d2124}
.dds-blueprint .dds-system-core .dds-label{color:#fff}
.dds-blueprint .dds-bar>span:first-child{background:#bccad5}
.dds-blueprint .dds-bar>span:last-child{background:#f0dccb}
.dds-blueprint .dds-weight-poles>:first-child{color:#3f5e76}
.dds-blueprint .dds-phase-title .dds-phase-no{background:var(--ss-accent-soft);color:var(--ss-accent-text)}
.dds-blueprint .dds-steps>li::before{background:var(--ss-accent-soft);color:var(--ss-accent-text)}
.dds-blueprint .dds-meta>div{border-left-color:var(--ss-accent)}
.dds-blueprint .dds-narrative p{font-size:1.2rem}
.dds-blueprint h3.dds-h.dds-h{font-size:1.6rem!important}
.dds-blueprint p{font-size:1.06rem}
.dds-blueprint .dds-problem{font-size:1.28rem}
.wp-site-blocks :is(.page-contents a,.dds-blueprint a,.text-link):focus-visible{outline:3px solid #52758e;outline-offset:4px}
.wp-site-blocks .dds-blueprint{--dds-gap:clamp(18px,2.4vw,26px);--dds-read:72ch;--dds-r:12px;font-size:1.0625rem;line-height:1.7}
.wp-site-blocks .dds-blueprint .dds-phase{margin-top:44px;padding-top:28px;border-top:1px solid var(--line)}
.wp-site-blocks .dds-blueprint .dds-phase h2.dds-phase-title.dds-phase-title{max-width:none;font-size:clamp(1.5rem,2.8vw,1.85rem)!important;line-height:1.25!important}
.wp-site-blocks .dds-blueprint .dds-phase-title .dds-phase-no{display:inline;background:none;color:#365f7c;padding:0;margin:0 .4em 0 0;font-size:.85em}
.wp-site-blocks .dds-blueprint h3.dds-h.dds-h{font-size:1.25rem!important;line-height:1.35!important}
.wp-site-blocks .dds-blueprint .dds-weight-poles{font-size:1rem}
.wp-site-blocks .dds-blueprint .dds-weight-label{font-size:.875rem}
.wp-site-blocks .dds-blueprint .dds-bar>span:first-child{background:#52758e;color:#fff}
.wp-site-blocks .dds-blueprint .dds-bar>span:last-child{background:#e1c39c;color:#382d21}
.wp-site-blocks .dds-blueprint .dds-narrative p,.wp-site-blocks .dds-blueprint .dds-reflect p:not(.dds-label){font-family:var(--display);font-size:1.125rem;line-height:1.8}
.wp-site-blocks .dds-blueprint .dds-narrative{padding:clamp(22px,4vw,40px);background:#fafbf9}
.wp-site-blocks .dds-blueprint .dds-verdict.is-proceed{background:#eaf2ec;color:#41654b}
.wp-site-blocks .dds-blueprint .dds-flow>li.is-end::before{background:#41654b;color:#fff}
.wp-site-blocks .dds-blueprint .dds-status.is-done .dds-status-state{background:#eaf2ec;color:#41654b}
.wp-site-blocks .dds-blueprint .dds-table caption{line-height:1.5}
.wp-site-blocks .dds-blueprint .dds-meta dt,.wp-site-blocks .dds-blueprint .dds-label{font-size:.875rem}
.wp-site-blocks .dds-blueprint .dds-weight-row:not(.is-proposed) .dds-bar>span:first-child{background:#b8cbd8;color:#252a2e}
.wp-site-blocks .dds-blueprint .dds-weight-row:not(.is-proposed) .dds-bar>span:last-child{background:#e1c39c;color:#382d21}
.wp-site-blocks .dds-blueprint .dds-weight-row.is-proposed .dds-bar>span:first-child{background:#365f7c;color:#fff}
.wp-site-blocks .dds-blueprint .dds-weight-row.is-proposed .dds-bar>span:last-child{background:#c99b63;color:#252a2e}
.post-page .wp-block-post-content .dds-blueprint-start{display:block;clear:both;height:0;margin:0!important;padding:0;border:0;scroll-margin-top:var(--dds-jump-clearance, 108px)}
.post-page .dds-phase-index{ margin: -16px 0 24px !important; max-width: 68ch; }
.post-page .dds-phase-index[hidden], .post-page .dds-phase-return[hidden]{ display: none !important; }
.post-page .dds-phase-index summary{ cursor: pointer; width: fit-content; padding: .45rem 0; font-weight: 650; }
.post-page .dds-phase-index ol{ display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 15rem), 1fr)); gap: .25rem 1rem; list-style-position: inside; padding: 0; margin: .4rem 0 0; }
.post-page .dds-phase-index li{ margin: 0; }
.post-page .dds-phase-index a{ display: inline-block; padding: .45rem .15rem; color: #3a5b71; }
.post-page .dds-phase-index, .post-page .dds-phase-target{ scroll-margin-top: 108px; }
.post-page .dds-phase-return{ position: fixed; z-index: 30; right: max(1rem, env(safe-area-inset-right)); bottom: max(1rem, env(safe-area-inset-bottom)); min-height: 44px; display: inline-flex; align-items: center; background: #293c47; color: #fff !important; padding: .55rem .85rem; border: 1px solid #fff; border-radius: .45rem; text-decoration: none !important; }
.post-page .dds-phase-index a:focus-visible, .post-page .dds-phase-return:focus-visible{ outline: 2px solid #8d5935; outline-offset: 3px; }
```
