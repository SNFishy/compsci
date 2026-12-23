---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 29
page: "paper"
paper: "CH29"
marks: 61
type: "paper"
markscheme: "29 Mark Scheme"
chapters: [29]
tags: ["oc/paper", "oc/ch29"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 29"]]})
```

> [!tabs]
> [[29 Source Notes|Source]] [[29 Simple Notes|Simple]] [[29 Derivations|Proofs]] [[29 Flashcards|Flashcards]] [[29 Practice Questions|Questions]] **Paper** [[29 Mark Scheme|Mark scheme]] [[29 Definitions|Defs]] [[29 Equations|Eqns]] [[28 Exam Paper|◀ 28]] [[30 Exam Paper|30 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/29 Graph algorithms/29 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH29 · Chapter paper
> **Chapter 29: Graph algorithms**
> Time allowed: **1 hour** · Total: **61 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[29 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/29 Graph algorithms/29 Exam Paper.md", "code": "CH29", "mins": 60, "qs": [[1, 12], [2, 10], [3, 11], [4, 12], [5, 11], [6, 5]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH29", "paper": "01 Chapters/29 Graph algorithms/29 Exam Paper.md", "marks": 61, "mins": 60, "chapter": 29})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH29", "where": "paper", "marks": 61, "ms": "01 Chapters/29 Graph algorithms/29 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/29 Graph algorithms/29 Exam Paper.md", "ms": "01 Chapters/29 Graph algorithms/29 Mark Scheme.md", "code": "CH29", "marks": 61})
```

<span class="xq">1</span> This question is about **Floyd-Warshall**.

<span class="xp">(a)</span> During the Floyd-Warshall algorithm the current distance from 3 to 2 is 12, from 3 to 4 is 11, from 4 to 2 is 13 and from 2 to 3 is infinity. Vertex 4 is now allowed as an intermediate vertex. What is the new distance from 3 to 2? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A directed graph has these weighted edges: S to A (1), S to C (1), B to A (-1), C to D (9), A to D (3), A to B (9), D to A (1). Give the shortest distances from S to A, B, C and D in that order, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> An undirected graph has the edges AB, AC, AE, BC, BE, CD, CE, DF. A recursive depth-first search starts at B and tries neighbours in alphabetical order. List the vertices in the order they are first visited, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> An undirected graph has the edges AB, AF, BC, BD, CE, DE, DF. Breadth-first search starts at C and adds neighbours to the queue in alphabetical order. List the vertices in the order they are visited, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **topological sort**.

<span class="xp">(a)</span> A directed graph has the vertices A, B, C, D, E and the edges A to E, B to A, B to E, C to A, C to D, C to E, D to B, D to E. Kahn's algorithm repeatedly removes a vertex with in-degree 0, choosing the first in alphabetical order when there are several. Give the topological order, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A directed graph has the vertices A, B, C, D, E and the edges A to C, A to E, B to C, C to A, D to C, E to A, E to B. How many strongly connected components does it have? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> An undirected graph has the edges AB, AC, AE, AF, BD, CF, CG. A recursive depth-first search starts at F and tries neighbours in alphabetical order. List the vertices in the order they are finished (when the call for that vertex returns), separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **Bellman-Ford**.

<span class="xp">(a)</span> A directed graph has these weighted edges: S to D (9), S to A (2), C to A (6), B to D (4), B to C (2), A to B (2), A to D (-1). Give the shortest distances from S to A, B, C and D in that order, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> An undirected graph has the edges AB, AD, AF, AG, BC, CH, DE, DF. A recursive depth-first search starts at C and tries neighbours in alphabetical order. List the vertices in the order they are first visited, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A directed graph has the vertices A, B, C, D, E and the edges A to D, A to E, C to B, C to E, E to D. Kahn's algorithm repeatedly removes a vertex with in-degree 0, choosing the first in alphabetical order when there are several. Give the topological order, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **breadth-first search**.

<span class="xp">(a)</span> An undirected graph has the edges AB, AC, AD, BE, CE, CF, CG, DG, FG. What is the smallest number of edges on a path from E to D? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> During the Floyd-Warshall algorithm the current distance from 2 to 3 is infinity, from 2 to 4 is 1, from 4 to 3 is 5 and from 3 to 2 is 1. Vertex 4 is now allowed as an intermediate vertex. What is the new distance from 2 to 3? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A directed graph has these weighted edges: S to C (8), S to B (5), B to C (-3), B to A (1), A to D (-3), B to D (2). Give the shortest distances from S to A, B, C and D in that order, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> An undirected graph has the edges AB, AC, AD, BC, BD, BE, BF, DF. A recursive depth-first search starts at A and tries neighbours in alphabetical order. List the vertices in the order they are first visited, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **depth-first search**.

<span class="xp">(a)</span> An undirected graph has the edges AB, AF, BC, BD, BE, DE, DF, DG, FG. A recursive depth-first search starts at D and tries neighbours in alphabetical order. List the vertices in the order they are finished (when the call for that vertex returns), separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A graph has these weighted edges: AB 4, AD 7, BC 10, BE 18, BF 20, CE 29, DF 26, DG 16, EF 24, EG 12. What is the total weight of its minimum spanning tree? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A directed graph has the vertices A, B, C, D, E and the edges A to E, B to A, B to C, C to A, C to E, D to A, D to C, D to E. Kahn's algorithm repeatedly removes a vertex with in-degree 0, choosing the first in alphabetical order when there are several. Give the topological order, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A delivery company models a city as a directed graph in which some roads give a refund, so their cost is negative. Evaluate the choice of algorithm for finding the cheapest routes. <span class="xm">[5]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
