---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 17
page: "paper"
paper: "CH17"
marks: 59
type: "paper"
markscheme: "17 Mark Scheme"
chapters: [17]
tags: ["oc/paper", "oc/ch17"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 17"]]})
```

> [!tabs]
> [[17 Source Notes|Source]] [[17 Simple Notes|Simple]] [[17 Derivations|Proofs]] [[17 Flashcards|Flashcards]] [[17 Practice Questions|Questions]] **Paper** [[17 Mark Scheme|Mark scheme]] [[17 Definitions|Defs]] [[17 Equations|Eqns]] [[16 Exam Paper|◀ 16]] [[18 Exam Paper|18 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/17 Models of computation/17 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH17 · Chapter paper
> **Chapter 17: Models of computation**
> Time allowed: **1 hour** · Total: **59 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[17 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/17 Models of computation/17 Exam Paper.md", "code": "CH17", "mins": 60, "qs": [[1, 10], [2, 10], [3, 11], [4, 11], [5, 11], [6, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH17", "paper": "01 Chapters/17 Models of computation/17 Exam Paper.md", "marks": 59, "mins": 60, "chapter": 17})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH17", "where": "paper", "marks": 59, "ms": "01 Chapters/17 Models of computation/17 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/17 Models of computation/17 Exam Paper.md", "ms": "01 Chapters/17 Models of computation/17 Mark Scheme.md", "code": "CH17", "marks": 59})
```

<span class="xq">1</span> This question is about **regular expressions**.

<span class="xp">(a)</span> How many of these strings are matched in full by the regular expression `x+y?`? xyyx, xxyy, yyyx, xxyx, xy, xxxx, yy, yyyy <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A Mealy machine starts in S0.
```text
State transitions
State  Input  Next  Output
S0     0      S0    0
S0     1      S2    0
S1     0      S1    1
S1     1      S0    1
S2     0      S2    0
S2     1      S0    1
```
What output does it give for the input 0111110? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A Turing machine starts in state S0 with its head on the leftmost symbol. B means a blank cell, and it stops in state Halt.
```text
Rules
State  Read  New   Write  Move
S0     0     S0    1      R
S0     1     S0    0      R
S0     B     Halt  0      R
```
The tape holds 1100 with blanks on both sides. What is on the tape when the machine stops? Leave out the blanks. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A finite state machine has 7 states and an alphabet of 5 symbols. How many rows does its complete state transition table need, with one row for each pair of state and input symbol? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **mealy machines**.

<span class="xp">(a)</span> A Mealy machine starts in S0.
```text
State transitions
State  Input  Next  Output
S0     0      S0    0
S0     1      S1    0
S1     0      S1    1
S1     1      S0    0
```
What output does it give for the input 0110101? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> How many of these strings are matched in full by the regular expression `y?x+y`? xyyy, xyxx, xxxy, yyyx, xxyy, yxyx, xxx, yyxx <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A finite state machine starts in S0.
```text
State transitions
State  Input  Next
S0     0      S2
S0     1      S0
S1     0      S1
S1     1      S0
S2     0      S0
S2     1      S0
```
In which state is it after it has read the input 11001 from left to right? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> An alphabet has 2 symbols. How many different strings of length exactly 5 can be given to a machine with this alphabet? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **regular expressions**.

<span class="xp">(a)</span> How many of these strings are matched in full by the regular expression `1?0+1`? 0001, 000, 0110, 01, 10, 010, 0111, 11 <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A Turing machine starts in state S0 with its head on the leftmost symbol. B means a blank cell, and it stops in state Halt.
```text
Rules
State  Read  New   Write  Move
S0     0     S1    1      R
S0     1     S1    0      R
S1     0     S0    0      R
S1     1     S0    1      R
S0     B     Halt  0      R
S1     B     Halt  1      R
```
The tape holds 011111 with blanks on both sides. What is on the tape when the machine stops? Leave out the blanks. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> An alphabet has 3 symbols. How many different strings of length exactly 4 can be given to a machine with this alphabet? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A finite state machine starts in S0.
```text
State transitions
State  Input  Next
S0     0      S0
S0     1      S1
S1     0      S1
S1     1      S0
S2     0      S2
S2     1      S2
```
In which state is it after it has read the input 0000100 from left to right? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **finite state machines**.

<span class="xp">(a)</span> An alphabet has 4 symbols. How many different strings of length exactly 3 can be given to a machine with this alphabet? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A Mealy machine starts in S0.
```text
State transitions
State  Input  Next  Output
S0     0      S0    1
S0     1      S1    0
S1     0      S1    0
S1     1      S0    0
S2     0      S1    1
S2     1      S2    0
```
What output does it give for the input 0000001? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A Turing machine starts in state S0 with its head on the leftmost symbol. B means a blank cell, and it stops in state Halt.
```text
Rules
State  Read  New   Write  Move
S0     0     S1    1      R
S0     1     S1    0      R
S1     0     S0    0      R
S1     1     S0    1      R
S0     B     Halt  0      R
S1     B     Halt  1      R
```
The tape holds 010 with blanks on both sides. What is on the tape when the machine stops? Leave out the blanks. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> How many of these strings are matched in full by the regular expression `(x|y)x?`? yxxy, yyyx, xx, yyxy, xyy, yy, yxyy, yyxx <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **regular expressions**.

<span class="xp">(a)</span> How many of these strings are matched in full by the regular expression `ab?a*`? aab, aaab, ab, aabb, abab, bb, bbb, baaa <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A Mealy machine starts in S0.
```text
State transitions
State  Input  Next  Output
S0     0      S1    0
S0     1      S0    1
S1     0      S1    0
S1     1      S1    1
```
What output does it give for the input 11010? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A finite state machine starts in S0.
```text
State transitions
State  Input  Next
S0     0      S1
S0     1      S2
S1     0      S3
S1     1      S0
S2     0      S0
S2     1      S0
S3     0      S0
S3     1      S3
```
In which state is it after it has read the input 10101011 from left to right? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A finite state machine has 5 states and an alphabet of 6 symbols. How many rows does its complete state transition table need, with one row for each pair of state and input symbol? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> How many of these strings are matched in full by the regular expression `xy*x`? xyx, xxyy, yxxy, xyxx, xyxy, yxyx, xyyx, yyyy <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> Explain how finite state machines, BNF and Turing machines differ in power, and what limits apply even to the most powerful of them. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
