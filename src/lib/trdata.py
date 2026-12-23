"""Question pools for the generic trainer engine: _Data/tr/<id>.json {title, mode, about, items}.
The calculation drills are lazy: the trainer file only lists how many questions each chapter has, and the questions
themselves are read from _Data/drill/NN.json when they are needed."""
import random, re
import texfix
from registry import DRILL_SETS

COMMAND_WORDS = [
    ("State / Identify", "Give a short, precise answer. No explanation is needed."),
    ("Define", "Give the exact meaning of the term."),
    ("Describe", "Say what happens or what something is like, in enough detail to earn each mark."),
    ("Explain", "Give reasons: say how or why, linking each point with because or so."),
    ("Compare", "Give similarities and differences, writing about both things in every point."),
    ("Discuss", "Give points on several sides, develop them, and reach a supported conclusion."),
    ("Evaluate", "Weigh up strengths and weaknesses and finish with a justified judgement."),
    ("Justify", "Give evidence or reasons that support a choice."),
    ("Calculate", "Work out a numerical answer and show the steps, because method marks are available."),
    ("Convert", "Rewrite the value in the base, unit or form asked for, showing working."),
    ("Trace", "Follow the algorithm line by line and record every change to each variable."),
    ("Complete the trace table", "Fill in values only when they change, in the order they change."),
    ("Write an algorithm", "Give clear steps in code or pseudocode that solve the problem for every valid input."),
    ("Draw", "Produce a labelled diagram using the standard symbols."),
    ("Simplify", "Reduce the expression, showing each rule used."),
    ("Show that", "The answer is given: every step that leads to it must be shown."),
    ("Prove", "Give a complete logical argument that covers every case."),
    ("Suggest", "Apply what you know to an unfamiliar situation; any sensible, supported answer can score."),
    ("Outline", "Give the main steps or features without full detail."),
    ("Refine", "Improve or correct an existing algorithm or design."),
]

# (problem, best tool, chapter)
METHODS = [
    ("Undo the most recent action in an editor", "Stack", 12), ("Print jobs in the order they arrive", "Queue", 12), ("Look up a user by name in constant average time", "Hash table", 23),
    ("Find a value in a large sorted array", "Binary search", 13), ("Find a value in a short unsorted list, once", "Linear search", 13), ("Sort linked data with a guaranteed O(n log n) time and stability", "Merge sort", 25),
    ("Sort in place with a guaranteed O(n log n) worst case", "Heap sort", 25), ("Sort a million exam marks that are all from 0 to 100", "Counting sort", 25), ("Sort an almost sorted short list", "Insertion sort", 13),
    ("Always remove the smallest item from a changing set", "Binary heap (priority queue)", 24), ("Keep data sorted while inserting and deleting, with range queries", "Balanced search tree", 24), ("Index a huge table stored on disk", "B-tree", 24),
    ("Fewest edges from A to B in an unweighted graph", "Breadth-first search", 29), ("Shortest path with non-negative weights", "Dijkstra's algorithm", 14), ("Shortest path where some edges are negative", "Bellman-Ford", 29),
    ("Shortest paths between every pair in a small dense graph", "Floyd-Warshall", 29), ("Order tasks so that prerequisites come first", "Topological sort", 29), ("Connect every town with the least total cable", "Minimum spanning tree", 29),
    ("Shortest route on a map with a good distance estimate", "A* search", 14), ("Choose the most non-overlapping meetings", "Greedy: earliest finish time", 30), ("Build an optimal prefix code from letter frequencies", "Huffman's algorithm", 30),
    ("Fill a bag with whole items for the most value", "Dynamic programming (0/1 knapsack)", 31), ("Fewest edits to turn one word into another", "Dynamic programming (edit distance)", 31), ("Assign as many students to projects as possible", "Bipartite matching via maximum flow", 39),
    ("Most data that can cross a network from s to t", "Maximum flow", 39), ("Show that a problem is NP-hard", "Reduction from a known NP-hard problem", 40), ("Show that a language is not regular", "Pumping lemma", 41), ("Check whether text matches a simple pattern", "Regular expression / finite automaton", 17),
    ("Check that brackets are nested correctly", "Pushdown automaton (stack)", 41), ("Solve T(n) = 2T(n/2) + n", "Master theorem", 22), ("Show a loop computes the right answer", "Loop invariant", 20),
    ("Cost of n appends to a doubling array", "Amortised analysis", 23), ("Prove a property of all trees", "Structural induction", 20), ("Simplify a four-variable Boolean expression", "Karnaugh map", 9),
    ("Represent a negative integer in 8 bits", "Two's complement", 5), ("Shrink a photo when small losses are acceptable", "Lossy compression", 7), ("Shrink a program file with no change at all", "Lossless compression", 7),
    ("Store passwords safely", "Salted slow hash", 45), ("Agree a secret key over a public channel", "Diffie-Hellman key exchange", 45), ("Prove who sent a message", "Digital signature", 45), ("Send a file so every byte arrives in order", "TCP", 37),
    ("Send live game updates where late data is useless", "UDP", 37), ("Turn a web address into an IP address", "DNS", 15), ("Let many home devices share one public address", "NAT", 38), ("Stop two threads updating a counter at once", "Mutex lock", 35),
    ("Allow at most five threads to use a pool", "Counting semaphore", 35), ("Make a thread wait until a condition becomes true", "Condition variable", 35), ("Give quick response to many interactive users", "Round robin scheduling", 33),
    ("Minimise average turnaround when all jobs are known", "Shortest job first", 33), ("Run programs larger than physical memory", "Virtual memory", 34), ("Recover a file system after a power cut", "Journaling", 36),
    ("Remove repeated data from tables", "Normalisation", 16), ("Make a group of database changes all happen or none", "Transaction (atomicity)", 16), ("Cut the number of slow memory accesses", "Cache", 42), ("Keep cores' copies of a line consistent", "Coherence protocol (MESI)", 43),
    ("Estimate the best speed-up from more cores", "Amdahl's law", 43), ("Run many isolated apps sharing one kernel", "Containers", 44), ("Order events without a shared clock", "Lamport timestamps", 46), ("Keep a replicated log agreed despite crashes", "Raft consensus", 46),
]

