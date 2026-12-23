"""Hub pages (Home, Chapters, Trainers, Look Up, 3D Models, Explore, Progress) and the shared tool pages,
laid out exactly as OrgChem's: site bar, crumbs, subnav, title, lede, about, scripts, page foot."""
from pagekit import fm, site, dv, back, subnav, lede, about, pagefoot, cards, join
from registry import TRAINERS, GROUPS

SUB = {
    "Trainers": [("Trainers", "Overview"), ("Question Drill", "Question Drill"), ("Spaced Review", "Spaced Review"), ("Trace the Code", "Trace the Code"), ("Mock Exams", "Mock Exams"), ("Redo Mistakes", "Redo Mistakes"),
                 ("Daily 10", "Daily 10"), ("Question Bank", "Questions"), ("Chapter Questions", "Chapter Qs"), ("Flashcard Flip", "Flip")],
    "Exam Prep": [("Exam Prep", "Overview"), ("Practice Papers", "Practice Papers"), ("Mini Papers", "Mini Papers"), ("Revision Planner", "Planner"), ("Spec Checklist", "Spec"), ("Mistake Log", "Mistake Log")],
    "Progress": [("Progress", "Overview"), ("All-Time Stats", "All Time"), ("Progress Report", "This Week"), ("Quests and Records", "Quests"), ("Badges", "Badges"), ("Weak Spots", "Weak Spots")],
    "Look Up": [("Look Up", "Overview"), ("Formula Book", "Formula Book"), ("Reference Tables", "Tables"), ("Spec Checklist", "Spec"), ("All Equations", "Formulae"), ("All Definitions", "Definitions")],
    "Explore": [("Explore", "Overview"), ("Sorting Lab", "Sorting"), ("Logic Lab", "Logic gates"), ("CPU Lab", "CPU"), ("Chapter Mind Maps", "Mind Maps"), ("Course Map", "Course Map"), ("Study Ambience", "Ambience")],
    "Chapters": [("Chapters", "All"), ("Programming Chapters", "Programming"), ("Algorithms Chapters", "Algorithms"), ("Systems Chapters", "Systems"), ("Networks Chapters", "Networks"), ("All Definitions", "Definitions"), ("All Equations", "Formulae"), ("Proof Index", "Proofs")],
}
HUB_LABEL = {"Trainers": "Trainers", "Exam Prep": "Exams", "Progress": "Progress", "Look Up": "Look Up", "Explore": "Labs", "Chapters": "Chapters"}


