---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 2
page: "paper"
paper: "CH02"
marks: 59
type: "paper"
markscheme: "02 Mark Scheme"
chapters: [2]
tags: ["oc/paper", "oc/ch02"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 2"]]})
```

> [!tabs]
> [[02 Source Notes|Source]] [[02 Simple Notes|Simple]] [[02 Derivations|Proofs]] [[02 Flashcards|Flashcards]] [[02 Practice Questions|Questions]] **Paper** [[02 Mark Scheme|Mark scheme]] [[02 Definitions|Defs]] [[02 Equations|Eqns]] [[01 Exam Paper|◀ 1]] [[03 Exam Paper|3 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/02 Functions, recursion and scope/02 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH02 · Chapter paper
> **Chapter 2: Functions, recursion and scope**
> Time allowed: **1 hour** · Total: **59 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[02 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/02 Functions, recursion and scope/02 Exam Paper.md", "code": "CH02", "mins": 60, "qs": [[1, 10], [2, 11], [3, 11], [4, 11], [5, 11], [6, 5]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH02", "paper": "01 Chapters/02 Functions, recursion and scope/02 Exam Paper.md", "marks": 59, "mins": 60, "chapter": 2})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH02", "where": "paper", "marks": 59, "ms": "01 Chapters/02 Functions, recursion and scope/02 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/02 Functions, recursion and scope/02 Exam Paper.md", "ms": "01 Chapters/02 Functions, recursion and scope/02 Mark Scheme.md", "code": "CH02", "marks": 59})
```

<span class="xq">1</span> This question is about **recursion**.

<span class="xp">(a)</span> 
```python
def t(n):
    if n < 3:
        return 2
    return t(n - 1) + t(n - 3) + 3

print(t(6))
```

What is output? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> 
```text
procedure change(x : byVal, y : byRef)
    x = x + 7
    y = y * 4 + x
endprocedure

a = 2
b = 12
change(a, b)
print(a, b)
```

Give the values of a and b that are output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> 
```python
def g(a, b):
    if b == 0:
        return 0
    if b % 2 == 1:
        return a + g(a * 2, b // 2)
    return g(a * 2, b // 2)

print(g(8, 5))
```

What is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **map, filter and reduce**.

<span class="xp">(a)</span> 
```python
from functools import reduce
nums = [2, 3, 11, 7, 1]
print(reduce(lambda a, b: a + b * 4, nums, 0))
```

What is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> 
```python
def h(n):
    if n <= 0:
        return n
    return h(n - 1) + 1
```

How many calls of `h` are made in total when `h(39)` is evaluated, counting the first call? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> 
```text
procedure change(x : byRef, y : byRef)
    x = x + 2
    y = y * 4 + x
endprocedure

a = 14
b = 4
change(a, b)
print(a, b)
```

Give the values of a and b that are output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> 
```python
def f(n):
    if n == 0:
        return 1
    return 3 * f(n - 1) - 1

print(f(4))
```

What is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **scope**.

<span class="xp">(a)</span> 
```python
x = 19

def f(y):
    x = y * 2
    return x + 1

z = f(2)
print(x, z)
```

Give the two values output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> 
```text
procedure change(x : byVal, y : byRef)
    x = x + 6
    y = y * 2 + x
endprocedure

a = 3
b = 15
change(a, b)
print(a, b)
```

Give the values of a and b that are output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> $f(x) = 2x + 8$ and $g(x) = x^2 + 3$. Find $(f \circ g)(7)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> 
```python
def g(a, b):
    if b == 0:
        return a
    return g(b, a % b)

print(g(28, 23))
```

What is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **scope**.

<span class="xp">(a)</span> 
```python
x = 3

def f(y):
    global x
    x = y * 3
    return x + 2

z = f(5)
print(x, z)
```

Give the two values output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> 
```python
def g(a, b):
    if b == 0:
        return a
    return g(b, a % b)

print(g(48, 37))
```

What is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> 
```python
def h(n):
    if n <= 0:
        return n
    return h(n - 3) + 1
```

How many calls of `h` are made in total when `h(4)` is evaluated, counting the first call? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> 
```python
nums = [3, 2, 6, 1, 7]
a = filter(lambda x: x > 8, nums)
b = map(lambda x: x - 8, a)
print(sum(b))
```

What is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **recursion**.

<span class="xp">(a)</span> 
```python
def f(n):
    if n == 0:
        return 0
    return 4 * f(n - 1) - 2

print(f(4))
```

What is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> 
```text
procedure change(x : byVal, y : byRef)
    x = x + 6
    y = y * 4 + x
endprocedure

a = 2
b = 5
change(a, b)
print(a, b)
```

Give the values of a and b that are output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> 
```python
x = 11

def f(y):
    global x
    x = y * 3
    return x + 1

z = f(2)
print(x, z)
```

Give the two values output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> $f(x) = 6x + 3$ and $g(x) = x^2 - 9$. Find $(f \circ g)(1)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> Discuss whether a programmer should use recursion or iteration to process a structure such as a folder that contains files and other folders. <span class="xm">[5]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