# key facts: (group, question, answer, chapter)
STD = [("cost", q, a, c) for q, a, c in [
    ("Linear search, worst case", "$O(n)$", 13), ("Binary search, worst case", "$O(\\log n)$", 13), ("Bubble sort, worst case", "$O(n^2)$", 13), ("Merge sort, worst case", "$O(n\\log n)$", 25), ("Quick sort, worst case", "$O(n^2)$", 25),
    ("Quick sort, average case", "$O(n\\log n)$", 25), ("Heap sort, worst case", "$O(n\\log n)$", 25), ("Insertion sort, already sorted input", "$O(n)$", 13), ("Building a heap from $n$ items", "$O(n)$", 24), ("Inserting into a binary heap", "$O(\\log n)$", 24),
    ("Hash table look-up, average case", "$O(1)$", 23), ("Hash table look-up, worst case with chaining", "$O(n)$", 23), ("Push onto a stack", "$O(1)$", 12), ("Search in a balanced search tree", "$O(\\log n)$", 24), ("Search in an unbalanced BST, worst case", "$O(n)$", 24),
    ("BFS on a graph stored as adjacency lists", "$O(V + E)$", 29), ("Floyd-Warshall", "$O(V^3)$", 29), ("Bellman-Ford", "$O(VE)$", 29), ("Checking all subsets of $n$ items", "$O(2^n)$", 22), ("Trying every order of $n$ items", "$O(n!)$", 22), ("Edit distance of two strings of length $n$", "$O(n^2)$", 31)]] + [
    ("port", q, a, c) for q, a, c in [("Default port for HTTP", "80", 15), ("Default port for HTTPS", "443", 15), ("Default port for SSH", "22", 15), ("Default port for DNS", "53", 15), ("Default port for SMTP", "25", 15), ("Default control port for FTP", "21", 15)]] + [
    ("pow", f"$2^{{{k}}}$", f"{2**k:,}", 5) for k in range(4, 17)] + [
    ("size", q, a, c) for q, a, c in [("Bits in a byte", "8", 5), ("Bits in an IPv4 address", "32", 38), ("Bits in an IPv6 address", "128", 38), ("Bits in a MAC address", "48", 15), ("Bits in a SHA-256 digest", "256", 45), ("Bits in one hex digit", "4", 5), ("Bits in a TCP port number", "16", 37)]] + [
    ("unit", q, a, c) for q, a, c in [("Bytes in 1 KiB", "1,024", 5), ("Bytes in 1 kB", "1,000", 5), ("Bytes in 1 MiB", "1,048,576", 5), ("Bytes in 1 MB", "1,000,000", 5), ("Bytes in 1 GiB", "1,073,741,824", 5), ("Bytes in 1 GB", "1,000,000,000", 5)]] + [
    ("law", q, a, c) for q, a, c in [("$\\overline{A \\cdot B}$ (De Morgan)", "$\\overline A + \\overline B$", 9), ("$\\overline{A + B}$ (De Morgan)", "$\\overline A \\cdot \\overline B$", 9), ("$A + \\overline A$", "$1$", 9), ("$A \\cdot \\overline A$", "$0$", 9), ("$A + A \\cdot B$ (absorption)", "$A$", 9), ("$A \\cdot (A + B)$ (absorption)", "$A$", 9), ("$A \\oplus A$", "$0$", 9), ("$A \\oplus 0$", "$A$", 9), ("$A + 1$", "$1$", 9)]]