FREE_BOOKS = """Every book here is free from its author, publisher or university. The notes on this site are written in our own words: nothing is copied from these books, and each keeps its own licence. **PDF** opens the download itself; **Page** opens the book's home page, where the download link is.

## Big books (750 pages or more)
| Book | Good for | Licence | Get it |
|---|---|---|---|
| *Dive Into Systems* (Matthews, Newhall, Webb) | 10, 26, 28, 34, 42, 43 | CC BY-NC-ND | [Read online](https://diveintosystems.org/) |
| *An Introduction to Computer Networks* (Dordal) | 15, 37, 38, 45 | CC BY-NC-ND | [PDF](https://intronetworks.cs.luc.edu/current2/ComputerNetworks.pdf) |
| *Mathematics for Computer Science* (Lehman, Leighton, Meyer) | 19 to 22 | CC BY-NC-SA | [PDF](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook2.pdf) |
| *Introduction to Programming Using Java* (Eck) | 1 to 4, 12 (in Java) | CC BY-NC-SA | [PDF](https://math.hws.edu/eck/cs124/downloads/javanotes9-linked.pdf) |
| *Foundations of Computer Science* (Aho, Ullman) | 12 to 14, 19 to 23, 41 | Free to use, out of print | [Page](http://infolab.stanford.edu/~ullman/focs.html) |
| *Security Engineering*, 3rd edition (Anderson) | 18, 44, 45 | All rights reserved, free to read | [PDF](https://www.cl.cam.ac.uk/archive/rja14/Papers/SEv3.pdf) |
| *TCP/IP Tutorial and Technical Overview* (IBM, 2006) | 15, 37, 38 | All rights reserved, free to read | [PDF](https://redbooks.ibm.com/redbooks/pdfs/gg243376.pdf) |
| *Basic Computer Architecture* (Sarangi) | 5, 8 to 10, 27, 28, 42, 43 | CC BY-ND | [PDF](https://www.cse.iitd.ac.in/~srsarangi/archbook/archbook.pdf) |

## Python and algorithms
| Book | Good for | Licence | Get it |
|---|---|---|---|
| *Algorithmic Problem Solving with Python* (Schneider, Broschat, Dahmen) | 1, 2, 12, 13 | CC BY-SA | [PDF](https://eecs.wsu.edu/~schneidj/PyBook/swan.pdf) |
| *Think Python*, 2nd edition (Downey) | 1 to 4 | CC BY-NC | [Page](https://greenteapress.com/thinkpython2) |
| *Algorithms* (Erickson) | 22, 25, 29 to 31, 39, 40 | CC BY | [PDF](https://jeffe.cs.illinois.edu/teaching/algorithms/book/Algorithms-JeffE.pdf) |
| *Open Data Structures* (Morin) | 12, 23, 24 | CC BY | [Page](https://opendatastructures.org/) |
| *Database Design*, 2nd edition (Watt, Eng) | 16 | CC BY | [Page](https://collection.bccampus.ca/textbooks/database-design-2nd-edition-bccampus-96) |

## Systems
| Book | Good for | Licence | Get it |
|---|---|---|---|
| *Operating Systems: Three Easy Pieces* (Arpaci-Dusseau) | 11, 32 to 36 | Free chapters, no licence stated | [Page](https://pages.cs.wisc.edu/~remzi/OSTEP/) |
| *Think OS* (Downey) | 26, 32 to 36 | CC BY-NC | [PDF](http://greenteapress.com/thinkos/thinkos.pdf) |
| *The Little Book of Semaphores* (Downey) | 35 | CC BY-NC-SA | [Page](https://greenteapress.com/wp/semaphores/) |
| *Computer Organization with ARM64* (Bergmann) | 10, 27, 28 | CC BY-NC | [Page](https://rdw.rowan.edu/textbooks/2) |

## Theory and cryptography
| Book | Good for | Licence | Get it |
|---|---|---|---|
| *Introduction to Theory of Computation* (Maheshwari, Smid) | 17, 41 | CC BY-SA | [PDF](https://cglab.ca/~michiel/TheoryOfComputation/TheoryOfComputation.pdf) |
| *Foundations of Computation* (Critchlow, Eck) | 9, 17, 19, 41 | CC BY-NC-SA | [PDF](https://math.hws.edu/FoundationsOfComputation/FoundationsOfComputation_2.3.2_8.5x11.pdf) |
| *Theory of Computation* (Hefferon) | 17, 40, 41 | CC BY-SA | [Page](https://jheffero.w3.uvm.edu/computation) |
| *Introduction to Theoretical Computer Science* (Barak) | 40, 41, 45 | CC BY-NC-ND | [Page](https://introtcs.netlify.com/public/) |
| *The Joy of Cryptography* (Rosulek) | 45 | CC BY-NC-SA | [Page](https://open.umn.edu/opentextbooks/textbooks/the-joy-of-cryptography) |

## Courses and practice
| Resource | Good for | Licence |
|---|---|---|
| [Isaac Computer Science](https://www.isaaccomputerscience.org/topics/a_level) | All A-level chapters | Open Government Licence |
| [OpenDSA](https://opendsa-server.cs.vt.edu/home/books) | Data structures and algorithms with visualisations | Open source |
| [MIT 6.006 Introduction to Algorithms](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/) | 22 to 25, 29, 31 | CC BY-NC-SA |
| [MIT 6.1810 Operating System Engineering](https://ocw.mit.edu/courses/6-1810-operating-system-engineering-fall-2023) | 32, 34 to 36, 44 | CC BY-NC-SA |
| [Nand to Tetris](https://www.nand2tetris.org/) | 8 to 10, 27, 28 | CC BY-NC-SA |"""


