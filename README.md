# Dialectic and Deconstruction Solutions (DDS)

<img src="assets/dds-acorn.png" alt="The DDS acorn" width="120">

Run any complex problem, any proposed solution, or any solution already in use through the DDS Engine v12.0 and receive a complete 8-phase blueprint: problem framing, deconstruction to a viable upstream entry point, the dialectic tensions in play, a mechanism with a feasibility check, a readiness audit, a narrative synthesis, component status, and a menu of next steps.

DDS was created by William Hambleton Bishop, MA, LPC, LMFT. The method, the book, and a library of published blueprints are at https://solvesomething.com.

## How to use it

Type `/run-dds` followed by the problem, or write "Run DDS on ..." in any chat.

- A problem: `Run DDS on the shortage of affordable childcare in our county.`
- A solution to test: `Run DDS on this proposal: a four-day school week to cut district costs.`
- A solution already in use: `Run DDS on our city's 2023 camping ban. It took effect in March 2023; here is what changed and the sources I have.`
- With nothing after the command, DDS asks what problem you would like to work on.

After the blueprint, choose from the Phase 8 menu: publish, solve the next component, revise a phase, ask questions, or start fresh.

## What you get

- The complete eight-phase blueprint in the chat, opened by a short editorial, with tables and a diagram built from the analysis.
- On request, the same blueprint as a self-contained styled page. Say "make the page" after a run.
- Once started, DDS stays on for the conversation. Say "Exit DDS" to leave.

## What is inside

One skill, `run-dds`, with these files:

- The DDS Engine v12.0 and the Unified Master Knowledge Base v12.0, which are the method.
- The Visual Blueprint Output specification and a page template, which govern the HTML export.
- `assets/dds-blueprint.css`, the stylesheet for the exported page. It uses system fonts and loads nothing from the internet.
- `scripts/build_export.py`, which wraps a finished blueprint into one self-contained HTML file.
- `scripts/check_export.py`, which checks that file's structure.

Both scripts use only the Python standard library. They read and write local files in the working folder, make no network requests, and collect no data. The plugin has no connectors and no outside services, stores nothing, and runs inside your own Claude plan. When a problem turns on current facts, Claude may use its own web search if you have it turned on.

## License

Free for individual and non-commercial use: personal, relational, educational, and exploratory work. Organizational and commercial use requires a separate license. Contact williamhambletonbishop@gmail.com.

Support: https://solvesomething.com/support/