def _conversions():
    """Quick base conversions: (question, chk, shown answer, working)."""
    from mgen.core import ansint, ansbits, anshex
    R, out, seen = random.Random(7), [], set()
    while len(out) < 360:
        k, v = R.randrange(6), R.randrange(9, 256)
        if (k, v) in seen:
            continue
        seen.add((k, v))
        b, h = f"{v:08b}", f"{v:02X}"
        places = " + ".join(str(2 ** (7 - i)) for i, x in enumerate(b) if x == "1")
        nib = f"`{b[:4]}` is {h[0]} and `{b[4:]}` is {h[1]}"
        q, a, w = [(f"Convert the 8-bit unsigned binary number `{b}` to denary.", ansint(v), f"{places} = {v}"), (f"Write {v} as an 8-bit unsigned binary number.", ansbits(b), f"{v} = {places}, so `{b}`"),
                   (f"Convert `{b}` to hexadecimal.", anshex(h), nib + f", so {h}"), (f"Convert hexadecimal `{h}` to 8-bit binary.", ansbits(b), nib + f", so `{b}`"),
                   (f"Convert hexadecimal `{h}` to denary.", ansint(v), f"16 × {int(h[0], 16)} + {int(h[1], 16)} = {v}"), (f"Convert {v} to hexadecimal.", anshex(h), f"{v} = 16 × {v // 16} + {v % 16}, so {h}")][k]
        out.append((q, a, w))
    return out


def _parse_where(where):
    """'where $T$ = time, $d$ = distance' → [(sym, meaning)]"""
    w = re.sub(r"^where\s*", "", where or "")
    out = []
    for m in re.finditer(r"(\$[^$]+\$(?:\s*(?:and|,)\s*\$[^$]+\$)*)\s*(?:=|is|are)\s*(.+?)(?=,\s*\$|\.\s*$|\.\s+[A-Z]|$)", w):
        meaning = m.group(2).strip().rstrip(".")
        if 3 <= len(meaning) <= 120:
            out.append((m.group(1).strip(), meaning))
    return out


