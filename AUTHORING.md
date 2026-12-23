# Writing chapters for COMPSCI

COMPSCI is a revision site: A-level (AQA 7517 + OCR H446 combined) up to year 3 of a UK computer science degree. British English, plain direct wording, no filler, no emoji, no em dashes. All code is **Python 3**. Write everything in your own words from your own knowledge: do NOT open, fetch or copy any textbook or web page. Never cite section or page numbers of books. Correctness matters most: check every fact, every number and every line of code output (run it).

You write two things per chapter: `src/content/chNN.md` and a set of question generators.

## 1. Content file `src/content/chNN.md`
Sections start with a line `=== name`. Use exactly this layout (all sections required):

=== meta
n: 13
title: Searching, sorting and Big-O
short: Searching and sorting
oneline: One sentence that sums up the chapter.
sources: the AQA and OCR A-level Computer Science specifications and *Algorithms* (Erickson)
needs: 1, 2, 12

=== source
## 13.1 Section title
Full notes: 5-7 sections, 130-260 words each plus code/tables. Use **bold** for key terms (each bold term 3-40 characters, inside a real sentence of 50-320 characters: a trainer turns these into gap-fill questions). At least 2 sections must have a fenced ```python block (runnable, short, with the output shown in a comment), and at least 2 worked examples as callouts:
> [!example] Title
> Working, line by line.
Tables are fine. Maths goes in $...$ (KaTeX). Year 2-3 chapters should reach real degree depth: correctness arguments, costs, trade-offs.

=== simple
> [!oneline] In one sentence
> Plain-English summary.

Two short paragraphs explaining the idea to a beginner with an everyday comparison.

## Heading (13.1)
- bullet point, using [[13 Definitions#Binary search|binary search]] style links to a term in defs where useful
- another (every heading needs 2-4 bullets; 3-5 headings)

## Common mistakes
- ...

## Links to related chapters
- [[12 Simple Notes|12 · Data structures]]: why it links. (2-3 lines, exactly this shape, two-digit number)

=== defs
Term :: Definition in one sentence.   (10-14 lines)

=== eqns
### Name
$$ latex $$
where $n$ = number of items, $k$ = ...
Use when/for ...
(3-5 blocks: formulas, complexity results, laws, or recurrences. Single $$ line. The `where` line uses `$sym$ = meaning` separated by commas.)

=== cards
Question :: Answer      (8-12 lines)

=== why
Why ...? :: Model answer in 1-3 sentences. :: key idea 1 | synonym; key idea 2     (4-5 lines)

=== mcq
Question text on one line
* right answer
- wrong
- wrong
- wrong
? why

(blank line between questions; 7-9 questions; exactly 4 options)

=== tf
Statement. :: T :: Reason.      (6-8 lines, mix of T and F)

=== short
Question text ending in marks. [3]
ms: point one ✓ | point two ✓ | point three ✓
kw: key1; key2 | synonym; key3

(blank line between; 4-5 questions; number of ms points = marks. Include some 'Compare', 'Describe', 'State', 'Explain'.)

=== derivs
### Title of a proof, algorithm trace or derivation
start: what is given
1. step
2. step
(4-8 steps)
goal: the result
(2-3 of these: e.g. converting a number, proving a loop invariant, deriving a cost, tracing a protocol)

=== order
### Name of a process
- step in the right order   (4-7 steps, 2 processes per chapter)

=== oddone
a; b; c; d :: b :: reason     (2-3 lines)

=== classify
### What to sort :: Category A; Category B; Category C
item :: Category A          (6-10 items; 1-2 blocks; category spelling must match exactly)

=== cause
cause or condition :: consequence     (5-7 lines)

=== mistakes
A wrong statement a student might write. :: The correction.    (4-5 lines)

=== spec
### Group name
- learning outcome starting with a verb   (2-3 groups, 3-5 outcomes each)

=== teach
One sentence asking the student to explain the main idea of the chapter to a friend.

=== walk
### Title of a worked problem
q: the question
1. prompt that asks what to do next :: the working for that step
2. ... :: ...
ans: final answer
(1-2 problems, 4-6 steps)

=== explain
A longer 'Discuss/Explain/Evaluate' question. [6]
ms: six points separated by ' | ', each ending ✓
kw: ...
(1 question; marks = number of points, 4 to 6)

### Format traps (the parser is strict)
- `::` is the field separator. NEVER write `::` anywhere else (no Python `a[::2]`, no IPv6 `::1`) outside a fenced block in `source`.
- ` | ` separates mark points. Don't write a pipe inside ms/kw text, in table cells, or in any $...$ (use \mid or \vert). Say OR in words.
- Only `source` may contain fenced code blocks. In every other section use inline `code`.
- Every defs/cards/tf/cause/mistakes entry is ONE line. No blank lines inside an mcq or short block. In oddone don't use `;` inside an item.
- Section numbers are `## N.x` with your chapter number. Exactly one `=== source`.
- Write dollar amounts in pounds or words; `$` always means maths. Don't put backticks inside $...$.
- In a kw or ms, no `;` except as the kw separator.

