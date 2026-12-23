---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 14
page: "paper"
paper: "CH14"
marks: 59
type: "paper"
markscheme: "14 Mark Scheme"
chapters: [14]
tags: ["oc/paper", "oc/ch14"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 14"]]})
```

> [!tabs]
> [[14 Source Notes|Source]] [[14 Simple Notes|Simple]] [[14 Derivations|Proofs]] [[14 Flashcards|Flashcards]] [[14 Practice Questions|Questions]] **Paper** [[14 Mark Scheme|Mark scheme]] [[14 Definitions|Defs]] [[14 Equations|Eqns]] [[13 Exam Paper|◀ 13]] [[15 Exam Paper|15 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/14 Trees, graphs and pathfinding/14 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH14 · Chapter paper
> **Chapter 14: Trees, graphs and pathfinding**
> Time allowed: **1 hour** · Total: **59 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[14 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/14 Trees, graphs and pathfinding/14 Exam Paper.md", "code": "CH14", "mins": 60, "qs": [[1, 10], [2, 10], [3, 11], [4, 11], [5, 11], [6, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH14", "paper": "01 Chapters/14 Trees, graphs and pathfinding/14 Exam Paper.md", "marks": 59, "mins": 60, "chapter": 14})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH14", "where": "paper", "marks": 59, "ms": "01 Chapters/14 Trees, graphs and pathfinding/14 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/14 Trees, graphs and pathfinding/14 Exam Paper.md", "ms": "01 Chapters/14 Trees, graphs and pathfinding/14 Mark Scheme.md", "code": "CH14", "marks": 59})
```

<span class="xq">1</span> This question is about **tree traversals**.

<span class="xp">(a)</span> The values 45, 46, 86, 77, 72, 42, 57, 35 are inserted into an empty binary search tree in that order. Give the pre-order traversal of the tree. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> An undirected graph has this adjacency list. A: B; B: A, C, D; C: B, D; D: B, C, E, F; E: D, F; F: D, E. Give the order in which a breadth-first traversal starting at E visits the vertices. Neighbours are taken in alphabetical order. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A binary tree has root M. In the tree, M has left child A and right child F; A has left child N and right child K; F has left child B. Give the post-order traversal. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **binary search trees**.

<span class="xp">(a)</span> The values 26, 11, 84, 88, 45, 85, 86, 34, 72 are inserted into an empty binary search tree in that order. List the values that are compared with 34 when the tree is searched for 34, starting at the root and ending with 34. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> An undirected graph has this adjacency list. A: B, C, F; B: A, C, D; C: A, B, E; D: B, F; E: C, F; F: A, D, E. Give the order in which a depth-first traversal starting at F visits the vertices. Neighbours are taken in alphabetical order. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A graph has these undirected edges with weights: A-B 2, A-D 5, A-E 6, B-C 12, B-D 1, C-D 1, C-E 3, D-E 15. Use Dijkstra's algorithm to find the length of the shortest path from A to C. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **tree traversals**.

<span class="xp">(a)</span> A binary tree has root A. In the tree, A has left child H and right child P; H has left child M and right child F. Give the pre-order traversal. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A graph has these undirected edges with weights: A-B 9, A-C 12, A-D 14, A-E 7, B-C 15, B-E 11, C-D 9, C-E 12. In which order does Dijkstra's algorithm visit the vertices when it starts at A? Include A. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> An undirected graph has this adjacency list. A: B; B: A, C, D, E, F; C: B, D; D: B, C; E: B, F; F: B, E. Give the order in which a breadth-first traversal starting at A visits the vertices. Neighbours are taken in alphabetical order. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> In an A* search the open vertices are R (g = 6, h = 3), P (g = 6, h = 6), S (g = 9, h = 5), Q (g = 4, h = 2). Which vertex is expanded next? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **graphs**.

<span class="xp">(a)</span> A simple undirected graph has 8 vertices and 9 edges, with no loops. It is stored as a full adjacency matrix that holds 1 for an edge and 0 for no edge. How many entries of the matrix are 0? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> In an A* search the open vertices are W (g = 8, h = 13), Q (g = 15, h = 2), P (g = 6, h = 14), V (g = 15, h = 12). Which vertex is expanded next? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> The values 81, 53, 44, 25, 47, 65, 83 are inserted into an empty binary search tree in that order. List the values that are compared with 47 when the tree is searched for 47, starting at the root and ending with 47. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> An undirected graph has this adjacency list. A: B, C, F; B: A, D, E; C: A, D; D: B, C; E: B, F; F: A, E. Give the order in which a depth-first traversal starting at D visits the vertices. Neighbours are taken in alphabetical order. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **graph traversals**.

<span class="xp">(a)</span> An undirected graph has this adjacency list. A: B, D, F; B: A, C; C: B, D, E; D: A, C, E, F; E: C, D; F: A, D. Give the order in which a depth-first traversal starting at C visits the vertices. Neighbours are taken in alphabetical order. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A graph has these undirected edges with weights: A-B 9, A-D 9, B-C 7, B-D 9, C-D 2, C-E 9, D-E 10. Use Dijkstra's algorithm to find the length of the shortest path from A to E. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> In an A* search the open vertices are U (g = 9, h = 8), V (g = 10, h = 4), Q (g = 2, h = 8), S (g = 6, h = 3). Which vertex is expanded next? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> In an A* search the open vertices are U (g = 5, h = 6), W (g = 8, h = 11), R (g = 15, h = 6), T (g = 10, h = 5). Which vertex is expanded next? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A games developer needs characters to find their way across a large grid map in real time. Discuss whether Dijkstra's algorithm or the A* algorithm is more suitable. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