def tool_page(title, hub, lede_txt, scripts, about_txt=None, extra_css=("oc-tool",), tags=("oc/study-tools",), sub=None, body_after=""):
    sub_items = SUB.get(sub or hub)
    label_for = dict(sub_items).get(title) if sub_items else None
    return join(
        fm(["oc-wide"] + list(extra_css) + ["oc-site"], list(tags)),
        site(hub),
        back([["00 Home", "⌂ Home"], [hub, HUB_LABEL.get(hub, hub)], [None, title]]),
        subnav(sub_items, label_for or "") if sub_items else "",
        f"# {title}",
        lede(lede_txt),
        about(about_txt) if about_txt else "",
        *scripts,
        body_after,
        pagefoot([(hub, f"← Back to {HUB_LABEL.get(hub, hub)}"), ("00 Home", "⌂ Home")]))


def hub_page(name, lede_txt, blocks, css=("oc-hub",)):
    sub_items = SUB.get(name)
    return join(
        fm(["oc-wide", "oc-site"] + list(css), ["oc/hub"]),
        site(name),
        back([["00 Home", "⌂ Home"], [None, name]]),
        subnav(sub_items, sub_items[0][1]) if sub_items else "",
        f"# {name}",
        lede(lede_txt),
        *blocks,
        pagefoot([("00 Home", "⌂ Home")]))


def hub_page_tab(hub, label, title, lede_txt, blocks):
    sub_items = SUB.get(hub)
    return join(
        fm(["oc-wide", "oc-site", "oc-hub"], ["oc/hub"]),
        site(hub),
        back([["00 Home", "⌂ Home"], [hub, HUB_LABEL.get(hub, hub)], [None, title]]),
        subnav(sub_items, label),
        f"# {title}",
        lede(lede_txt),
        *blocks,
        pagefoot([(hub, f"← All chapters"), ("00 Home", "⌂ Home")]))


def trainer_cards(group):
    return cards([[t[1], t[2], t[3]] for t in TRAINERS if t[4] == group])


