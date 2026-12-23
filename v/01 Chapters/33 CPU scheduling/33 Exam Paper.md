---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 33
page: "paper"
paper: "CH33"
marks: 60
type: "paper"
markscheme: "33 Mark Scheme"
chapters: [33]
tags: ["oc/paper", "oc/ch33"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 33"]]})
```

> [!tabs]
> [[33 Source Notes|Source]] [[33 Simple Notes|Simple]] [[33 Derivations|Proofs]] [[33 Flashcards|Flashcards]] [[33 Practice Questions|Questions]] **Paper** [[33 Mark Scheme|Mark scheme]] [[33 Definitions|Defs]] [[33 Equations|Eqns]] [[32 Exam Paper|◀ 32]] [[34 Exam Paper|34 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/33 CPU scheduling/33 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH33 · Chapter paper
> **Chapter 33: CPU scheduling**
> Time allowed: **1 hour** · Total: **60 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[33 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/33 CPU scheduling/33 Exam Paper.md", "code": "CH33", "mins": 60, "qs": [[1, 11], [2, 11], [3, 10], [4, 11], [5, 11], [6, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH33", "paper": "01 Chapters/33 CPU scheduling/33 Exam Paper.md", "marks": 60, "mins": 60, "chapter": 33})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH33", "where": "paper", "marks": 60, "ms": "01 Chapters/33 CPU scheduling/33 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/33 CPU scheduling/33 Exam Paper.md", "ms": "01 Chapters/33 CPU scheduling/33 Mark Scheme.md", "code": "CH33", "marks": 60})
```

<span class="xq">1</span> This question is about **quantum and overhead**.

<span class="xp">(a)</span> A round robin scheduler has a quantum of 4 ms and a context switch time of 0.5 ms. 7 CPU-bound processes always use their full quantum. What percentage of the time does the CPU do useful work? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> These jobs arrive at the times shown: A (arrival 0, burst 6), B (arrival 3, burst 7), C (arrival 7, burst 8), D (arrival 8, burst 8). Round robin is used with a quantum of 3, and context switches take no time. A job that arrives exactly when a quantum ends joins the queue before the job that was stopped. In what order do the jobs finish? Separate the names with commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A scheduler predicts CPU bursts with an exponential average and alpha = 0.75. The first estimate is 6 ms, and the measured bursts are then 12, 12 ms. What is the estimate for the next burst, in ms? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A job arrives at time 11 ms, first runs at 17 ms and finishes at 29 ms. It needs 6 ms of CPU time and does no input or output. What is its response time in ms? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **predicting bursts**.

<span class="xp">(a)</span> A scheduler predicts CPU bursts with an exponential average and alpha = 0.2. The first estimate is 10 ms, and the measured bursts are then 2, 21, 10 ms. What is the estimate for the next burst, in ms? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> These jobs all arrive at time 0, in the order shown: A (burst 2), B (burst 6), C (burst 3), D (burst 5), E (burst 7). First come, first served is used, and context switches take no time. Ties go to the job that arrived first, then to alphabetical order. What is the average waiting time? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A job arrives at time 18 ms, first runs at 23 ms and finishes at 26 ms. It needs 3 ms of CPU time and does no input or output. What is its waiting time in ms? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A round robin scheduler has a quantum of 20 ms and a context switch time of 1 ms. 9 CPU-bound processes always use their full quantum. What percentage of the time does the CPU do useful work? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **shortest remaining time first**.

<span class="xp">(a)</span> These jobs arrive at the times shown: A (arrival 0, burst 9), B (arrival 1, burst 3), C (arrival 6, burst 4), D (arrival 8, burst 3). Shortest remaining time first (pre-emptive) is used, and context switches take no time. Ties go to the job that arrived first. What is the average waiting time? <span class="xm">[5]</span>

> [!answerlines|6]
>

<span class="xp">(b)</span> 10 processes share one CPU by round robin with a quantum of 50 ms. Each switch from one process to the next takes 0.5 ms, and every process always uses its full quantum. How many milliseconds pass between the end of one turn of a process and the start of its next turn? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A job arrives at time 1 ms, first runs at 1 ms and finishes at 14 ms. It needs 10 ms of CPU time and does no input or output. What is its response time in ms? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **predicting bursts**.

<span class="xp">(a)</span> A scheduler predicts CPU bursts with an exponential average and alpha = 0.2. The first estimate is 9 ms, and the measured bursts are then 7, 2, 22 ms. What is the estimate for the next burst, in ms? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> These jobs all arrive at time 0, in the order shown: A (burst 3), B (burst 9), C (burst 4). First come, first served is used, and context switches take no time. Ties go to the job that arrived first, then to alphabetical order. What is the average waiting time? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A round robin scheduler has a quantum of 10 ms and a context switch time of 0.2 ms. 10 CPU-bound processes always use their full quantum. What percentage of the time does the CPU do useful work? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A job arrives at time 11 ms, first runs at 16 ms and finishes at 19 ms. It needs 3 ms of CPU time and does no input or output. What is its waiting time in ms? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **FCFS and SJF**.

<span class="xp">(a)</span> These jobs all arrive at time 0, in the order shown: A (burst 3), B (burst 4), C (burst 3), D (burst 9), E (burst 1). Non-pre-emptive shortest job first is used, and context switches take no time. Ties go to the job that arrived first, then to alphabetical order. What is the average turnaround time? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A scheduler predicts CPU bursts with an exponential average and alpha = 0.2. The first estimate is 9 ms, and the measured bursts are then 24, 11, 23 ms. What is the estimate for the next burst, in ms? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A round robin scheduler has a quantum of 2 ms and a context switch time of 0.1 ms. 7 CPU-bound processes always use their full quantum. What percentage of the time does the CPU do useful work? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A job arrives at time 0 ms, first runs at 9 ms and finishes at 20 ms. It needs 8 ms of CPU time and does no input or output. What is its waiting time in ms? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A company runs a server that handles both interactive requests and long overnight reports. Evaluate FCFS, round robin and a multi-level feedback queue for it. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
