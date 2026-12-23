---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 39
page: "paper"
paper: "CH39"
marks: 58
type: "paper"
markscheme: "39 Mark Scheme"
chapters: [39]
tags: ["oc/paper", "oc/ch39"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 39"]]})
```

> [!tabs]
> [[39 Source Notes|Source]] [[39 Simple Notes|Simple]] [[39 Derivations|Proofs]] [[39 Flashcards|Flashcards]] [[39 Practice Questions|Questions]] **Paper** [[39 Mark Scheme|Mark scheme]] [[39 Definitions|Defs]] [[39 Equations|Eqns]] [[38 Exam Paper|◀ 38]] [[40 Exam Paper|40 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/39 Network flow and matching/39 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH39 · Chapter paper
> **Chapter 39: Network flow and matching**
> Time allowed: **1 hour** · Total: **58 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[39 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/39 Network flow and matching/39 Exam Paper.md", "code": "CH39", "mins": 60, "qs": [[1, 10], [2, 11], [3, 10], [4, 11], [5, 10], [6, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH39", "paper": "01 Chapters/39 Network flow and matching/39 Exam Paper.md", "marks": 58, "mins": 60, "chapter": 39})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH39", "where": "paper", "marks": 58, "ms": "01 Chapters/39 Network flow and matching/39 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/39 Network flow and matching/39 Exam Paper.md", "ms": "01 Chapters/39 Network flow and matching/39 Mark Scheme.md", "code": "CH39", "marks": 58})
```

<span class="xq">1</span> This question is about **minimum cuts**.

<span class="xp">(a)</span> A flow network has these edges and capacities: s to a: 13, s to b: 13, a to b: 8, b to c: 2, b to t: 4, c to t: 5. It has exactly one minimum cut (S, T). List the vertices in S, the side containing s, in alphabetical order. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Some edges of a network are given as flow/capacity: s to c: 2/17; b to c: 4/10; b to t: 5/18. By how much can the flow be increased along the residual path s, c, b, t? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Edmonds-Karp is run on this network, searching neighbours in alphabetical order: s to a: 8, s to b: 9, a to b: 3, a to c: 2, a to d: 7, b to c: 6, c to d: 2, c to t: 13, d to t: 3. List the amount added by each augmenting path, in order. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **Edmonds-Karp trace**.

<span class="xp">(a)</span> Edmonds-Karp is run on this network, searching neighbours in alphabetical order: s to a: 8, s to b: 14, s to c: 3, s to d: 6, a to b: 2, a to c: 8, a to t: 7, b to c: 8, b to d: 4, c to d: 5, c to t: 10, d to t: 5. List the amount added by each augmenting path, in order. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Some edges of a network are given as flow/capacity: s to e: 7/19; e to d: 1/14; a to d: 4/8; a to t: 3/18. By how much can the flow be increased along the residual path s, e, d, a, t? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A flow network has these edges and capacities: s to a: 5, s to b: 13, s to c: 8, a to b: 9, a to t: 5, b to c: 7, b to t: 9, c to t: 10. Find the value of the maximum flow from s to t. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **minimum cuts**.

<span class="xp">(a)</span> A flow network has these edges and capacities: s to a: 13, s to b: 8, s to c: 13, a to b: 8, a to c: 6, b to c: 2, b to t: 8, c to t: 4. It has exactly one minimum cut (S, T). List the vertices in S, the side containing s, in alphabetical order. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Edmonds-Karp is run on this network, searching neighbours in alphabetical order: s to a: 3, s to b: 5, s to d: 5, a to b: 5, a to d: 8, a to t: 6, b to c: 3, b to d: 2, c to d: 2, c to t: 12, d to t: 13. List the amount added by each augmenting path, in order. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Some edges of a network are given as flow/capacity: s to b: 6/7; c to b: 3/7; c to t: 8/11. By how much can the flow be increased along the residual path s, b, c, t? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **augmenting paths**.

<span class="xp">(a)</span> Some edges of a network are given as flow/capacity: s to c: 1/12; e to c: 4/9; e to t: 5/14. By how much can the flow be increased along the residual path s, c, e, t? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Edmonds-Karp is run on this network, searching neighbours in alphabetical order: s to a: 14, s to b: 4, a to b: 9, a to c: 5, a to t: 10, b to c: 2, b to t: 7, c to t: 3. List the amount added by each augmenting path, in order. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A flow network has these edges and capacities: s to a: 3, s to b: 10, s to d: 12, a to c: 7, a to d: 3, b to c: 3, c to d: 2, c to t: 9, d to t: 5. Find the value of the maximum flow from s to t. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **maximum flow**.

<span class="xp">(a)</span> A flow network has these edges and capacities: s to a: 11, s to b: 6, s to c: 8, a to b: 2, a to c: 4, a to d: 9, a to t: 10, b to c: 2, b to d: 9, b to t: 9, c to t: 4, d to t: 5. Find the value of the maximum flow from s to t. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Each worker can do these jobs: Ana: 4; Ben: 1, 2; Cy: 3, 4; Dee: 2. Each worker takes at most one job and each job at most one worker. What is the size of the largest matching? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A flow network has these edges and capacities: s to a: 4, s to b: 4, a to b: 9, a to t: 8, b to t: 11. It has exactly one minimum cut (S, T). List the vertices in S, the side containing s, in alphabetical order. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A university must assign students to projects. Each student lists acceptable projects, and each project has a limit on numbers. Explain how to solve this with maximum flow and why the answer is correct. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
