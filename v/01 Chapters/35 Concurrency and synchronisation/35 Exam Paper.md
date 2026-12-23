---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 35
page: "paper"
paper: "CH35"
marks: 61
type: "paper"
markscheme: "35 Mark Scheme"
chapters: [35]
tags: ["oc/paper", "oc/ch35"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 35"]]})
```

> [!tabs]
> [[35 Source Notes|Source]] [[35 Simple Notes|Simple]] [[35 Derivations|Proofs]] [[35 Flashcards|Flashcards]] [[35 Practice Questions|Questions]] **Paper** [[35 Mark Scheme|Mark scheme]] [[35 Definitions|Defs]] [[35 Equations|Eqns]] [[34 Exam Paper|◀ 34]] [[36 Exam Paper|36 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/35 Concurrency and synchronisation/35 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH35 · Chapter paper
> **Chapter 35: Concurrency and synchronisation**
> Time allowed: **1 hour** · Total: **61 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[35 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/35 Concurrency and synchronisation/35 Exam Paper.md", "code": "CH35", "mins": 60, "qs": [[1, 11], [2, 11], [3, 11], [4, 11], [5, 11], [6, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH35", "paper": "01 Chapters/35 Concurrency and synchronisation/35 Exam Paper.md", "marks": 61, "mins": 60, "chapter": 35})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH35", "where": "paper", "marks": 61, "ms": "01 Chapters/35 Concurrency and synchronisation/35 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/35 Concurrency and synchronisation/35 Exam Paper.md", "ms": "01 Chapters/35 Concurrency and synchronisation/35 Mark Scheme.md", "code": "CH35", "marks": 61})
```

<span class="xq">1</span> This question is about **race conditions**.

<span class="xp">(a)</span> The shared variable x is 8. Thread A runs `x += 17` once and thread B runs `x += 4` once, without a lock. Each statement is a read of x followed by a write. What is the largest possible final value of x? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A semaphore starts at 1. These calls happen in order: T1 acquire, T1 release, T2 acquire, T2 release, T3 acquire, T3 release, T4 acquire, T5 acquire. A release wakes the thread that has waited longest, if there is one, and otherwise adds 1 to the counter. What is the value of the counter at the end? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> In a program with the threads T1, T2, T3, T4, T5, T1 waits for T2, T2 waits for T3, T3 waits for T2, T4 waits for T2, T5 waits for T2. How many threads are in a cycle of waiting? (Answer 0 if there is no deadlock.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Thread 1 runs 6 atomic steps and thread 2 runs 2 atomic steps. The steps of each thread stay in their own order. In how many different orders can all the steps be interleaved? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **deadlock**.

<span class="xp">(a)</span> 9 threads share a pool of identical resources. Each thread needs 5 of them to finish and takes them one at a time, keeping the ones it has while it waits. Finished threads return everything. What is the smallest number of resources that makes deadlock impossible? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> The shared variable x is 20. Thread A runs `x += 17` once and thread B runs `x += 24` once, without a lock. Each statement is a read of x followed by a write. What is the largest possible final value of x? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Thread 1 runs 5 atomic steps and thread 2 runs 2 atomic steps. The steps of each thread stay in their own order. In how many different orders can all the steps be interleaved? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> The shared variable x is 22. Thread A runs `x -= 4` and thread B runs `x += 2` without a lock. Each statement is a read of x followed by a write of the new value. The steps happen in this order: B reads, A reads, B writes, A writes. What is the final value of x? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **producer and consumer**.

<span class="xp">(a)</span> A bounded buffer has room for 2 items and is empty at the start. These calls are made in order, each by a different thread: get, put, put, get, put, get, get, put, put, put. A put waits while the buffer is full and a get waits while it is empty. Waiting threads finish as soon as they can. How many items are in the buffer at the end? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A semaphore starts at 1. These calls happen in order: T1 acquire, T2 acquire, T3 acquire, T4 acquire, T5 acquire, T1 release, T2 release, T3 release, T6 acquire. A release wakes the thread that has waited longest, if there is one, and otherwise adds 1 to the counter. How many threads are waiting at the end? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> The shared variable x is 7. Thread A runs `x += 13` and thread B runs `x += 16` without a lock. Each statement is a read of x followed by a write of the new value. The steps happen in this order: A reads, A writes, B reads, B writes. What is the final value of x? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Thread 1 runs 3 atomic steps and thread 2 runs 6 atomic steps. The steps of each thread stay in their own order. In how many different orders can all the steps be interleaved? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **interleavings**.

<span class="xp">(a)</span> Thread 1 runs 2 atomic steps and thread 2 runs 3 atomic steps. The steps of each thread stay in their own order. In how many different orders can all the steps be interleaved? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> The shared variable x is 20. Thread A runs `x += 15` once and thread B runs `x += 22` once, without a lock. Each statement is a read of x followed by a write. What is the largest possible final value of x? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> In a program with the threads T1, T2, T3, T4, T5, T1 waits for T3, T2 waits for T3, T3 waits for T1, T4 waits for T1, T5 waits for T1. How many threads are in a cycle of waiting? (Answer 0 if there is no deadlock.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> The shared variable x is 7. Thread A runs `x += 2` and thread B runs `x += 1` without a lock. Each statement is a read of x followed by a write of the new value. The steps happen in this order: B reads, B writes, A reads, A writes. What is the final value of x? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **semaphores**.

<span class="xp">(a)</span> A semaphore starts at 1. These calls happen in order: T1 acquire, T2 acquire, T3 acquire, T1 release, T4 acquire, T5 acquire. A release wakes the thread that has waited longest, if there is one, and otherwise adds 1 to the counter. How many threads are waiting at the end? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> 5 threads share a pool of identical resources. Each thread needs 2 of them to finish and takes them one at a time, keeping the ones it has while it waits. Finished threads return everything. What is the smallest number of resources that makes deadlock impossible? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Thread 1 runs 6 atomic steps and thread 2 runs 6 atomic steps. The steps of each thread stay in their own order. In how many different orders can all the steps be interleaved? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> The shared variable x is 29. Thread A runs `x -= 18` and thread B runs `x -= 5` without a lock. Each statement is a read of x followed by a write of the new value. The steps happen in this order: A reads, A writes, B reads, B writes. What is the final value of x? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> Discuss how a programmer can avoid both race conditions and deadlock in a program with many threads. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
