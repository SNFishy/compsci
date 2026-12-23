---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 30
page: "paper"
paper: "CH30"
marks: 62
type: "paper"
markscheme: "30 Mark Scheme"
chapters: [30]
tags: ["oc/paper", "oc/ch30"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 30"]]})
```

> [!tabs]
> [[30 Source Notes|Source]] [[30 Simple Notes|Simple]] [[30 Derivations|Proofs]] [[30 Flashcards|Flashcards]] [[30 Practice Questions|Questions]] **Paper** [[30 Mark Scheme|Mark scheme]] [[30 Definitions|Defs]] [[30 Equations|Eqns]] [[29 Exam Paper|◀ 29]] [[31 Exam Paper|31 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/30 Greedy algorithms/30 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH30 · Chapter paper
> **Chapter 30: Greedy algorithms**
> Time allowed: **1 hour** · Total: **62 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[30 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/30 Greedy algorithms/30 Exam Paper.md", "code": "CH30", "mins": 60, "qs": [[1, 11], [2, 11], [3, 11], [4, 13], [5, 11], [6, 5]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH30", "paper": "01 Chapters/30 Greedy algorithms/30 Exam Paper.md", "marks": 62, "mins": 60, "chapter": 30})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH30", "where": "paper", "marks": 62, "ms": "01 Chapters/30 Greedy algorithms/30 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/30 Greedy algorithms/30 Exam Paper.md", "ms": "01 Chapters/30 Greedy algorithms/30 Mark Scheme.md", "code": "CH30", "marks": 62})
```

<span class="xq">1</span> This question is about **minimising lateness**.

<span class="xp">(a)</span> One machine runs these jobs from time 0 without gaps, given as (length, deadline): (5, 7), (2, 4), (3, 11). The lateness of a job is its finish time minus its deadline, or 0 if it is not late. What is the smallest possible value of the largest lateness? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Requests for a room are given as (start, finish): (16, 20), (13, 17), (10, 14), (16, 22), (7, 12), (4, 8), (12, 15). A request may start exactly when another ends. What is the largest number of requests that can be accepted? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> The symbols A, B, C, D, E occur 24, 4, 19, 17, 12 times in a message (in that order). How many bits does the message need with a Huffman code (not counting the code table)? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **Huffman coding**.

<span class="xp">(a)</span> The symbols A, B, C, D, E, F occur 2, 6, 10, 30, 6, 24 times in a message (in that order). How many bits does a Huffman code save compared with a fixed-length code of 3 bits per symbol (ignore the code table)? <span class="xm">[5]</span>

> [!answerlines|6]
>

<span class="xp">(b)</span> A machine has coins of 1, 7, 8. It pays 13 by always using the largest coin that fits. How many more coins does it use than the best possible payment? (Answer 0 if it is already the best.) <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A machine has coins of 1, 6, 10. It pays 23 by always using the largest coin that fits. How many coins does it use? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **greedy change-giving**.

<span class="xp">(a)</span> A machine has coins of 1, 9, 13. It pays 20 by always using the largest coin that fits. How many more coins does it use than the best possible payment? (Answer 0 if it is already the best.) <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> One machine runs these jobs from time 0 without gaps, given as (length, deadline): (1, 18), (3, 19), (6, 3), (1, 13), (5, 17). The lateness of a job is its finish time minus its deadline, or 0 if it is not late. What is the smallest possible value of the largest lateness? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Requests for a room are given as (start, finish): (10, 14), (14, 20), (16, 22), (9, 15), (14, 19), (1, 6). A request may start exactly when another ends. What is the largest number of requests that can be accepted? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **Huffman coding**.

<span class="xp">(a)</span> The symbols A, B, C, D, E, F occur 7, 12, 18, 1, 13, 26 times in a message (in that order). How many bits does a Huffman code save compared with a fixed-length code of 3 bits per symbol (ignore the code table)? <span class="xm">[5]</span>

> [!answerlines|6]
>

<span class="xp">(b)</span> A bag holds 16 kg. The goods can be divided: A has 9 kg worth 117 in total, B has 8 kg worth 96 in total, C has 3 kg worth 27 in total, D has 6 kg worth 66 in total. What is the greatest total value that fits? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A bag holds 15 kg. The goods can be divided: A has 8 kg worth 32 in total, B has 4 kg worth 48 in total, C has 7 kg worth 63 in total. What is the greatest total value that fits? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **interval scheduling**.

<span class="xp">(a)</span> Requests for a room are given as (start, finish): (5, 8), (13, 20), (15, 17), (0, 2), (12, 18), (16, 23). A request may start exactly when another ends. What is the largest number of requests that can be accepted? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A machine has coins of 1, 4, 9. It pays 13 by always using the largest coin that fits. How many more coins does it use than the best possible payment? (Answer 0 if it is already the best.) <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> One machine runs these jobs from time 0 without gaps, given as (length, deadline): (2, 14), (4, 11), (1, 5), (2, 4). The lateness of a job is its finish time minus its deadline, or 0 if it is not late. What is the smallest possible value of the largest lateness? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> Discuss how you would decide whether a greedy algorithm is suitable for a new optimisation problem. <span class="xm">[5]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
