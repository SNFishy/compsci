---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 40
page: "paper"
paper: "CH40"
marks: 57
type: "paper"
markscheme: "40 Mark Scheme"
chapters: [40]
tags: ["oc/paper", "oc/ch40"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 40"]]})
```

> [!tabs]
> [[40 Source Notes|Source]] [[40 Simple Notes|Simple]] [[40 Derivations|Proofs]] [[40 Flashcards|Flashcards]] [[40 Practice Questions|Questions]] **Paper** [[40 Mark Scheme|Mark scheme]] [[40 Definitions|Defs]] [[40 Equations|Eqns]] [[39 Exam Paper|◀ 39]] [[41 Exam Paper|41 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/40 P, NP and NP-completeness/40 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH40 · Chapter paper
> **Chapter 40: P, NP and NP-completeness**
> Time allowed: **1 hour** · Total: **57 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[40 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/40 P, NP and NP-completeness/40 Exam Paper.md", "code": "CH40", "mins": 60, "qs": [[1, 10], [2, 10], [3, 10], [4, 11], [5, 10], [6, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH40", "paper": "01 Chapters/40 P, NP and NP-completeness/40 Exam Paper.md", "marks": 57, "mins": 60, "chapter": 40})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH40", "where": "paper", "marks": 57, "ms": "01 Chapters/40 P, NP and NP-completeness/40 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/40 P, NP and NP-completeness/40 Exam Paper.md", "ms": "01 Chapters/40 P, NP and NP-completeness/40 Mark Scheme.md", "code": "CH40", "marks": 57})
```

<span class="xq">1</span> This question is about **checking a SAT certificate**.

<span class="xp">(a)</span> Take the formula $(\lnot x_1 \lor x_3 \lor \lnot x_4) \land (\lnot x_1 \lor x_2 \lor x_4) \land (\lnot x_2 \lor \lnot x_3 \lor x_4) \land (\lnot x_1 \lor \lnot x_3 \lor x_4) \land (\lnot x_1 \lor \lnot x_3 \lor \lnot x_4) \land (x_1 \lor x_2 \lor x_3)$ and the assignment $x_1 = 1$, $x_2 = 1$, $x_3 = 1$, $x_4 = 0$ (1 is true). How many of the clauses are satisfied? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A program tests all assignments for a formula with 50 variables, checking ten million per second. How many seconds does the full search take? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> The formula $(\lnot x_1 \lor x_4 \lor \lnot x_5) \land (x_1 \lor \lnot x_2 \lor x_4) \land (x_2 \lor \lnot x_4 \lor \lnot x_5) \land (x_1 \lor x_3 \lor \lnot x_5)$ is reduced to independent set: one triangle for each clause, plus an edge between every pair of opposite literals. How many edges does the graph have? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> The 2-approximation for vertex cover takes edges in this order: (4,6), (5,8), (1,7), (3,4), (1,2), (5,7). Whenever neither end of an edge is in the cover, it adds both. List the vertices of the cover in increasing order. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **3-SAT to independent set**.

<span class="xp">(a)</span> The formula $(\lnot x_1 \lor \lnot x_2 \lor x_4) \land (\lnot x_1 \lor \lnot x_3 \lor \lnot x_4) \land (\lnot x_1 \lor x_2 \lor \lnot x_4) \land (x_2 \lor x_3 \lor \lnot x_4)$ is reduced to independent set: one triangle for each clause, plus an edge between every pair of opposite literals. How many edges does the graph have? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> How many of the 8 assignments to $x_1, x_2, x_3$ satisfy $(\lnot x_2 \lor \lnot x_3) \land (x_1 \lor \lnot x_2)$? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A graph has 43 vertices, and its largest independent set has 36 vertices. How many vertices are in its smallest vertex cover? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Take the formula $(\lnot x_1 \lor \lnot x_2 \lor \lnot x_3) \land (x_1 \lor x_2 \lor x_3) \land (\lnot x_1 \lor x_2 \lor \lnot x_4) \land (\lnot x_1 \lor x_3 \lor \lnot x_4) \land (\lnot x_1 \lor x_2 \lor \lnot x_3) \land (x_1 \lor \lnot x_3 \lor \lnot x_4)$ and the assignment $x_1 = 1$, $x_2 = 0$, $x_3 = 0$, $x_4 = 1$ (1 is true). How many of the clauses are satisfied? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **vertex cover approximation**.

<span class="xp">(a)</span> The 2-approximation for vertex cover takes edges in this order: (2,7), (5,8), (2,4), (3,5), (2,8), (4,6), (1,2), (7,8). Whenever neither end of an edge is in the cover, it adds both. List the vertices of the cover in increasing order. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A graph has 12 vertices, and its largest independent set has 7 vertices. How many vertices are in its smallest vertex cover? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Take the formula $(\lnot x_1 \lor x_2 \lor \lnot x_3) \land (\lnot x_1 \lor \lnot x_2 \lor x_3) \land (\lnot x_1 \lor x_3 \lor \lnot x_4) \land (x_1 \lor x_2 \lor x_3) \land (\lnot x_1 \lor \lnot x_2 \lor \lnot x_3)$ and the assignment $x_1 = 1$, $x_2 = 0$, $x_3 = 1$, $x_4 = 0$ (1 is true). How many of the clauses are satisfied? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> How many of the 8 assignments to $x_1, x_2, x_3$ satisfy $(\lnot x_1 \lor \lnot x_2) \land (x_2 \lor x_3) \land (\lnot x_1 \lor x_3)$? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **3-SAT to independent set**.

<span class="xp">(a)</span> The formula $(x_1 \lor \lnot x_4 \lor \lnot x_5) \land (\lnot x_1 \lor x_3 \lor x_4) \land (\lnot x_1 \lor \lnot x_4 \lor x_5) \land (\lnot x_2 \lor \lnot x_3 \lor x_5)$ is reduced to independent set: one triangle for each clause, plus an edge between every pair of opposite literals. How many edges does the graph have? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Take the formula $(\lnot x_1 \lor \lnot x_2 \lor x_4) \land (x_1 \lor \lnot x_2 \lor x_4) \land (\lnot x_1 \lor x_2 \lor x_3) \land (x_2 \lor x_3 \lor x_4)$ and the assignment $x_1 = 1$, $x_2 = 0$, $x_3 = 0$, $x_4 = 0$ (1 is true). How many of the clauses are satisfied? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A graph on vertices 1 to 6 has the edges (2,4), (3,6), (3,5), (1,6), (4,6), (2,6). How many vertices are in a smallest vertex cover? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> How many of the 8 assignments to $x_1, x_2, x_3$ satisfy $(\lnot x_1 \lor x_3) \land (\lnot x_1 \lor \lnot x_3) \land (x_1 \lor x_2)$? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **counting satisfying assignments**.

<span class="xp">(a)</span> How many of the 8 assignments to $x_1, x_2, x_3$ satisfy $(\lnot x_1 \lor x_2) \land (x_2 \lor x_3) \land (x_1 \lor \lnot x_2) \land (\lnot x_1 \lor x_3)$? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> The 2-approximation for vertex cover takes edges in this order: (2,4), (3,5), (2,6), (2,3), (4,5), (6,7). Whenever neither end of an edge is in the cover, it adds both. List the vertices of the cover in increasing order. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A graph has 10 vertices, and its smallest vertex cover has 3 vertices. How many vertices are in its largest independent set? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A program tests all assignments for a formula with 32 variables, checking one hundred million per second. How many seconds does the full search take? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A delivery company asks for a program that always finds the shortest round trip through 200 addresses, and quickly. Discuss what you would tell them and what you would offer. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
