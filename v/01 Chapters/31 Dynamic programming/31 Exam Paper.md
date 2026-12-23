---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 31
page: "paper"
paper: "CH31"
marks: 59
type: "paper"
markscheme: "31 Mark Scheme"
chapters: [31]
tags: ["oc/paper", "oc/ch31"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 31"]]})
```

> [!tabs]
> [[31 Source Notes|Source]] [[31 Simple Notes|Simple]] [[31 Derivations|Proofs]] [[31 Flashcards|Flashcards]] [[31 Practice Questions|Questions]] **Paper** [[31 Mark Scheme|Mark scheme]] [[31 Definitions|Defs]] [[31 Equations|Eqns]] [[30 Exam Paper|◀ 30]] [[32 Exam Paper|32 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/31 Dynamic programming/31 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH31 · Chapter paper
> **Chapter 31: Dynamic programming**
> Time allowed: **1 hour** · Total: **59 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[31 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/31 Dynamic programming/31 Exam Paper.md", "code": "CH31", "mins": 60, "qs": [[1, 11], [2, 10], [3, 11], [4, 11], [5, 11], [6, 5]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH31", "paper": "01 Chapters/31 Dynamic programming/31 Exam Paper.md", "marks": 59, "mins": 60, "chapter": 31})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH31", "where": "paper", "marks": 59, "ms": "01 Chapters/31 Dynamic programming/31 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/31 Dynamic programming/31 Exam Paper.md", "ms": "01 Chapters/31 Dynamic programming/31 Mark Scheme.md", "code": "CH31", "marks": 59})
```

<span class="xq">1</span> This question is about **longest common subsequence**.

<span class="xp">(a)</span> What is the length of the longest common subsequence of `AACBDA` and `ACCBAA`? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Requests are given as (start, finish) with a value: (0, 2) value 5, (6, 12) value 6, (13, 14) value 4, (12, 15) value 1. Chosen requests must not overlap, but one may start exactly when another ends. What is the largest total value? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A robot climbs 6 stairs. Each move goes up by 1 or 2 stairs. In how many different ways can it reach the top exactly? (The order of the moves matters.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **counting with recurrences**.

<span class="xp">(a)</span> A robot climbs 7 stairs. Each move goes up by 2 or 3 or 4 stairs. In how many different ways can it reach the top exactly? (The order of the moves matters.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Numbers are chosen from the list `[9, 15, 1, 14, 9, 20]` so that no two chosen numbers are next to each other in the list. What is the largest possible sum? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> What is the length of the longest common subsequence of `BCBABAC` and `DBCACBC`? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **weighted intervals**.

<span class="xp">(a)</span> Requests are given as (start, finish) with a value: (0, 4) value 8, (1, 6) value 5, (0, 7) value 3, (9, 11) value 5, (11, 17) value 1. Chosen requests must not overlap, but one may start exactly when another ends. What is the largest total value? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A robot climbs 7 stairs. Each move goes up by 1 or 2 stairs. In how many different ways can it reach the top exactly? (The order of the moves matters.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A bag can carry 5 kg. The items, given as (value, weight in kg), are (12, 4), (18, 2), (10, 6). Each can be taken whole at most once. What is the greatest total value? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **counting with recurrences**.

<span class="xp">(a)</span> A robot climbs 6 stairs. Each move goes up by 1 or 3 stairs. In how many different ways can it reach the top exactly? (The order of the moves matters.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A bag can carry 7 kg. The items, given as (value, weight in kg), are (13, 6), (15, 2), (7, 2). Each can be taken whole at most once. What is the greatest total value? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> What is the length of the longest common subsequence of `AAABDA` and `DBAAC`? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **choosing with constraints**.

<span class="xp">(a)</span> Numbers are chosen from the list `[6, 14, 12, 9, 1, 3]` so that no two chosen numbers are next to each other in the list. What is the largest possible sum? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> What is the length of the longest common subsequence of `CDBCDA` and `ABACAAD`? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> In how many different ways can the amount 18 be made from coins of 1, 3, 4? There are plenty of each coin, and the order does not matter. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> Discuss when dynamic programming is a better choice than a greedy algorithm or plain recursion. <span class="xm">[5]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
