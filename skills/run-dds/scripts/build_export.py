"""Build a DDS blueprint export from one HTML body. Standard library only. No network access.

The body is the <div class="dds-blueprint">...</div> fragment written to the
SolveSomething class contract in references/visual-blueprint-output.md.

  Standalone page (default): inlines assets/dds-blueprint.css and adds the
  title, the DDS Editorial paragraph, a phase menu and the colophon.

      python3 build_export.py body.html --title "..." --editorial editorial.txt -o blueprint.html

  SolveSomething WordPress fragment: the editorial paragraphs, a small style
  block for the phase summary boxes, then the body. No colophon.

      python3 build_export.py body.html --wordpress --editorial editorial.txt -o post-body.txt

Both run the structural checks in check_export.py and report the result.
"""
from pathlib import Path
from html import escape
import argparse, sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import check_export  # noqa: E402

PHASES = ["Problem framing", "Deconstruction", "Dialectics", "Mechanism",
          "Readiness and audit", "Narrative synthesis", "Component status", "Reader choices"]

COLOPHON = ("This blueprint was produced with Dialectic and Deconstruction Solutions (DDS), "
            "a method created by William Hambleton Bishop. The method, the book, and a library "
            "of published blueprints are free at "
            '<a href="https://solvesomething.com/">SolveSomething.com</a>.')

SUMMARY_MARK = "/* phase summary box"


def summary_css(css):
    i = css.find(SUMMARY_MARK)
    j = css.find("/* ---- blueprint components ---- */")
    return css[i:j].strip() if i >= 0 and j > i else ""


def absolute_links(body):
    # Site-relative links only resolve on SolveSomething; make them absolute for a standalone page.
    return body.replace('href="/', 'href="https://solvesomething.com/')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("body", type=Path)
    ap.add_argument("-o", "--out", type=Path, required=True)
    ap.add_argument("--title", default="Dialectic and Deconstruction Solutions (DDS) blueprint")
    ap.add_argument("--editorial", type=Path, help="plain-text file holding the one DDS Editorial paragraph")
    ap.add_argument("--wordpress", action="store_true", help="emit the SolveSomething Single Posts fragment")
    ap.add_argument("--fictional", action="store_true", help="the case uses fictional inputs")
    ap.add_argument("--no-check", action="store_true")
    a = ap.parse_args()

    body = a.body.read_text(encoding="utf-8").strip()
    css = (HERE.parent / "assets" / "dds-blueprint.css").read_text(encoding="utf-8")
    editorial = a.editorial.read_text(encoding="utf-8").strip() if a.editorial else ""

    failures = [] if a.no_check else check_export.check(body, a.fictional)

    if a.wordpress:
        parts = []
        if editorial:
            parts.append("<p><strong>DDS Editorial</strong></p>\n<p>" + escape(editorial) + "</p>")
        parts.append("<style>" + summary_css(css) + "</style>")
        parts.append(body)
        out = "\n".join(parts) + "\n"
    else:
        nav = "".join('<a href="#phase-%d">%d. %s</a>' % (i, i, n) for i, n in enumerate(PHASES, 1))
        ed = ('<p class="dds-page-editorial"><strong>DDS Editorial</strong>' + escape(editorial) + "</p>") if editorial else ""
        out = (
            '<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width,initial-scale=1">\n'
            "<title>" + escape(a.title) + "</title>\n<style>\n" + css + "\n</style>\n</head>\n<body>\n"
            '<div class="wp-site-blocks"><main class="post-page dds-page">\n'
            '<p class="dds-page-kicker">Dialectic and Deconstruction Solutions (DDS) blueprint</p>\n'
            '<h1 class="dds-page-title">' + escape(a.title) + "</h1>\n" + ed + "\n"
            '<nav class="dds-page-nav" id="dds-reading-phases" aria-label="Phases">' + nav + "</nav>\n"
            '<div class="wp-block-post-content entry-content">\n' + absolute_links(body) + "\n</div>\n"
            '<p class="dds-page-colophon">' + COLOPHON + "</p>\n"
            "</main></div>\n</body>\n</html>\n"
        )
    a.out.write_text(out, encoding="utf-8")
    kind = "WordPress fragment" if a.wordpress else "standalone page"
    print("Wrote %s: %s (%d bytes)" % (kind, a.out, len(out.encode("utf-8"))))
    if a.no_check:
        print("Structural checks skipped.")
    elif failures:
        print("CHECKS FAILED: " + ", ".join(failures))
        raise SystemExit(1)
    else:
        print("PASS - structural checks only. Verify link relevance and rendered layout separately.")


if __name__ == "__main__":
    main()
