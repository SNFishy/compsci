---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 11
page: "paper"
paper: "CH11"
marks: 59
type: "paper"
markscheme: "11 Mark Scheme"
chapters: [11]
tags: ["oc/paper", "oc/ch11"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 11"]]})
```

> [!tabs]
> [[11 Source Notes|Source]] [[11 Simple Notes|Simple]] [[11 Derivations|Proofs]] [[11 Flashcards|Flashcards]] [[11 Practice Questions|Questions]] **Paper** [[11 Mark Scheme|Mark scheme]] [[11 Definitions|Defs]] [[11 Equations|Eqns]] [[10 Exam Paper|◀ 10]] [[12 Exam Paper|12 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/11 Operating systems and translators/11 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH11 · Chapter paper
> **Chapter 11: Operating systems and translators**
> Time allowed: **1 hour** · Total: **59 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[11 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/11 Operating systems and translators/11 Exam Paper.md", "code": "CH11", "mins": 60, "qs": [[1, 10], [2, 12], [3, 11], [4, 10], [5, 11], [6, 5]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH11", "paper": "01 Chapters/11 Operating systems and translators/11 Exam Paper.md", "marks": 59, "mins": 60, "chapter": 11})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH11", "where": "paper", "marks": 59, "ms": "01 Chapters/11 Operating systems and translators/11 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/11 Operating systems and translators/11 Exam Paper.md", "ms": "01 Chapters/11 Operating systems and translators/11 Mark Scheme.md", "code": "CH11", "marks": 59})
```

<span class="xq">1</span> This question is about **round robin**.

<span class="xp">(a)</span> Processes arrive together at time 0 and join the queue in this order, with the time each needs in brackets: A (1), B (5), C (2). They are scheduled by round robin with a time slice of 2. A process that finishes early gives up the rest of its slice, and switching takes no time. List the processes in the order in which they finish, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Lexical analysis splits this line of Python into tokens. Each keyword, identifier, number, operator, bracket and colon is one token. How many tokens are passed on to syntax analysis?
```python
y = (tax + price) * 84
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A program of priority 1 is running. At time 10 an interrupt from a timer (priority 6) arrives, and its service routine needs 4 ms. At time 13 an interrupt from a keyboard (priority 2) arrives, and its routine needs 6 ms. A higher number is a higher priority, times are in ms, and saving registers takes no time. Give the times at which the first and the second routine finish, in that order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A program of 165 KB is loaded using 16 KB pages. How many KB are wasted in the last page? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **tokens**.

<span class="xp">(a)</span> Lexical analysis splits this line of Python into tokens. Each keyword, identifier, number, operator, bracket and colon is one token. How many tokens are passed on to syntax analysis?
```python
total = count * 14 + x  # update
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A program of priority 1 is running. At time 17 an interrupt from a timer (priority 7) arrives, and its service routine needs 5 ms. At time 21 an interrupt from a network card (priority 4) arrives, and its routine needs 3 ms. A higher number is a higher priority, times are in ms, and saving registers takes no time. Give the times at which the first and the second routine finish, in that order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Jobs arrive together at time 0 and join the queue in this order, with the time each needs in brackets: A (11), B (3), C (9), D (12). They are run by shortest job first, each to completion. Find the mean waiting time (completion time minus the time needed). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A program of 129 KB is loaded using 16 KB pages. How many pages does it need? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> Processes arrive together at time 0 and join the queue in this order, with the time each needs in brackets: A (6), B (9), C (2). They are scheduled by round robin with a time slice of 2. A process that finishes early gives up the rest of its slice, and switching takes no time. List the processes in the order in which they finish, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **paging**.

<span class="xp">(a)</span> A program of 89 KB is loaded using 8 KB pages. How many KB are wasted in the last page? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Lexical analysis splits this line of Python into tokens. Each keyword, identifier, number, operator, bracket and colon is one token. How many tokens are passed on to syntax analysis?
```python
tax = count - y / (83 + 9)
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Processes arrive together at time 0 and join the queue in this order, with the time each needs in brackets: A (1), B (2), C (5). They are scheduled by round robin with a time slice of 3. A process that finishes early gives up the rest of its slice, and switching takes no time. List the completion times of A, B, C, in that order, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Jobs arrive together at time 0 and join the queue in this order, with the time each needs in brackets: A (1), B (6), C (10), D (4). They are run by shortest job first, each to completion. Find the mean waiting time (completion time minus the time needed). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **paging**.

<span class="xp">(a)</span> A program of 245 KB is loaded using 2 KB pages. How many pages does it need? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A program of priority 1 is running. At time 15 an interrupt from a printer (priority 2) arrives, and its service routine needs 6 ms. At time 19 an interrupt from a disk (priority 7) arrives, and its routine needs 2 ms. A higher number is a higher priority, times are in ms, and saving registers takes no time. Give the times at which the first and the second routine finish, in that order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Processes arrive together at time 0 and join the queue in this order, with the time each needs in brackets: A (4), B (2), C (6). They are scheduled by round robin with a time slice of 2. A process that finishes early gives up the rest of its slice, and switching takes no time. List the completion times of A, B, C, in that order, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Lexical analysis splits this line of Python into tokens. Each keyword, identifier, number, operator, bracket and colon is one token. How many tokens are passed on to syntax analysis?
```python
count = (tax + total) * 29   # step 3
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **tokens**.

<span class="xp">(a)</span> Lexical analysis splits this line of Python into tokens. Each keyword, identifier, number, operator, bracket and colon is one token. How many tokens are passed on to syntax analysis?
```python
if tax > 62:  # check this
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A program of 31 KB is loaded using 8 KB pages. How many KB are wasted in the last page? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Processes arrive together at time 0 and join the queue in this order, with the time each needs in brackets: A (1), B (2), C (4), D (9). They are scheduled by round robin with a time slice of 3. A process that finishes early gives up the rest of its slice, and switching takes no time. List the completion times of A, B, C, D, in that order, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A program of priority 1 is running. At time 5 an interrupt from a network card (priority 5) arrives, and its service routine needs 6 ms. At time 6 an interrupt from a keyboard (priority 6) arrives, and its routine needs 5 ms. A higher number is a higher priority, times are in ms, and saving registers takes no time. Give the times at which the first and the second routine finish, in that order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A team is writing a game that must run quickly on several kinds of computer. Discuss which translators they should use during development and for release. <span class="xm">[5]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
