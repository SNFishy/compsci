---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 20
page: "paper"
paper: "CH20"
marks: 59
type: "paper"
markscheme: "20 Mark Scheme"
chapters: [20]
tags: ["oc/paper", "oc/ch20"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 20"]]})
```

> [!tabs]
> [[20 Source Notes|Source]] [[20 Simple Notes|Simple]] [[20 Derivations|Proofs]] [[20 Flashcards|Flashcards]] [[20 Practice Questions|Questions]] **Paper** [[20 Mark Scheme|Mark scheme]] [[20 Definitions|Defs]] [[20 Equations|Eqns]] [[19 Exam Paper|◀ 19]] [[21 Exam Paper|21 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/20 Proof and induction for algorithms/20 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH20 · Chapter paper
> **Chapter 20: Proof and induction for algorithms**
> Time allowed: **1 hour** · Total: **59 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[20 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/20 Proof and induction for algorithms/20 Exam Paper.md", "code": "CH20", "mins": 60, "qs": [[1, 10], [2, 11], [3, 11], [4, 10], [5, 11], [6, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH20", "paper": "01 Chapters/20 Proof and induction for algorithms/20 Exam Paper.md", "marks": 59, "mins": 60, "chapter": 20})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH20", "where": "paper", "marks": 59, "ms": "01 Chapters/20 Proof and induction for algorithms/20 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/20 Proof and induction for algorithms/20 Exam Paper.md", "ms": "01 Chapters/20 Proof and induction for algorithms/20 Mark Scheme.md", "code": "CH20", "marks": 59})
```

<span class="xq">1</span> This question is about **termination**.

<span class="xp">(a)</span> Euclid's algorithm repeats `a, b = b, a % b` while b is not 0. It starts with a = 159 and b = 25. How many times does the loop body run? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Someone claims that $n^2 + n + 11$ is prime for every natural number $n \ge 0$. Find the smallest n that is a counterexample. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Postage is made up from 4p and 7p stamps, as many as you like of each. Find the smallest n such that every amount of n pence or more can be made. (This n is where the base cases of a strong induction start.) <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **strong induction**.

<span class="xp">(a)</span> Postage is made up from 8p and 11p stamps, as many as you like of each. Find the smallest n such that every amount of n pence or more can be made. (This n is where the base cases of a strong induction start.) <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> What does this program print? An invariant will save you from tracing every step.
```python
a, b, total = 36, 23, 0
while a > 0:
    if a % 2 == 1:
        total = total + b
    a = a // 2
    b = b * 2
print(total)
```
<span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Use a formula to find $1 + 2 + 3 + \dots + 113$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> The value of n strictly decreases, so this loop stops. What does it print?
```python
n = 83
steps = 0
while n > 0:
    n = n - 6
    steps += 1
print(steps)
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **loop invariants**.

<span class="xp">(a)</span> What does this program print? An invariant will save you from tracing every step.
```python
q, rem = 0, 59
while rem >= 6:
    rem = rem - 6
    q = q + 1
print(q * 100 + rem)
```
<span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Use Euclid's algorithm to find the greatest common divisor of 332 and 25. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> What does this program print?
```python
def f(n):
    if n == 0:
        return 2
    return 3 * f(n - 1) + 6
print(f(5))
```
<span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> The variant n strictly decreases, so this loop stops. What does it print?
```python
n = 643
steps = 0
while n > 0:
    n = n // 3
    steps += 1
print(steps)
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **termination**.

<span class="xp">(a)</span> The value of n strictly decreases, so this loop stops. What does it print?
```python
n = 142
steps = 0
while n > 0:
    n = n - 6
    steps += 1
print(steps)
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Find $1 + 2 + 4 + 8 + \dots + 2^{7}$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> What does this program print?
```python
def f(n):
    if n == 0:
        return 4
    return 3 * f(n - 1) + 3
print(f(6))
```
<span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Someone claims that $n^2 + n + 7$ is prime for every natural number $n \ge 0$. Find the smallest n that is a counterexample. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **termination**.

<span class="xp">(a)</span> The value of n strictly decreases, so this loop stops. What does it print?
```python
n = 194
steps = 0
while n > 0:
    n = n - 4
    steps += 1
print(steps)
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Postage is made up from 7p and 11p stamps, as many as you like of each. Find the smallest n such that every amount of n pence or more can be made. (This n is where the base cases of a strong induction start.) <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Someone claims that $n^2 \le 6n + 6$ for every natural number n. Find the smallest n that is a counterexample. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> The sum of the first n odd numbers is $n^2$. Find $1 + 3 + 5 + \dots + 77$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> Explain how you would prove that insertion sort is totally correct. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
