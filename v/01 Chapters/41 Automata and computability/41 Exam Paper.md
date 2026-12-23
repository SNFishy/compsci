---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 41
page: "paper"
paper: "CH41"
marks: 62
type: "paper"
markscheme: "41 Mark Scheme"
chapters: [41]
tags: ["oc/paper", "oc/ch41"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 41"]]})
```

> [!tabs]
> [[41 Source Notes|Source]] [[41 Simple Notes|Simple]] [[41 Derivations|Proofs]] [[41 Flashcards|Flashcards]] [[41 Practice Questions|Questions]] **Paper** [[41 Mark Scheme|Mark scheme]] [[41 Definitions|Defs]] [[41 Equations|Eqns]] [[40 Exam Paper|◀ 40]] [[42 Exam Paper|42 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/41 Automata and computability/41 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH41 · Chapter paper
> **Chapter 41: Automata and computability**
> Time allowed: **1 hour** · Total: **62 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[41 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/41 Automata and computability/41 Exam Paper.md", "code": "CH41", "mins": 60, "qs": [[1, 11], [2, 11], [3, 11], [4, 11], [5, 12], [6, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH41", "paper": "01 Chapters/41 Automata and computability/41 Exam Paper.md", "marks": 62, "mins": 60, "chapter": 41})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH41", "where": "paper", "marks": 62, "ms": "01 Chapters/41 Automata and computability/41 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/41 Automata and computability/41 Exam Paper.md", "ms": "01 Chapters/41 Automata and computability/41 Mark Scheme.md", "code": "CH41", "marks": 62})
```

<span class="xq">1</span> This question is about **NFA state sets**.

<span class="xp">(a)</span> An NFA has start state A and these moves: A on 0 to B or C; A on 1 to B; B on 0 to C; B on 1 to B; C on 0 to A; C on 1 to B. List, in alphabetical order, all the states it could be in after reading 011. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A DFA reads a binary number, most significant bit first. Its state is the remainder modulo 11, starting at 0. List the states it visits on input 1010100, including the start state. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> How many binary strings of length 5 do not contain 11? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A DFA has start state 0 and these moves: from 0: on 0 to 1, on 1 to 1; from 1: on 0 to 2, on 1 to 1; from 2: on 0 to 1, on 1 to 2. List the states it visits on input 11101, including the start state. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **divisibility automaton**.

<span class="xp">(a)</span> A DFA reads a binary number, most significant bit first. Its state is the remainder modulo 6, starting at 0, and on bit $b$ it moves from $r$ to $(2r + b) \bmod 6$. In which state does it finish on input 10000110? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> An NFA has start state A and these moves: A on 0 to C; A on 1 to C; B on 0 to A or B; B on 1 to A or B; C on 0 to C; C on 1 to nowhere. The subset construction is applied, starting from {A}. How many states can be reached in the DFA? Count the empty set if it is reached. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> An NFA has start state A and these moves: A on 0 to C; A on 1 to A; B on 0 to B or C; B on 1 to nowhere; C on 0 to C; C on 1 to B or C. List, in alphabetical order, all the states it could be in after reading 01000. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> How many binary strings of length 4 start and end with the same symbol? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **divisibility automaton**.

<span class="xp">(a)</span> A DFA reads a binary number, most significant bit first. Its state is the remainder modulo 3, starting at 0, and on bit $b$ it moves from $r$ to $(2r + b) \bmod 3$. In which state does it finish on input 11010? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> An NFA has start state A and these moves: A on 0 to A or C; A on 1 to B; B on 0 to nowhere; B on 1 to A; C on 0 to B; C on 1 to B. The subset construction is applied, starting from {A}. How many states can be reached in the DFA? Count the empty set if it is reached. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> An NFA has start state A and these moves: A on 0 to A; A on 1 to C; B on 0 to A; B on 1 to A or C; C on 0 to A or C; C on 1 to A. List, in alphabetical order, all the states it could be in after reading 1001. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> How many binary strings of length 5 start and end with the same symbol? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **counting strings**.

<span class="xp">(a)</span> How many binary strings of length 4 have exactly two 1s? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A DFA reads a binary number, most significant bit first. Its state is the remainder modulo 7, starting at 0, and on bit $b$ it moves from $r$ to $(2r + b) \bmod 7$. In which state does it finish on input 1011000? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> An NFA has start state A and these moves: A on 0 to nowhere; A on 1 to A or B; B on 0 to B; B on 1 to B; C on 0 to A; C on 1 to B. List, in alphabetical order, all the states it could be in after reading 10111. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> An NFA has start state A and these moves: A on 0 to nowhere; A on 1 to A or C; B on 0 to A; B on 1 to C; C on 0 to nowhere; C on 1 to B. The subset construction is applied, starting from {A}. How many states can be reached in the DFA? Count the empty set if it is reached. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **NFA state sets**.

<span class="xp">(a)</span> An NFA has start state A and these moves: A on 0 to B; A on 1 to C; B on 0 to C; B on 1 to nowhere; C on 0 to C; C on 1 to A or C. List, in alphabetical order, all the states it could be in after reading 111. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> How many binary strings of length 3 do not contain 11? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> An NFA has start state A and these moves: A on 0 to C; A on 1 to nowhere; B on 0 to A or C; B on 1 to B; C on 0 to B or C; C on 1 to A. The subset construction is applied, starting from {A}. How many states can be reached in the DFA? Count the empty set if it is reached. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> An NFA has start state A and these moves: A on 0 to B or C; A on 1 to B or C; B on 0 to C; B on 1 to B; C on 0 to A; C on 1 to A or C. List, in alphabetical order, all the states it could be in after reading 11010. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A company advertises a tool that reads any program and always reports correctly whether it contains an infinite loop. Explain why the claim cannot be true, and what a useful tool can do. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