## 2. Generators `src/lib/mgen/partX.py`
At least 5 generators per chapter (7+ for calculation-heavy ones), at least one of them an mcq. Each must give lots of different questions (vary numbers, data, code). Read `src/lib/mgen/core.py` first. Example:

from .core import *

@gen(13, "Binary search")
def bs_steps(r):
    a = sorted(r.sample(range(2, 99), r.choice([9, 11, 13, 15])))
    t = r.choice(a)
    lo, hi, seen = 0, len(a) - 1, []
    while lo <= hi:
        m = (lo + hi) // 2
        seen.append(a[m])
        if a[m] == t: break
        if a[m] < t: lo = m + 1
        else: hi = m - 1
    return Q(f"Binary search looks for {t} in `{a}`, using `mid = (lo + hi) // 2`. List the values it compares with {t}, in order, separated by commas.",
             ansseq(seen), [f"Start with lo = 0 and hi = {len(a)-1}.", *[f"Compare with {v}." for v in seen], "The values are " + ", ".join(map(str, seen)) + "."], marks=3)

- `code(src)` gives a fenced block to put inside q (append the question sentence after it). `run(src)` executes it and returns what it prints: always use it to get outputs. In Python f-strings for questions, keep generated programs under 12 lines.
- Answer helpers: ansint (exact integer), ansnum(value, unit="ms") (decimals), ansbits, anshex, ansstr (program output, single line best), ansseq (ordered list), anstext(shown, *alternatives) for a word. Don't use anstext for Big-O, Boolean expressions or signed numbers: use mcq(r, q, right, wrongs, ex) for those (wrongs: give at least 4 so duplicates can be dropped).
- State every assumption in the question (e.g. whether 1 KB is 1000 or 1024 bytes, tie-breaking rules, pivot choice), so exactly one answer is right.
- `work` is a list of step strings; the last must state the answer. Marks 1-6. Prefer 2-4.
- Function names must be unique across your file. No external packages.
- Money and `$`: avoid. `$...$` in q/work is KaTeX.

## 3. Check before finishing
Run `python3 src/tools/check.py 13,14` (your chapter numbers) from /home/claude/compsci until it reports no problems. It parses the content, runs the python blocks, tests every generator and marks its own answers. Then re-read your facts once with a critical eye. Only create your own files; don't touch anything else.

## Chapter list (use for links and `needs`)
A-level: 1 Programming fundamentals; 2 Functions, recursion and scope; 3 Object-oriented programming; 4 Testing and software development; 5 Number systems and binary arithmetic; 6 Text, images and sound as data; 7 Compression, encryption and hashing; 8 Logic gates and circuits; 9 Boolean algebra and Karnaugh maps; 10 The CPU and assembly language; 11 Operating systems and translators; 12 Data structures; 13 Searching, sorting and Big-O; 14 Trees, graphs and pathfinding; 15 Networks and the internet; 16 Databases and SQL; 17 Models of computation; 18 Law, ethics and society
Year 1: 19 Logic, sets and relations; 20 Proof and induction for algorithms; 21 Counting and probability; 22 Asymptotic analysis and recurrences; 23 Lists, amortisation and hash tables; 24 Balanced trees and heaps; 25 Sorting in depth; 26 Memory, references and pointers; 27 Combinational and sequential logic; 28 Building a CPU
Year 2: 29 Graph algorithms; 30 Greedy algorithms; 31 Dynamic programming; 32 Processes and system calls; 33 CPU scheduling; 34 Virtual memory; 35 Concurrency and synchronisation; 36 File systems and storage; 37 TCP and UDP; 38 Routing and the network layer
Year 3: 39 Network flow and matching; 40 P, NP and NP-completeness; 41 Automata and computability; 42 Caches and pipelining; 43 Multicore and parallel performance; 44 Kernels, protection and virtualisation; 45 Cryptography and network security; 46 Distributed systems

Books you may name in `sources:` (name only, no section numbers): *Dive Into Systems* (Matthews, Newhall, Webb); *An Introduction to Computer Networks* (Dordal); *Mathematics for Computer Science* (Lehman, Leighton, Meyer); *Foundations of Computer Science* (Aho, Ullman); *Security Engineering* (Anderson); *Algorithms* (Erickson); *Open Data Structures* (Morin); *Operating Systems: Three Easy Pieces* (Arpaci-Dusseau); *Basic Computer Architecture* (Sarangi); *Algorithmic Problem Solving with Python* (Schneider, Broschat, Dahmen); *Introduction to Theory of Computation* (Maheshwari, Smid); *Database Design* (Watt, Eng); *The Little Book of Semaphores* (Downey); Isaac Computer Science. Word it as "Read alongside", e.g. `sources: the AQA and OCR A-level Computer Science specifications; read alongside Isaac Computer Science`.
