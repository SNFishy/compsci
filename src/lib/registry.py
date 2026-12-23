"""The trainers: at least 10 for each way of revising. k = activity kind logged to _Data/activity.json."""

GROUPS = [
    ("Recall", "Get definitions, formulae, standard results and notation to come back instantly."),
    ("Understanding", "Explain, connect, sort and sequence the ideas, and follow proofs."),
    ("Problem Solving", "Generated questions with typed answers: traces, conversions, schedules, subnets, page faults and code output, all checked properly."),
    ("Exam Practice", "Exam-style questions, papers and mark schemes."),
]

# (k, page, icon, short description, group, script)
# script: "trainer" = the generic engine with _Data/tr/<k>.json; anything else is an existing OrgChem tool page.
TRAINERS = [
    # ---- Recall
    ("t-flip", "Flashcard Flip", "🃏", "Every card, think then flip", "Recall", "trainer"),
    ("glossary", "Glossary Quiz", "🔤", "Definition → term, typed", "Recall", "glossary"),
    ("t-define", "Define It", "📖", "Term → write the definition", "Recall", "trainer"),
    ("t-eqrecall", "Formula Recall", "🧮", "Name → pick the formula or law", "Recall", "trainer"),
    ("t-symbols", "Notation", "🔣", "What each symbol means", "Recall", "trainer"),
    ("t-results", "Big-O and Key Facts", "📋", "Costs, ports, powers of two, laws", "Recall", "trainer"),
    ("t-exact", "Quick Conversions", "✨", "Binary, hex and denary against yourself", "Recall", "trainer"),
    ("t-cloze", "Fill the Gap", "✏️", "Type the missing word", "Recall", "trainer"),
    ("t-tf", "True or False", "⚖️", "Quick-fire statements", "Recall", "trainer"),
    ("t-speed", "Speed Round", "⚡", "As many as you can in 60 s", "Recall", "trainer"),
    # ---- Understanding
    ("t-why", "Explain Why", "🧠", "Written explanations, auto-marked", "Understanding", "trainer"),
    ("t-concept", "Concept Check", "💡", "Multiple choice on the ideas", "Understanding", "trainer"),
    ("t-oddone", "Odd One Out", "🧩", "Which doesn't belong, and why", "Understanding", "trainer"),
    ("t-classify", "Sort It", "🗂️", "Put each item in its group", "Understanding", "trainer"),
    ("t-order", "Put It in Order", "🔢", "Processes and protocols in order", "Understanding", "trainer"),
    ("t-cause", "If This, Then That", "🔗", "What follows from this?", "Understanding", "trainer"),
    ("t-mistake", "Spot the Mistake", "🔍", "Fix the wrong statement", "Understanding", "trainer"),
    ("t-method", "Pick the Tool", "🧭", "Which algorithm or structure fits?", "Understanding", "trainer"),
    ("t-derive", "Build the Proof", "✍️", "Put each proof or trace in order", "Understanding", "trainer"),
    ("t-teach", "Teach It Back", "🗣️", "Explain a topic in your own words", "Understanding", "trainer"),
    ("t-gaps", "Proof Gaps", "🕳️", "Fill the missing step", "Understanding", "trainer"),
    ("walk", "Step-by-Step Walkthroughs", "👣", "Worked problems, a step at a time", "Understanding", "walk"),
    # ---- Problem solving
    ("t-drill", "Question Drill", "🔢", "Every question type, all chapters", "Problem Solving", "trainer"),
    ("t-code", "Trace the Code", "🐍", "Read Python, predict what it does", "Problem Solving", "trainer"),
    ("t-al", "A-level Drill", "📐", "Chapters 1–18", "Problem Solving", "trainer"),
    ("t-y1", "Year 1 Drill", "🎓", "Chapters 19–28", "Problem Solving", "trainer"),
    ("t-y2", "Year 2 Drill", "🎓", "Chapters 29–38", "Problem Solving", "trainer"),
    ("t-y3", "Year 3 Drill", "🎓", "Chapters 39–46", "Problem Solving", "trainer"),
    ("t-prog", "Programming Drill", "⌨️", "Python, functions, objects, testing", "Problem Solving", "trainer"),
    ("t-data", "Binary and Data Drill", "💾", "Number bases, media, compression", "Problem Solving", "trainer"),
    ("t-hard", "Logic and Hardware Drill", "🔌", "Gates, CPUs, caches, pipelines", "Problem Solving", "trainer"),
    ("t-algo", "Algorithms Drill", "🧮", "Search, sort, graphs, DP, flow", "Problem Solving", "trainer"),
    ("t-net", "Networks and Security Drill", "🌐", "Subnets, TCP, routing, crypto", "Problem Solving", "trainer"),
    ("t-os", "Operating Systems Drill", "⚙️", "Scheduling, paging, locks, disks", "Problem Solving", "trainer"),
    ("t-theory", "Theory Drill", "♾️", "Logic, proof, automata, NP", "Problem Solving", "trainer"),
    # ---- Exam practice
    ("qbank", "Question Bank", "❓", "Exam questions, typed + auto-marked", "Exam Practice", "qbank"),
    ("chq", "Chapter Questions", "📝", "Every chapter's practice questions", "Exam Practice", "chq"),
    ("daily", "Daily 10", "🌟", "10 mixed questions a day", "Exam Practice", "daily"),
    ("mini", "Mini Papers", "⏱️", "240 papers, 30 marks in 30 min", "Exam Practice", "mini"),
    ("mock", "Mock Exams", "🕐", "Timed, auto-marked, grade estimate", "Exam Practice", "mock"),
    ("paper", "Practice Papers", "📄", "70 papers + chapter papers", "Exam Practice", "papers"),
    ("srs", "Spaced Review", "🔁", "Formulae, definitions and misses, spaced", "Exam Practice", "srs"),
    ("redo", "Redo Mistakes", "♻️", "Everything you got wrong", "Exam Practice", "redo"),
    ("t-command", "Command Words", "🗝️", "Describe, explain, compare, trace…", "Exam Practice", "trainer"),
    ("t-examiner", "Mark It Yourself", "🖊️", "Be the examiner: mark an answer", "Exam Practice", "trainer"),
    ("t-explain", "Explain and Discuss", "📝", "Long written answers, auto-marked", "Exam Practice", "trainer"),
]

DRILL_SETS = {
    "t-drill": None, "t-al": range(1, 19), "t-y1": range(19, 29), "t-y2": range(29, 39), "t-y3": range(39, 47),
    "t-prog": [1, 2, 3, 4, 12, 26], "t-data": [5, 6, 7, 16], "t-hard": [8, 9, 10, 27, 28, 42, 43], "t-algo": [13, 14, 22, 23, 24, 25, 29, 30, 31, 39],
    "t-net": [7, 15, 37, 38, 45, 46], "t-os": [11, 26, 32, 33, 34, 35, 36, 44], "t-theory": [17, 19, 20, 21, 40, 41],
}
assert all(sum(1 for t in TRAINERS if t[4] == g) >= 10 for g, _ in GROUPS)
