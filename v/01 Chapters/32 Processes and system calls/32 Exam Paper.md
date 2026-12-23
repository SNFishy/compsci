---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 32
page: "paper"
paper: "CH32"
marks: 59
type: "paper"
markscheme: "32 Mark Scheme"
chapters: [32]
tags: ["oc/paper", "oc/ch32"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 32"]]})
```

> [!tabs]
> [[32 Source Notes|Source]] [[32 Simple Notes|Simple]] [[32 Derivations|Proofs]] [[32 Flashcards|Flashcards]] [[32 Practice Questions|Questions]] **Paper** [[32 Mark Scheme|Mark scheme]] [[32 Definitions|Defs]] [[32 Equations|Eqns]] [[31 Exam Paper|◀ 31]] [[33 Exam Paper|33 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/32 Processes and system calls/32 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH32 · Chapter paper
> **Chapter 32: Processes and system calls**
> Time allowed: **1 hour** · Total: **59 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[32 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/32 Processes and system calls/32 Exam Paper.md", "code": "CH32", "mins": 60, "qs": [[1, 10], [2, 11], [3, 10], [4, 11], [5, 11], [6, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH32", "paper": "01 Chapters/32 Processes and system calls/32 Exam Paper.md", "marks": 59, "mins": 60, "chapter": 32})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH32", "where": "paper", "marks": 59, "ms": "01 Chapters/32 Processes and system calls/32 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/32 Processes and system calls/32 Exam Paper.md", "ms": "01 Chapters/32 Processes and system calls/32 Mark Scheme.md", "code": "CH32", "marks": 59})
```

<span class="xq">1</span> This question is about **system calls**.

<span class="xp">(a)</span> A program writes 24000 records. Each write system call has an overhead of 250 ns. With buffering, one call writes 10 records. How many milliseconds of overhead does buffering save? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> 
```python
import os
for i in range(3):
    os.fork()
print('x')
```
All calls to fork succeed. How many times is x printed? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A program copies 852741 bytes from a file with read system calls that each return up to 4096 bytes, and each call fills the buffer except possibly the last. How many of these calls return data? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Each time slice lasts 200 microseconds and is followed by a context switch of 10 microseconds. Every slice is fully used. What percentage of the total time is spent on context switches? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **system calls**.

<span class="xp">(a)</span> A program copies 496753 bytes from a file with read system calls that each return up to 16 bytes, and each call fills the buffer except possibly the last. How many of these calls return data? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A program writes 49000 records. Each write system call has an overhead of 200 ns. With buffering, one call writes 200 records. How many milliseconds of overhead does buffering save? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> 
```python
import os
x = 6
pid = os.fork()
if pid == 0:
    x = x + 5
else:
    os.wait()
    x = x + 8
x = x + 3
print(x)
```
The fork succeeds. Give the two numbers in the order in which they appear on the screen, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> 
```python
import os
for i in range(2):
    os.fork()
print('x')
```
All calls to fork succeed. How many times is x printed? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **context switches**.

<span class="xp">(a)</span> A system makes 2500 context switches per second, and each takes 2 microseconds. How many milliseconds of each second are spent on switching? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A program copies 537249 bytes from a file with read system calls that each return up to 1024 bytes, and each call fills the buffer except possibly the last. How many of these calls return data? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> 
```python
import os
x = 3
pid = os.fork()
if pid == 0:
    x = x - 7
else:
    os.wait()
    x = x + 5
x = x + 9
print(x)
```
The fork succeeds. Give the two numbers in the order in which they appear on the screen, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> 
```python
import os
total = 0
for i in range(4):
    if os.fork() == 0:
        os._exit(i * 2 + 4)
for i in range(4):
    pid, status = os.wait()
    total += os.waitstatus_to_exitcode(status)
print(total)
```
All the forks succeed. What does the program print? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **context switches**.

<span class="xp">(a)</span> Each time slice lasts 2000 microseconds and is followed by a context switch of 1 microseconds. Every slice is fully used. What percentage of the total time is spent on context switches? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> 
```python
import os
x = 15
pid = os.fork()
if pid == 0:
    x = x + 3
else:
    os.wait()
    x = x + 2
x = x + 1
print(x)
```
The fork succeeds. Give the two numbers in the order in which they appear on the screen, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A program writes 21000 records. Each write system call has an overhead of 100 ns. With buffering, one call writes 20 records. How many milliseconds of overhead does buffering save? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> 
```python
import os
for i in range(4):
    os.fork()
if os.fork() == 0:
    os.fork()
    os.fork()
print('x')
```
All calls to fork succeed. How many new processes are created, not counting the original? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **fork and wait**.

<span class="xp">(a)</span> 
```python
import os
x = 15
pid = os.fork()
if pid == 0:
    x = x + 6
else:
    os.wait()
    x = x + 2
x = x + 9
print(x)
```
The fork succeeds. Give the two numbers in the order in which they appear on the screen, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> 
```python
import os
for i in range(3):
    os.fork()
if os.fork() == 0:
    os.fork()
    os.fork()
    os.fork()
print('x')
```
All calls to fork succeed. How many new processes are created, not counting the original? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A program writes 45000 records. Each write system call has an overhead of 150 ns. With buffering, one call writes 200 records. How many milliseconds of overhead does buffering save? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A system makes 500 context switches per second, and each takes 4 microseconds. How many milliseconds of each second are spent on switching? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> Explain how the hardware and the kernel work together so that a faulty or hostile program cannot take over the computer. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
