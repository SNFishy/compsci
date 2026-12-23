# CompSci

A computer science revision app from A-level (AQA 7517 and OCR H446 together) to the third year of a university degree, in the same family as Maths, AstroPhys, OrgChem and EngRev. All code is Python.

- 46 chapters: 18 A-level, 10 Year 1, 10 Year 2, 8 Year 3
- Three labs: sorting visualiser, logic gate builder, CPU simulator
- 45,000+ generated drill questions with typed answers (numbers, binary, hex, lists, program output)
- 1,836-question bank, 70 practice papers, a paper for every chapter, 240 mini papers, all auto-marked
- 46 trainers, 3,836 flashcards, spaced review, planner, badges, dark mode, offline use

It is a static site: turn on GitHub Pages for the `main` branch (root folder). To try it locally run `python3 -m http.server 8000` and open http://localhost:8000.

## Desktop app
Windows and Mac downloads are on the [compsci-desktop release](https://github.com/SNFishy/compsci/releases/tag/compsci-desktop). The source is `src/desktop/`, and `.github/workflows/desktop.yml` rebuilds it whenever the site changes.

To rebuild (Python 3, no extra packages): `cd src && python3 build.py /tmp/compsci-site && sh tools/publish.sh`. Check content with `python3 src/tools/check.py` (needs Node). The chapter format is described in `AUTHORING.md`.

Notes and questions are original. The Free Books page lists open textbooks to read alongside, each under its own licence. Code font: JetBrains Mono (SIL Open Font License).
