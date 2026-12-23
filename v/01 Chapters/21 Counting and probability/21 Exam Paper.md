---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 21
page: "paper"
paper: "CH21"
marks: 59
type: "paper"
markscheme: "21 Mark Scheme"
chapters: [21]
tags: ["oc/paper", "oc/ch21"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 21"]]})
```

> [!tabs]
> [[21 Source Notes|Source]] [[21 Simple Notes|Simple]] [[21 Derivations|Proofs]] [[21 Flashcards|Flashcards]] [[21 Practice Questions|Questions]] **Paper** [[21 Mark Scheme|Mark scheme]] [[21 Definitions|Defs]] [[21 Equations|Eqns]] [[20 Exam Paper|◀ 20]] [[22 Exam Paper|22 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/21 Counting and probability/21 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH21 · Chapter paper
> **Chapter 21: Counting and probability**
> Time allowed: **1 hour** · Total: **59 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[21 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/21 Counting and probability/21 Exam Paper.md", "code": "CH21", "mins": 60, "qs": [[1, 11], [2, 11], [3, 11], [4, 11], [5, 10], [6, 5]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH21", "paper": "01 Chapters/21 Counting and probability/21 Exam Paper.md", "marks": 59, "mins": 60, "chapter": 21})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH21", "where": "paper", "marks": 59, "ms": "01 Chapters/21 Counting and probability/21 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/21 Counting and probability/21 Exam Paper.md", "ms": "01 Chapters/21 Counting and probability/21 Mark Scheme.md", "code": "CH21", "marks": 59})
```

<span class="xq">1</span> This question is about **pigeonhole principle**.

<span class="xp">(a)</span> Items are placed in 17 boxes. What is the smallest number of items that guarantees that some box holds at least 4, however they are placed? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Each of 6 servers is busy with probability 0.2, independently. What is the probability that exactly 3 of them are busy? Give 3 significant figures. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> 4% of logins are malicious. A check flags 80% of those that are malicious and 2% of those that are not. One of the logins is flagged. What is the probability that it is malicious? Give a decimal to 3 significant figures. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A team of 5 is chosen from 6 people. The order does not matter. How many teams are possible? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **counting rules**.

<span class="xp">(a)</span> How many integers from 1 to 185 are divisible by 4 or by 6 (or both)? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Each of 6 servers is busy with probability 0.5, independently. What is the probability that exactly 1 of them is busy? Give 3 significant figures. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> In how many different ways can the letters of PIXEL be arranged? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A list holds 11 different items in random order, with all orders equally likely. What is the expected number of inversions (pairs in the wrong order)? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **counting rules**.

<span class="xp">(a)</span> How many integers from 1 to 745 are divisible by 3 or by 5 (or both)? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> 3 different jobs are given to 3 different people chosen from 6. How many ways are there to do this? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> In how many different ways can the letters of COFFEE be arranged? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> 257 packets are sent, and each is lost with probability 0.05, independently. What is the expected number of lost packets? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> Items are placed in 4 boxes. What is the smallest number of items that guarantees that some box holds at least 6, however they are placed? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **pigeonhole principle**.

<span class="xp">(a)</span> Items are placed in 10 boxes. What is the smallest number of items that guarantees that some box holds at least 5, however they are placed? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> 4% of logins are malicious. A check flags 95% of those that are malicious and 3% of those that are not. One of the logins is flagged. What is the probability that it is malicious? Give a decimal to 3 significant figures. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Each of 4 servers is busy with probability 0.25, independently. What is the probability that exactly 2 of them are busy? Give 3 significant figures. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A code uses 5 different symbols chosen from 7, and order matters. How many codes are there? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **counting rules**.

<span class="xp">(a)</span> Passwords of length 5 are made from the letters a to f (6 symbols) and digits (10 symbols). Repeats are allowed. How many passwords contain at least one of digits? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> 2% of logins are malicious. A check flags 85% of those that are malicious and 3% of those that are not. One of the logins is flagged. What is the probability that it is malicious? Give a decimal to 3 significant figures. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> 23 keys are hashed independently and uniformly into 365 slots. What is the probability that at least two keys share a slot? Give 3 significant figures (work it out exactly, not with the approximation). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A developer gives each uploaded file a random 32-bit identifier and says that a clash is impossible because there are over 4 billion values. Evaluate this claim. <span class="xm">[5]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
