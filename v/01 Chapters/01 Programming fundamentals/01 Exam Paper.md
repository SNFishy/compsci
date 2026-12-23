---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 1
page: "paper"
paper: "CH01"
marks: 58
type: "paper"
markscheme: "01 Mark Scheme"
chapters: [1]
tags: ["oc/paper", "oc/ch01"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 1"]]})
```

> [!tabs]
> [[01 Source Notes|Source]] [[01 Simple Notes|Simple]] [[01 Derivations|Proofs]] [[01 Flashcards|Flashcards]] [[01 Practice Questions|Questions]] **Paper** [[01 Mark Scheme|Mark scheme]] [[01 Definitions|Defs]] [[01 Equations|Eqns]] [[02 Exam Paper|2 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/01 Programming fundamentals/01 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH01 · Chapter paper
> **Chapter 1: Programming fundamentals**
> Time allowed: **1 hour** · Total: **58 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[01 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/01 Programming fundamentals/01 Exam Paper.md", "code": "CH01", "mins": 60, "qs": [[1, 10], [2, 10], [3, 11], [4, 11], [5, 11], [6, 5]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH01", "paper": "01 Chapters/01 Programming fundamentals/01 Exam Paper.md", "marks": 58, "mins": 60, "chapter": 1})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH01", "where": "paper", "marks": 58, "ms": "01 Chapters/01 Programming fundamentals/01 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/01 Programming fundamentals/01 Exam Paper.md", "ms": "01 Chapters/01 Programming fundamentals/01 Mark Scheme.md", "code": "CH01", "marks": 58})
```

<span class="xq">1</span> This question is about **strings**.

<span class="xp">(a)</span> 
```python
w = "ALGORITHM"
print(w[0:2] + w[3])
```

What is output? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> x = 9 and y = 4. Is this expression True or False?

`(x + y == 13 or y <= 1) and x > 3` <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A holiday plan is recorded as 39 days. Using DIV and MOD with 7, give the number of whole weeks and the days left over, in that order, separated by a comma. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> 
```python
n = 1440
print(n % 100 // 10)
```

What is output? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> 
```python
a, b, c = 17, 4, 7
if a > b and b > c:
    print(a - c)
elif a + b > 16:
    print(a + b)
elif c > a or c > b:
    print(c * 2)
else:
    print(0)
```

What is output? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **selection**.

<span class="xp">(a)</span> 
```python
a, b, c = 6, 16, 12
if a > b and b > c:
    print(a - c)
elif a + b > 17:
    print(a + b)
elif c > a or c > b:
    print(c * 2)
else:
    print(0)
```

What is output? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> x = 9 and y = 9. Is this expression True or False?

`not (x != y) or x > 3 and y <= 2` <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> 
```python
total = 0
for i in range(3, 18, 3):
    total = total + 10 - i
print(total)
```

What is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> 
```python
x = 5
n = 0
while x < 45:
    x = x * 3 + 2
    n = n + 1
print(n, x)
```

Give the two values output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **DIV and MOD**.

<span class="xp">(a)</span> 
```python
n = 2438
print(n // 1000 + n % 10)
```

What is output? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> 
```python
c = 0
for i in range(4):
    for j in range(3):
        c = c + 1
print(c)
```

What is output? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> 
```python
w = "VARIABLE"
print(w[1:4] + w[6])
```

What is output? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> 
```python
x = 4
n = 0
while x < 167:
    x = x * 3 + 4
    n = n + 1
print(n, x)
```

Give the two values output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> 
```python
a, b, c = 19, 12, 17
if a > b and b > c:
    print(a - c)
elif a + b > 11:
    print(a + b)
elif c > a or c > b:
    print(c * 2)
else:
    print(0)
```

What is output? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **DIV and MOD**.

<span class="xp">(a)</span> A farm order is recorded as 79 eggs. Using DIV and MOD with 12, give the number of whole dozens and the eggs left over, in that order, separated by a comma. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> 
```python
c = 0
for i in range(8):
    for j in range(4):
        c = c + 1
print(c)
```

What is output? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> 
```python
n = 7589
print(n % 100 - n // 100)
```

What is output? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> 
```python
a, b, c = 2, 7, 19
if a > b and b > c:
    print(a - c)
elif a + b > 10:
    print(a + b)
elif c > a or c > b:
    print(c * 2)
else:
    print(0)
```

What is output? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> 
```python
x = 4
n = 0
while x < 121:
    x = x * 3 + 4
    n = n + 1
print(n, x)
```

Give the two values output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **loops**.

<span class="xp">(a)</span> 
```python
total = 0
for i in range(4, 10, 1):
    total = total + i % 3
print(total)
```

What is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> x = 7 and y = 8. Is this expression True or False?

`x > 5 and y <= 7 or x != y` <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A farm order is recorded as 54 eggs. Using DIV and MOD with 12, give the number of whole dozens and the eggs left over, in that order, separated by a comma. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> 
```python
c = 0
for i in range(9):
    for j in range(i):
        c = c + 1
print(c)
```

What is output? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> 
```python
n = 7203
print(n // 10 % 10)
```

What is output? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A student writes a 300-line program with no constants, no input checks and variable names such as `a1` and `x`. Discuss how the program could be improved and why each change helps. <span class="xm">[5]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