def pages(S):
    """S: stats dict. Returns {path: markdown}."""
    out = {}
    nch = S["chapters"]
    out["00 Home.md"] = join(
        fm(["oc-dash", "oc-site", "oc-home"], ["oc/home"]),
        site(None),
        dv("decks", raw="{silent: true}"), dv("zhome"),
        "## Exam countdown and weak spots\n" + dv("countdown"),
        "## Everything in CompSci\n" + cards([["Chapters", "📚", f"{nch} chapters, A-level to Year 3"], ["Trainers", "🎯", f"{len(TRAINERS)} trainers · {S['drill']:,} drill questions"], ["Explore", "🧭", "Sorting, logic and CPU labs"], ["Exam Prep", "📝", f"{S['papers']} papers, {S['minis']} mini papers"],
                                ["Look Up", "🔎", "Formula book, tables, free books"], ["Progress", "🏆", "Level, badges, quests"]]))
    out["Chapters.md"] = hub_page("Chapters", f"All {nch} chapters, from A-level (AQA and OCR) through the first, second and third years of a computer science degree. Open one to read its notes, work through its proofs and traces, and test yourself.", [
        dv("chapters", {"parts": S["parts"]}),
        "## Across all chapters\n" + cards([["All Definitions", "📖", f"{S['defs']:,} definitions"], ["All Equations", "🧮", f"{S['eqns']} formulae"], ["Proof Index", "✍️", f"{S['derivs']} proofs and derivations"],
                                           ["Formula Book", "📒", "Every formula you're given"]])])
    BR = {
        "Programming": ("Writing, testing and reasoning about programs, from first Python to what no program can do.", [["A-level", 0, 0, [1, 2, 3, 4, 17, 18]], ["University Year 1", 0, 0, [19, 20, 26]], ["University Year 3", 0, 0, [40, 41]]]),
        "Algorithms": ("Data structures, algorithms and the maths that measures them.", [["A-level", 0, 0, [12, 13, 14, 16]], ["University Year 1", 0, 0, [21, 22, 23, 24, 25]], ["University Year 2", 0, 0, [29, 30, 31]], ["University Year 3", 0, 0, [39, 40]]]),
        "Systems": ("How computers work, from bits and gates to operating systems and multicore chips.", [["A-level", 0, 0, [5, 6, 8, 9, 10, 11]], ["University Year 1", 0, 0, [26, 27, 28]], ["University Year 2", 0, 0, [32, 33, 34, 35, 36]], ["University Year 3", 0, 0, [42, 43, 44]]]),
        "Networks": ("Moving data between machines, keeping it safe, and getting many machines to agree.", [["A-level", 0, 0, [7, 15]], ["University Year 2", 0, 0, [37, 38]], ["University Year 3", 0, 0, [45, 46]]]),
    }
    for name, (txt, parts) in BR.items():
        out[f"{name} Chapters.md"] = hub_page_tab("Chapters", name, f"{name}", txt, [dv("chapters", {"parts": parts})])
    out["Trainers.md"] = hub_page("Trainers", f"{len(TRAINERS)} trainers, at least ten for each way of revising, plus the question banks. The drills hold {S['drill']:,} generated questions with typed answers: numbers, binary, hex, lists and program output are all checked properly.", [
        dv("zbig", {"items": [["Spaced Review", "cards", "Flashcards", f"{S['cards']:,} cards with spaced review"], ["Question Bank", "target", "Question bank", f"{S['qbank']:,} exam-style questions, auto-marked"],
                               ["Question Drill", "calc", "Problems", f"{S['drill']:,} questions, checked properly"], ["Practice Papers", "paper", "Papers", f"{S['papers']} papers, {S['minis']} mini papers"]]}),
        "## More ways in\n" + cards([["Question Drill", "🔢", f"{S['drill']:,} questions, every chapter"], ["Spaced Review", "🔁", "Formulae, definitions and misses, spaced"], ["Mock Exams", "⏱️", "Timed, auto-marked, grade estimate"],
                              ["Trace the Code", "🐍", "Predict what Python prints"], ["Redo Mistakes", "♻️", "Everything you got wrong, spaced out"]]),
        *[f"## {g}\n> [!lede]\n> {d}\n\n" + trainer_cards(g) for g, d in GROUPS]])
    out["Look Up.md"] = hub_page("Look Up", "Reference pages for when you need a formula, a value or a definition quickly.", [
        cards([["Formula Book", "📒", "Key results from every level"], ["Reference Tables", "📊", "Powers of 2, ASCII, Big-O, ports"], ["Spec Checklist", "✅", "Course spec + notes, red/yellow/green"],
               ["All Equations", "🧮", "Every formula, searchable"], ["All Definitions", "📖", "Every definition, searchable"], ["Proof Index", "✍️", "Every proof by chapter"],
               ["Command Words", "🗝️", "What each exam word asks"], ["Free Books", "📚", "Free textbooks to read alongside"], ["Search", "🔎", "Search the whole site"]])])
    out["Explore.md"] = hub_page("Explore", "Hands-on labs: watch algorithms run, build circuits that work, and step a processor one register at a time.", [
        dv("zbig", {"items": [["Sorting Lab", "bars", "Sorting visualiser", "Six algorithms, step by step, beside their Python"], ["Logic Lab", "gate", "Logic gate builder", "Wire up gates, get the truth table, solve 10 builds"],
                               ["CPU Lab", "chip", "CPU simulator", "Write assembly, watch fetch, decode, execute"]]}),
        "## Big picture\n" + cards([["Chapter Mind Maps", "🕸️", "Each chapter on one page"], ["Course Map", "🗺️", f"How the {nch} chapters build on each other"]]),
        "## Your space\n" + cards([["Study Ambience", "🌙", "Calm full-screen focus mode"], ["Look and Feel", "🎨", "Accent colour, text size, width"]])],
        css=("oc-hub", "oc-explore"))
    out["Progress.md"] = hub_page("Progress", "Your level, quests, badges and the numbers behind them.", [
        dv("syncnote"), dv("decks", raw="{silent: true}"), dv("zprog"),
        "## Level, quests and trophies\n" + dv("game", raw='{panel: "overview"}'),
        "## Revision tools\n" + dv("revstats"), dv("xmark", raw="{summary: true}"),
        cards([["All-Time Stats", "📈", "Everything, all time"], ["Quests and Records", "🗺️", "Quests and bests"], ["Badges", "🏅", "Bronze to diamond"], ["Weak Spots", "🔥", "Where marks are lost"],
               ["Progress Report", "📊", "This week vs last"], ["Focus Timer", "⏱️", "Timed sessions"]])])
    out["Practise.md"] = join(fm(["oc-wide", "oc-site", "oc-hub"], ["oc/hub"]), site("Trainers"), back([["00 Home", "⌂ Home"], [None, "Practise"]]), "# Practise", lede("Moved: everything is on the Trainers page."), cards([["Trainers", "🎯", "Open Trainers"]]))

    T = "08 Study Tools/"
    keys = dv("keys")
    out[T + "Question Bank.md"] = tool_page("Question Bank", "Trainers", f"{S['qbank']:,} exam-style questions across all {nch} chapters · multiple choice, written answers and generated problems",
                                            [dv("qbank"), keys], "Filter by chapter, type and level, type your answer and press Mark my answer: answers are auto-marked against the mark scheme (the final answer is checked properly and correct working earns the method marks), and you can change the mark or mark it yourself. Your marks feed [[Weak Spots]] and the [[Progress Report]]. Questions you drop marks on come back sooner.")
    out[T + "Chapter Questions.md"] = tool_page("Chapter Questions", "Trainers", f"{S['chq']:,} practice questions from every chapter, auto-marked", [dv("chq")],
                                                "Every chapter's Practice Questions in one place: written questions and worked questions with full solutions. Pick a chapter, type an answer and it is marked against the mark scheme.")
    out[T + "Daily 10.md"] = tool_page("Daily 10", "Trainers", "Ten mixed questions a day from every trainer, weighted to your weak chapters", [dv("daily"), keys],
                                       "The same ten all day, so you can stop and come back. Wrong answers go into your [[Trainer Mistakes Deck]]. Finishing it every day builds your streak and Daily 10 badges.")
    out[T + "Mock Exams.md"] = tool_page("Mock Exams", "Trainers", "Pick chapters and a length, sit it against the clock, then it is auto-marked with a grade estimate", [dv("mock"), keys],
                                         "Built from the Question Bank. Every mark can be changed or self-marked. Leaving the page keeps your place.")
    out[T + "Redo Mistakes.md"] = tool_page("Redo Mistakes", "Trainers", "Every question you got wrong in the trainers, banks, chapter questions and papers", [dv("redo"), keys],
                                            "A mistake comes back the day after you made it. Get it right and it comes back 3 days later; get it right again and it is cleared.")
    out[T + "Spaced Review.md"] = tool_page("Spaced Review", "Trainers", "Formulae, definitions and every question you missed, on one spaced schedule", [dv("srs"), keys],
                                            "Say the answer, check it, then rate how well you knew it. Good answers come back later and weak ones sooner.")
    out[T + "Glossary Quiz.md"] = tool_page("Glossary Quiz", "Trainers", f"{S['defs']:,} definitions from all {nch} chapters · read the definition, type the term", [dv("glossary"), keys],
                                            "Spelling slips and British/US spellings still count. Close answers get half credit. Switch to *multiple choice* for a quicker round. Terms you miss come back more often.")
    out[T + "Mini Papers.md"] = tool_page("Mini Papers", "Exam Prep", f"{S['minis']} mini papers: 30 minutes, 30 marks, each from one level (A-level Paper 1, A-level Paper 2, Year 1, 2 or 3)", [dv("mini")],
                                          "Pick a paper and start the clock. When you finish, each answer is auto-marked against the mark scheme: tick or untick any mark point to change it, or switch to self-marking and award the marks yourself.", tags=("oc/study-tools",))
    out[T + "Revision Planner.md"] = tool_page("Revision Planner", "Exam Prep", "A day-by-day plan to your exam date", [dv("planner")])
    out[T + "Spec Checklist.md"] = tool_page("Spec Checklist", "Exam Prep", f"Two checklists: the **Course spec** ({S['spec']} learning outcomes) and the **Notes spec** (every section of the notes, with its key points)", [dv("spec")],
                                             "Rate each line *Not yet*, *Shaky* or *Got it*. Open a block to see its points, use *read* to jump to that section of the notes, and *practise* to open the Question Bank on that chapter. Your ratings are saved separately for each tab.")
    out[T + "All-Time Stats.md"] = tool_page("All-Time Stats", "Progress", "Everything you have done, all time", [dv("decks", raw="{silent: true}"), dv("game", raw="{silent: true}"), dv("zprog", {"all": True}), "## Your year, bests and chapters\n" + dv("alltime")])
    out[T + "Progress Report.md"] = tool_page("Progress Report", "Progress", "This week against last week", [dv("decks", {"silent": True}), dv("progress")])
    out[T + "Quests and Records.md"] = tool_page("Quests and Records", "Progress", "Weekly quests, personal bests and records", [dv("decks", raw="{silent: true}"), dv("game", raw='{panel: "quests"}')])
    out[T + "Badges.md"] = tool_page("Badges", "Progress", "Bronze, silver, gold, platinum and diamond, then prestige", [dv("decks", {"silent": True}), dv("badges")])
    out[T + "Weak Spots.md"] = tool_page("Weak Spots", "Progress", "Where you lose marks, from your papers, trainers, recall checks and mistake log", [dv("heatmap")],
                                         "Red is weakest, grey has no data yet. *Focus next* combines every measure, with buttons to practise that chapter or open its level drill. *Weakest question types* comes from the drills, so you can see exactly which kind of question costs you marks. Click any chapter to open its notes.")
    out[T + "Focus Timer.md"] = tool_page("Focus Timer", "Progress", "Timed focus sessions that count towards your level", [dv("focus")])
    out[T + "Study Plan.md"] = tool_page("Study Plan", "Exam Prep", "What to do next, chapter by chapter", [dv("plan")])
    out[T + "Free Books.md"] = tool_page("Free Books", "Look Up", "Free, legal textbooks that go with these notes", [FREE_BOOKS])
    out[T + "Search.md"] = tool_page("Search", "Look Up", "Search chapters, definitions, formulae, trainers and papers", [dv("search")])
    out[T + "Study Tools.md"] = tool_page("Study Tools", "Trainers", "Every tool on one page", [cards([[t[1], t[2], t[3]] for t in TRAINERS])])
    E = "06 Exam Prep/"
    out[E + "Exam Prep.md"] = join(
        fm(["oc-wide", "oc-site"], ["oc/exam-prep"]), site("Exam Prep"), back([["00 Home", "⌂ Home"], [None, "Exam Prep"]]), subnav(SUB["Exam Prep"], "Overview"),
        "# Exam Prep", lede(f"{S['papers'] - nch} full practice papers (A-level and university years 1–3), a paper for every chapter, and {S['minis']} mini papers, all with mark schemes"),
        about("Type your answers straight into any paper: each part is auto-marked against the mark scheme, you can change any mark, and the total fills itself in. Press Save to log it here (or tick the next Redo box and type your score by hand). Then log what you dropped in the [[Mistake Log]]: it rebuilds the [[Missed Topics Deck]] automatically."),
        cards([["Practice Papers", "📄", f"{S['papers']} papers + mark schemes"], ["Mini Papers", "⏱️", f"{S['minis']} papers, 30 min, 30 marks"], ["Mock Exams", "🕐", "Pick chapters + length, grade estimate"],
               ["Revision Planner", "🗓️", "Daily plan to a goal date"], ["Spec Checklist", "✅", "Course spec + notes"], ["Formula Book", "📒", "Use it in every paper"]]),
        dv("decks", raw="{silent: true}"), dv("xmark", raw="{summary: true}"), dv("exam-prep", {"papers": "all"}),
        "## Decks\n- [[Missed Topics Deck]] – from your mistakes\n- [[Weekly Interleaved Deck]] – a new mix of chapters every week\n- [[Trainer Mistakes Deck]] – from the trainers",
        pagefoot([("00 Home", "⌂ Home")]))
    out[E + "Practice Papers.md"] = tool_page("Practice Papers", "Exam Prep", f"{S['papers']} papers written for this course, each with a full mark scheme", [dv("grades", raw="{summary: true}"), S["paper_list"]],
                                          "A-level papers are 100 marks in 2 hours 30 minutes: Paper 1 covers programming, data structures, algorithms and theory, and Paper 2 covers computer systems. They mix AQA and OCR content, so check your own specification for what you can skip. University papers are 80 marks, 2 hours. Chapter papers (CH01–CH46) test one chapter each. Type your working into the answer boxes: each part is auto-marked against the mark scheme and you can change any mark.", extra_css=(), tags=("oc/exam-prep",))
    out[E + "Mistake Log.md"] = tool_page("Mistake Log", "Exam Prep", "After marking a paper, add one line per dropped mark. Each mistake becomes a flashcard in the [[Missed Topics Deck]], together with related cards from that chapter.", [dv("mistakes")], extra_css=(), tags=("oc/exam-prep",))
    out[E + "Missed Topics Deck.md"] = tool_page("Missed Topics Deck", "Exam Prep", "Flashcards built from your Mistake Log", [dv("decks", {"make": "missed"})], extra_css=(), tags=("oc/exam-prep",))
    out[E + "Weekly Interleaved Deck.md"] = tool_page("Weekly Interleaved Deck", "Exam Prep", "A new mix of chapters every week", [dv("decks", {"make": "interleaved"})], extra_css=(), tags=("oc/exam-prep",))
    out[E + "Trainer Mistakes Deck.md"] = tool_page("Trainer Mistakes Deck", "Exam Prep", "Flashcards from everything you got wrong in the trainers", [dv("decks", raw='{make: "trainer"}')], extra_css=(), tags=("oc/exam-prep",))
    X = "09 Explore/"
    ex = dict(extra_css=("oc-tool", "oc-explore"), tags=("oc/explore",))
    out[X + "Sorting Lab.md"] = tool_page("Sorting Lab", "Explore", "Watch six sorting algorithms move real data, one comparison at a time, with the Python line that is running.", [dv("sortlab")],
                                    "Press **Play**, or use the arrow keys to step. Colours: amber bars are being compared, red bars are moving, green bars are in their final place. **Race** runs every algorithm on the same data and counts the work, so you can see why O(n log n) wins. Type your own list to check homework or an exam trace. Goes with [[13 Source Notes|chapter 13]] and [[25 Source Notes|chapter 25]].", **ex)
    out[X + "Logic Lab.md"] = tool_page("Logic Lab", "Explore", "Build logic circuits that really work: drag gates, join them with wires and flip the switches.", [dv("gatelab")],
                                    "Tap a gate in the tray to add it, then drag it into place. To wire, tap an output dot (right side) and then an input dot (left side). Tap a switch to flip it; tap a wire to remove it. The truth table and Boolean expression update as you build. **Builds** gives you ten target truth tables to match. Feedback loops work too: load the SR latch to see a circuit remember. Goes with [[08 Source Notes|chapter 8]], [[09 Source Notes|chapter 9]] and [[27 Source Notes|chapter 27]].", **ex)
    out[X + "CPU Lab.md"] = tool_page("CPU Lab", "Explore", "A small processor you can program: write assembly, then watch each instruction being fetched, decoded and executed.", [dv("cpulab")],
                                    "The instruction set is the Little Man Computer style used at A-level. Pick an example or write your own, press **Assemble**, then **Step** through each stage or **Run**. `BRZ` branches when the accumulator is 0; `BRP` branches when it is 0 or more. Values can be from −999 to 999. Goes with [[10 Source Notes|chapter 10]] and [[28 Source Notes|chapter 28]].", **ex)
    out[X + "Chapter Mind Maps.md"] = tool_page("Chapter Mind Maps", "Explore", "Each chapter as a mind map built from its Simple Notes, with links to the chapters it connects to.", [dv("mindmap")], **ex)
    out[X + "Study Ambience.md"] = tool_page("Study Ambience", "Explore", "A calm full-screen focus mode", [dv("ambience")], **ex)
    out[X + "Look and Feel.md"] = tool_page("Look and Feel", "Explore", "Accent colour, text size and page width", [dv("looks")], **ex)
    out[X + "Course Map.md"] = tool_page("Course Map", "Explore", "How the chapters build on each other, from A-level to the third year of a degree.", [S["course_map"]], **ex)
    # trainer pages
    TR = T + "Trainers/"
    for k, page, icon, desc, grp, script in TRAINERS:
        if script != "trainer":
            continue
        n = S["tr_counts"].get(k, 0)
        out[TR + page + ".md"] = tool_page(page, "Trainers", f"{desc} · {n:,} in the pool · {grp}", [dv("trainer", {"id": k}), keys], S["tr_about"].get(k, ""))
    out[TR + "Step-by-Step Walkthroughs.md"] = tool_page("Step-by-Step Walkthroughs", "Trainers", f"Worked problems from all {nch} chapters, revealed a step at a time · Understanding", [dv("walk")],
        "Read the question, then think about each prompt before you reveal the step. Try the whole question yourself first if you can: press *Show the answer only* to check. Mark each walkthrough as *Got it* or *Again* and the ones you found hard come back first.")
    return out