def build(chapters, cards_by_ch, drills):
    R = random.Random(19)
    T = {}
    allc = sorted(chapters)

    def put(k, title, mode, about, items, **extra):
        for i, it in enumerate(items):
            it.setdefault("id", f"{k}-{i}")
        T[k] = {"title": title, "mode": mode, "about": about, "items": items, **extra}

    # ---- Recall
    put("t-flip", "Flashcard Flip", "flip", "Every flashcard in the course. Think of the answer, flip, then rate yourself.",
        [{"c": n, "q": q, "a": a, "tag": deck} for n in allc for deck, q, a in cards_by_ch[n]])
    put("t-define", "Define It", "type", "You get the term; write the definition. It is auto-marked against the key words and you can change the mark.",
        [{"c": n, "q": f"Define: **{t}**", "a": d, "pts": texfix.split_sentences(d, ".;", 8)[:3] or [d], "rows": 3} for n in allc for t, d in chapters[n]["defs"]])
    eqs = [(n, e) for n in allc for e in chapters[n]["eqns"] if e["latex"]]
    items = []
    for n, e in eqs:
        near = [x for m, x in eqs if x["name"] != e["name"] and abs(m - n) <= 3] or [x for m, x in eqs if x["name"] != e["name"]]
        R.shuffle(near)
        if len(near) < 3:
            continue
        items.append({"c": n, "q": f"Which is the formula for **{e['name']}**?", "opts": [f"$${e['latex']}$$"] + [f"$${x['latex']}$$" for x in near[:3]], "ans": 0, "ex": e["use"] or ""})
    put("t-eqrecall", "Formula Recall", "mcq", "Pick the right formula from four. The wrong options are real formulae from nearby chapters.", items)
    pairs = [(n, e, s, m) for n, e in eqs for s, m in _parse_where(e["where"])]
    items = []
    for n, e, s, m in pairs:
        others = list({mm for _, _, ss, mm in pairs if mm != m})
        R.shuffle(others)
        if len(others) >= 3:
            items.append({"c": n, "q": f"In $${e['latex']}$$ what does {s} stand for?", "opts": [m] + others[:3], "ans": 0, "ex": f"From {e['name']}."})
    put("t-symbols", "Notation", "mcq", "Every symbol in every formula: what it means.", items)
    items = []
    for g, q, a_, ch in STD:
        wr = list(dict.fromkeys(b for g2, _, b, _ in STD if g2 == g and b != a_))
        if g == "cost":
            wr = list(dict.fromkeys(wr + ["$O(1)$", "$O(n^2)$", "$O(\\log n)$", "$O(n)$"]))
        R.shuffle(wr)
        if len(wr) >= 3:
            items.append({"c": ch, "q": ("What is the time cost? " if g == "cost" else "What is it equal to? " if g in ("law", "pow") else "") + q, "opts": [a_] + wr[:3], "ans": 0, "ex": "A key fact: learn it."})
    put("t-results", "Big-O and Key Facts", "mcq", "Time costs, port numbers, powers of two, sizes and Boolean laws you should know without thinking.", items)
    put("t-exact", "Quick Conversions", "maths", "Binary, hexadecimal and denary conversions on 8-bit numbers. Aim to do each one in your head in under 15 seconds.",
        [{"c": 5, "q": q, "ans": a_[2], "chk": a_[0], "work": [w], "mk": 1, "tag": "Conversions"} for q, a_, w in _conversions()])
    items = []
    for n in allc:
        for line in chapters[n]["source"].split("\n"):
            for m in re.finditer(r"\*\*([^*$]{3,40})\*\*", line):
                sent = re.sub(r"^[-*>\s]+", "", line).strip()
                if len(sent) < 50 or len(sent) > 320:
                    continue
                q = sent.replace(m.group(0), "_____", 1).replace("**", "")
                items.append({"c": n, "q": q, "a": m.group(1), "alts": [], "ex": sent.replace("**", "")})
    seen = set()
    items = [x for x in items if not (x["q"] in seen or seen.add(x["q"]))]
    put("t-cloze", "Fill the Gap", "cloze", "A sentence from the notes with the key word missing. Type it: spelling slips are forgiven.", items)
    put("t-tf", "True or False", "tf", "Quick-fire statements from every chapter, each with the reason.",
        [{"c": n, "s": t["s"], "t": t["t"], "ex": t["ex"]} for n in allc for t in chapters[n]["tf"]])
    mcqs = [{"c": n, "q": m["q"], "opts": m["opts"], "ans": m["ans"], "ex": m["ex"]} for n in allc for m in chapters[n]["mcq"]]
    gen_mcq = [{"c": n, "q": d["q"], "opts": d["opts"], "ans": d["ans"], "ex": d["ex"], "tag": d["tag"]} for n in allc for d in drills.get(n, []) if d.get("k") == "mcq"]
    put("t-speed", "Speed Round", "speed", "60 seconds. Answer as many multiple-choice questions as you can.", [dict(x) for x in mcqs + gen_mcq])
    # ---- Understanding
    put("t-why", "Explain Why", "type", "Write the explanation. It is auto-marked against the model answer's key points; you can change the mark.",
        [{"c": n, "q": w["q"], "a": w["a"], "pts": texfix.split_sentences(w["a"], ".", 10), "rows": 5} for n in allc for w in chapters[n]["why"]])
    # Proof Gaps: each proof with one step blanked; the other choices are steps from other proofs nearby
    gaps = []
    for n in allc:
        for d in chapters[n]["derivs"]:
            st = d["steps"]
            if len(st) < 3:
                continue
            near = [x for m in (n, n - 1, n + 1, n - 2, n + 2) if m in chapters for dd in chapters[m]["derivs"] if dd is not d for x in dd["steps"]]
            for i, s0 in enumerate(st):
                rr = random.Random(f"gap{n}-{d['name']}-{i}")
                pool = [x for x in dict.fromkeys(near) if x != s0 and x not in st]
                pool.sort(key=lambda x: abs(len(x) - len(s0)) + rr.random() * 25)
                if len(pool) < 3:
                    continue
                shown = "\n".join(f"{j + 1}. " + ("▢ ______" if j == i else x) for j, x in enumerate(st))
                gaps.append({"c": n, "q": f"**{d['name']}**" + (f"\nStart: {d['start']}" if d.get("start") else "") + "\n" + shown + "\nWhich step fills the gap?",
                             "opts": [s0] + pool[:3], "ans": 0, "ex": "The full proof: " + " → ".join(st)})
    put("t-gaps", "Proof Gaps", "mcq", "Each proof is shown with one step missing. Pick the step that fills the gap; the other choices are steps from nearby proofs. Then read the full proof.", gaps)
    put("t-explain", "Explain and Discuss", "type", "Long exam-style questions that ask you to explain, compare or evaluate. Write in full sentences: each mark point is auto-marked and you can change the mark.",
        [{"c": n, "q": e["q"], "a": " ".join(m.replace("✓", "").strip() for m in e["ms"]), "pts": [m.replace("✓", "").strip() for m in e["ms"]], "rows": 8} for n in allc for e in chapters[n].get("explain", [])])
    put("t-concept", "Concept Check", "mcq", "Multiple choice on the ideas in every chapter, with the reason for the right answer.", [dict(x) for x in mcqs + gen_mcq])
    put("t-oddone", "Odd One Out", "mcq", "Which one doesn't belong? Read the reason after you choose.",
        [{"c": n, "q": "Which is the odd one out?", "opts": [o["odd"]] + [x for x in o["items"] if x != o["odd"]], "ans": 0, "ex": o["why"]} for n in allc for o in chapters[n]["oddone"]])
    put("t-classify", "Sort It", "classify", "Put each item into its group, then check. Eight items per round.",
        [{"c": n, "name": cl["name"], "cats": cl["cats"], "items": cl["items"]} for n in allc for cl in chapters[n]["classify"]])
    put("t-order", "Put It in Order", "order", "Click the steps in the right order.",
        [{"c": n, "name": o["name"], "steps": o["steps"]} for n in allc for o in chapters[n]["order"]])
    items = []
    for n in allc:
        cs = chapters[n]["cause"]
        for i, (a, b) in enumerate(cs):
            others = [y for j, (x, y) in enumerate(cs) if j != i]
            R.shuffle(others)
            if len(others) >= 3:
                items.append({"c": n, "q": f"What follows? **{a}**", "opts": [b] + others[:3], "ans": 0, "ex": f"{a} ⇒ {b}."})
    put("t-cause", "If This, Then That", "mcq", "Match each condition to what follows from it. The wrong options are real consequences from the same chapter.", items)
    put("t-mistake", "Spot the Mistake", "type", "Each statement is wrong. Write what is wrong and the correct version.",
        [{"c": n, "q": f"What is wrong with this statement? *\"{w}\"*", "a": r, "pts": [r], "rows": 3} for n in allc for w, r in chapters[n]["mistakes"]])
    items = []
    for q, m, ch in METHODS:
        others = list({mm for _, mm, c2 in METHODS if mm != m and abs(c2 - ch) <= 12} or {mm for _, mm, _ in METHODS if mm != m})
        R.shuffle(others)
        items.append({"c": ch, "q": f"Which is the best fit? **{q}**", "opts": [m] + others[:3], "ans": 0, "ex": m + "."})
    put("t-method", "Pick the Tool", "mcq", "Recognise which algorithm, data structure or idea a problem needs.", items)
    put("t-derive", "Build the Proof", "order", "Click the steps of each proof, derivation or trace in order. Start and result are shown.",
        [{"c": n, "name": d["name"], "steps": d["steps"], "start": d["start"], "goal": d["goal"]} for n in allc for d in chapters[n]["derivs"]])
    items = []
    for n in allc:
        C = chapters[n]
        items.append({"c": n, "q": C["teach"] or f"Explain chapter {n} to a friend.", "a": C["meta"].get("oneline", ""), "pts": [p for x in C["spec"] for p in x["pts"]][:6], "rows": 8})
        for h, body in re.findall(r"^## (.+?)\n(.*?)(?=^## |\Z)", C["simple"], flags=re.S | re.M):
            bl = [re.sub(r"\[\[[^|\]]*\|([^\]]+)\]\]", r"\1", re.sub(r"^- ", "", x)).replace("[[", "").replace("]]", "") for x in body.split("\n") if x.startswith("- ")]
            if len(bl) >= 2 and not re.search(r"mistake|related|links", h, re.I):
                items.append({"c": n, "q": f"Explain in your own words: **{re.sub(r' *\(\d+\.\d+\)', '', h)}** (chapter {n})", "a": " ".join(bl), "pts": bl[:5], "rows": 6})
    put("t-teach", "Teach It Back", "type", "Explain a topic as if teaching a friend. It is auto-marked against the key points from the Simple Notes.", items)
    # ---- Calculation: lazy drills over _Data/drill/NN.json
    counts = {n: len(drills.get(n, [])) for n in allc}
    about = {"t-drill": "Every question type in the course with fresh data: {n:,} questions. Type a number, binary, hex, a list or the program's output; spacing and capitals don't matter.",
             "t-code": "Read a short Python program and work out what it prints or returns: {n:,} programs. Trace it on paper first, writing down each variable as it changes.",
             "t-al": "A-level: programming, data representation, logic, CPU, data structures, algorithms, networks, databases and theory of computation (AQA and OCR together).",
             "t-y1": "University Year 1: discrete maths, asymptotics, data structures, sorting, memory, digital logic and CPU design.",
             "t-y2": "University Year 2: graphs, greedy, dynamic programming, processes, scheduling, virtual memory, concurrency, file systems, TCP and routing.",
             "t-y3": "University Year 3: flows, NP-completeness, automata, caches, multicore, kernels, cryptography and distributed systems.",
             "t-prog": "Python basics, functions and recursion, objects, testing, data structures and references.", "t-data": "Number bases, two's complement, floating point, images, sound, compression, hashing and databases.",
             "t-hard": "Gates, Boolean algebra, assembly language, datapaths, caches, pipelines and multicore.", "t-algo": "Searching, sorting, trees, graphs, recurrences, greedy, dynamic programming and network flow.",
             "t-net": "Protocols, subnets, TCP, routing, encryption and distributed systems.", "t-os": "Scheduling, processes, paging, page replacement, synchronisation, disks and protection.",
             "t-theory": "Logic, sets, proof, counting, finite automata, grammars, computability and NP-completeness."}
    titles = {k: page for k, page, *_ in __import__("registry").TRAINERS}
    lazy = {str(c): [i for i, d in enumerate(drills.get(c, [])) if "```python" in d["q"]] for c in allc}
    lazy = {c: v for c, v in lazy.items() if v}
    nt = sum(map(len, lazy.values()))
    T["t-code"] = {"title": titles["t-code"], "mode": "maths", "about": about["t-code"].format(n=nt), "items": [], "lazy": lazy, "n": nt}
    for k, chs in DRILL_SETS.items():
        chs = [c for c in (chs or allc) if c in counts]
        lazy = {str(c): counts[c] for c in chs if counts[c]}
        T[k] = {"title": titles[k], "mode": "maths", "about": about[k].format(n=sum(lazy.values())), "items": [], "lazy": lazy, "n": sum(lazy.values())}
    # ---- Exam practice
    items = []
    for w, d in COMMAND_WORDS:
        others = R.sample([x for x in COMMAND_WORDS if x[0] != w], 3)
        items.append({"c": None, "q": f"What does **{w}** ask you to do?", "opts": [d] + [o[1] for o in others], "ans": 0, "ex": f"{w}: {d}"})
        items.append({"c": None, "q": f"Which command word means: *{d}*", "opts": [w] + [o[0] for o in others], "ans": 0, "ex": f"{w}: {d}"})
    put("t-command", "Command Words", "mcq", "What each exam command word is asking for.", items)
    items = []
    for n in allc:
        for s in chapters[n]["short"]:
            ms = [m.replace("✓", "").strip() for m in s["ms"]]
            of = len(ms)
            for got in sorted({0 if of > 1 else 1, max(0, of - 1), of}):
                keep = sorted(R.sample(range(of), got)) if got else []
                if got == 0:
                    ans = "This is a " + chapters[n]["title"].lower() + " question, so you use the usual method from that chapter to get the answer."
                    why = "No mark point is made: the answer repeats the question without the required steps."
                else:
                    ans = " ".join(ms[i][0].upper() + ms[i][1:] + ("" if ms[i].endswith(".") else ".") for i in keep)
                    miss = [ms[i] for i in range(of) if i not in keep]
                    why = "Each point made earns its mark." + (f" Missing: {'; '.join(miss)}." if miss else " Every point is there.")
                items.append({"c": n, "q": re.sub(r"\s*\[\d+\]\s*$", "", s["q"]), "ans": ans, "ms": s["ms"], "of": of, "got": got, "why": why})
    put("t-examiner", "Mark It Yourself", "mark", "Be the examiner: read the student's answer and the mark scheme, then award the mark.", items)
    return T
