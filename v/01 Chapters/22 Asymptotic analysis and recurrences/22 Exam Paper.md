---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 22
page: "paper"
paper: "CH22"
marks: 59
type: "paper"
markscheme: "22 Mark Scheme"
chapters: [22]
tags: ["oc/paper", "oc/ch22"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 22"]]})
```

> [!tabs]
> [[22 Source Notes|Source]] [[22 Simple Notes|Simple]] [[22 Derivations|Proofs]] [[22 Flashcards|Flashcards]] [[22 Practice Questions|Questions]] **Paper** [[22 Mark Scheme|Mark scheme]] [[22 Definitions|Defs]] [[22 Equations|Eqns]] [[21 Exam Paper|◀ 21]] [[23 Exam Paper|23 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/22 Asymptotic analysis and recurrences/22 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH22 · Chapter paper
> **Chapter 22: Asymptotic analysis and recurrences**
> Time allowed: **1 hour** · Total: **59 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[22 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/22 Asymptotic analysis and recurrences/22 Exam Paper.md", "code": "CH22", "mins": 60, "qs": [[1, 11], [2, 10], [3, 10], [4, 12], [5, 10], [6, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH22", "paper": "01 Chapters/22 Asymptotic analysis and recurrences/22 Exam Paper.md", "marks": 59, "mins": 60, "chapter": 22})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH22", "where": "paper", "marks": 59, "ms": "01 Chapters/22 Asymptotic analysis and recurrences/22 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/22 Asymptotic analysis and recurrences/22 Exam Paper.md", "ms": "01 Chapters/22 Asymptotic analysis and recurrences/22 Mark Scheme.md", "code": "CH22", "marks": 59})
```

<span class="xq">1</span> This question is about **definitions**.

<span class="xp">(a)</span> To show that $n + 43 = O(n)$ with the constant $c = 6$, you need $n + 43 \le 6n$ for all $n \ge n_0$. What is the smallest integer $n_0$ that works? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> What does this program print?
```python
count = 0
for i in range(1, 32):
    for j in range(i):
        count += 1
print(count)
```
<span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> In the recursion tree of $T(n) = 2T(n/4) + n^2$ with $n = 4096$, the root is level 0. What is the total work done on level 4, outside the recursive calls? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> $T(n) = 4T(n/4) + n$ for $n > 1$, and $T(1) = 4$. Find $T(64)$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **definitions**.

<span class="xp">(a)</span> To show that $3n^2 + 68n = O(n^2)$ with the constant $c = 8$, what is the smallest integer $n_0 \ge 1$ for which $3n^2 + 68n \le 8n^2$ for all $n \ge n_0$? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> $T(n) = 3T(n/2) + n^2$ for $n > 1$, and $T(1) = 3$. Find $T(32)$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Find the critical exponent $\log_b a$ used in the master theorem for $T(n) = 17T(n/3) + f(n)$. Give 3 significant figures. <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> In the recursion tree of $T(n) = 5T(n/2) + n$, the root is level 0. How many nodes are on level 2? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> What does this program print?
```python
count = 0
for i in range(1, 13):
    for j in range(i):
        count += 1
print(count)
```
<span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **master theorem**.

<span class="xp">(a)</span> Find the critical exponent $\log_b a$ used in the master theorem for $T(n) = 23T(n/3) + f(n)$. Give 3 significant figures. <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> What does this program print?
```python
count = 0
for i in range(1, 17):
    for j in range(i):
        count += 1
print(count)
```
<span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> To show that $5n + 56 = O(n)$ with the constant $c = 8$, you need $5n + 56 \le 8n$ for all $n \ge n_0$. What is the smallest integer $n_0$ that works? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> In the recursion tree of $T(n) = 2T(n/2) + n$, the root is level 0. How many nodes are on level 3? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> $T(n) = 3T(n/3) + n$ for $n > 1$, and $T(1) = 5$. Find $T(27)$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **definitions**.

<span class="xp">(a)</span> To show that $6n^2 + 80n = O(n^2)$ with the constant $c = 7$, what is the smallest integer $n_0 \ge 1$ for which $6n^2 + 80n \le 7n^2$ for all $n \ge n_0$? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> What does this program print?
```python
count = 0
i = 1
while i <= 557:
    for j in range(i):
        count += 1
    i = i * 2
print(count)
```
<span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Find the critical exponent $\log_b a$ used in the master theorem for $T(n) = 27T(n/5) + f(n)$. Give 3 significant figures. <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> $T(n) = 2T(n/4) + 1$ for $n > 1$, and $T(1) = 3$. Find $T(64)$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> $T(n) = 3T(n/2) + 1$ for $n > 1$, and $T(1) = 1$. Find $T(32)$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **master theorem**.

<span class="xp">(a)</span> Find the critical exponent $\log_b a$ used in the master theorem for $T(n) = 18T(n/7) + f(n)$. Give 3 significant figures. <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> To show that $2n^2 + 21n = O(n^2)$ with the constant $c = 7$, what is the smallest integer $n_0 \ge 1$ for which $2n^2 + 21n \le 7n^2$ for all $n \ge n_0$? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> In the recursion tree of $T(n) = 4T(n/4) + n$ with $n = 64$, the root is level 0. What is the total work done on level 2, outside the recursive calls? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> What does this program print?
```python
count = 0
i = 1
while i <= 769:
    for j in range(i):
        count += 1
    i = i * 2
print(count)
```
<span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> Find the critical exponent $\log_b a$ used in the master theorem for $T(n) = 22T(n/6) + f(n)$. Give 3 significant figures. <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> Explain how you would find the running time of a new divide and conquer algorithm, and what the result does and does not tell you about its speed in practice. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
