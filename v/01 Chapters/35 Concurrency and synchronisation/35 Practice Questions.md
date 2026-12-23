---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 35
page: "questions"
tags: ["oc/ch35", "oc/questions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 35"]]})
```

> [!tabs]
> [[35 Source Notes|Source]] [[35 Simple Notes|Simple]] [[35 Derivations|Proofs]] [[35 Flashcards|Flashcards]] **Questions** [[35 Exam Paper|Paper]] [[35 Definitions|Defs]] [[35 Equations|Eqns]] [[34 Practice Questions|◀ 34]] [[36 Practice Questions|36 ▶]]

# 35 · Practice Questions

> [!lede]
> 30 questions for chapter 35

> [!about]- How this page works
> 16 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 35})
```

> [!list]- Show all 30 questions as one long list (for searching or printing)
> ### Question 35-1
> Explain, with an example, what a race condition is. [3]
>
> > [!mine]- Mark scheme
> > - The result of the program depends on the order in which threads are run ✓
> > - For example, two threads both read the same value of a counter ✓
> > - Both write back the value plus one, so one of the updates is lost ✓
>
>
> ### Question 35-2
> State the four conditions needed for deadlock. [4]
>
> > [!mine]- Mark scheme
> > - Mutual exclusion ✓
> > - Hold and wait ✓
> > - No pre-emption ✓
> > - Circular wait ✓
>
>
> ### Question 35-3
> Compare a lock and a semaphore. [3]
>
> > [!mine]- Mark scheme
> > - A lock allows only one holder, but a semaphore allows up to its initial number of threads ✓
> > - A lock should be released by the thread that acquired it, but any thread may release a semaphore ✓
> > - A semaphore can be used for signalling events as well as for mutual exclusion ✓
>
>
> ### Question 35-4
> Describe how a consumer takes an item from a bounded buffer protected by a lock and condition variables. [4]
>
> > [!mine]- Mark scheme
> > - It acquires the lock ✓
> > - While the buffer is empty it waits on the not-empty condition, which releases the lock ✓
> > - It removes an item ✓
> > - It notifies the not-full condition and releases the lock ✓
>
>
> ### Question 35-5
> Why is a condition tested in a while loop around wait? [2]
>
> > [!mine]- Model answer
> > Another thread may change the data between the notification and the moment the woken thread gets the lock. The loop checks again before going on.
>
>
> ### Question 35-6
> Why must wait release the lock and sleep in one atomic step? [2]
>
> > [!mine]- Model answer
> > If there were a gap between the two, a notification could arrive in it and be lost, and the thread would sleep for ever.
>
>
> ### Question 35-7
> Why can a lock not be built from an ordinary read and an ordinary write by checking a flag? [2]
>
> > [!mine]- Model answer
> > Two threads could both read "free" before either writes "taken", so both would enter.
>
>
> ### Question 35-8
> Why are race conditions hard to find by testing? [2]
>
> > [!mine]- Model answer
> > They need a particular timing that may occur very rarely, so a program can pass many tests and still be wrong.
>
>
> ### Question 35-9
> Why does the GIL not remove the need for locks? [2]
>
> > [!mine]- Model answer
> > A thread switch can happen between the read and the write of a compound operation on your own data. The GIL only keeps the interpreter itself consistent.
>
>
> ### Question 35-10
> True or false? Threads of one process each have their own stack. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Each thread needs its own local variables and return addresses.
>
>
> ### Question 35-11
> True or false? If a program passes 1000 tests, it has no race conditions. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** The bad timing may simply not have happened during the tests.
>
>
> ### Question 35-12
> True or false? A semaphore can be released by a thread that did not acquire it. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** This is what makes it useful for signalling between threads.
>
>
> ### Question 35-13
> True or false? A notification on a condition variable is remembered until some thread waits. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It is lost if nobody is waiting. The state must be stored in shared data.
>
>
> ### Question 35-14
> True or false? Deadlock needs all four Coffman conditions at the same time. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** So preventing any one of them prevents deadlock.
>
>
> ### Question 35-15
> True or false? A spinlock is a good choice when the wait may last for seconds. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** The waiting thread would waste CPU time. It should sleep.
>
>
> ### Question 35-16
> True or false? In standard CPython, threads make pure Python calculations run in parallel on several cores. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** The global interpreter lock lets only one thread run Python code at a time.
>
>
> ### Question 35-17
> A semaphore starts at 3. These calls happen in order: T1 acquire, T2 acquire, T3 acquire, T1 release, T3 release, T2 release, T4 acquire, T5 acquire, T6 acquire. A release wakes the thread that has waited longest, if there is one, and otherwise adds 1 to the counter. What is the value of the counter at the end? [3]
>
> > [!mine]- Worked answer
> > T1 passes. The counter is 2.
> > T2 passes. The counter is 1.
> > T3 passes. The counter is 0.
> > T1 releases. The counter is 1.
> > T3 releases. The counter is 2.
> > T2 releases. The counter is 3.
> > T4 passes. The counter is 2.
> > T5 passes. The counter is 1.
> > T6 passes. The counter is 0.
> > The counter is 0.
> > **Answer: $0$**
>
>
> ### Question 35-18
> The shared variable x is 26. Thread A runs `x -= 11` and thread B runs `x += 17` without a lock. Each statement is a read of x followed by a write of the new value. The steps happen in this order: A reads, B reads, B writes, A writes. What is the final value of x? [3]
>
> > [!mine]- Worked answer
> > A reads 26.
> > B reads 26.
> > B writes 26 + 17 = 43.
> > A writes 26 - 11 = 15.
> > The final value is 15.
> > **Answer: $15$**
>
>
> ### Question 35-19
> The shared variable x is 48. Thread A runs `x += 4` once and thread B runs `x += 18` once, without a lock. Each statement is a read of x followed by a write. What is the smallest possible final value of x? [3]
>
> > [!mine]- Worked answer
> > If the statements do not overlap, x is 48 + 4 + 18 = 70.
> > If both read 48 and A writes last, x is 48 + 4 = 52.
> > If both read 48 and B writes last, x is 48 + 18 = 66.
> > The smallest is 52.
> > **Answer: $52$**
>
>
> ### Question 35-20
> Thread 1 runs 3 atomic steps and thread 2 runs 4 atomic steps. The steps of each thread stay in their own order. In how many different orders can all the steps be interleaved? [2]
>
> > [!mine]- Worked answer
> > There are 7 positions, and we choose 3 of them for thread 1.
> > 7! / (3! x 4!) = 35.
> > **Answer: $35$**
>
>
> ### Question 35-21
> 9 threads share a pool of identical resources. Each thread needs 6 of them to finish and takes them one at a time, keeping the ones it has while it waits. Finished threads return everything. What is the smallest number of resources that makes deadlock impossible? [3]
>
> > [!mine]- Worked answer
> > The worst case is that every thread holds 5 and waits for one more.
> > That uses 9 x 5 = 45 resources.
> > One extra resource lets some thread finish, so 45 + 1 = 46.
> > **Answer: $46$**
>
>
> ### Question 35-22
> In a program with the threads T1, T2, T3, T4, T5, T6, T1 waits for T2, T2 waits for T5, T3 waits for T5, T4 waits for T1, T6 waits for T4. T5 is not waiting. How many threads are in a cycle of waiting? (Answer 0 if there is no deadlock.) [3]
>
> > [!mine]- Worked answer
> > Follow the waits from each thread and look for a cycle.
> > Every chain ends at T5, which can still run, so there is no cycle.
> > The answer is 0.
> > **Answer: $0$**
>
>
> ### Question 35-23
> A bounded buffer has room for 5 items and is empty at the start. These calls are made in order, each by a different thread: put, put, put, put, put, put, put, get. A put waits while the buffer is full and a get waits while it is empty. Waiting threads finish as soon as they can. How many items are in the buffer at the end? [3]
>
> > [!mine]- Worked answer
> > put: the buffer holds 1.
> > put: the buffer holds 2.
> > put: the buffer holds 3.
> > put: the buffer holds 4.
> > put: the buffer holds 5.
> > put: the buffer is full, so this producer waits.
> > put: the buffer is full, so this producer waits.
> > get: an item is taken and a waiting producer adds one, so the buffer holds 5.
> > The buffer holds 5.
> > **Answer: $5$**
>
>
> ### Question 35-24
> A semaphore starts at 2. These calls happen in order: T1 acquire, T1 release, T2 acquire, T3 acquire, T4 acquire, T3 release, T5 acquire, T6 acquire. A release wakes the thread that has waited longest, if there is one, and otherwise adds 1 to the counter. What is the value of the counter at the end? [3]
>
> > [!mine]- Worked answer
> > T1 passes. The counter is 1.
> > T1 releases. The counter is 2.
> > T2 passes. The counter is 1.
> > T3 passes. The counter is 0.
> > The counter is 0, so T4 waits.
> > T3 releases and wakes T4. The counter stays at 0.
> > The counter is 0, so T5 waits.
> > The counter is 0, so T6 waits.
> > The counter is 0.
> > **Answer: $0$**
>
>
> ### Question 35-25
> The shared variable x is 12. Thread A runs `x -= 13` and thread B runs `x += 8` without a lock. Each statement is a read of x followed by a write of the new value. The steps happen in this order: A reads, B reads, A writes, B writes. What is the final value of x? [3]
>
> > [!mine]- Worked answer
> > A reads 12.
> > B reads 12.
> > A writes 12 - 13 = -1.
> > B writes 12 + 8 = 20.
> > The final value is 20.
> > **Answer: $20$**
>
>
> ### Question 35-26
> The shared variable x is 21. Thread A runs `x += 16` once and thread B runs `x += 14` once, without a lock. Each statement is a read of x followed by a write. What is the smallest possible final value of x? [3]
>
> > [!mine]- Worked answer
> > If the statements do not overlap, x is 21 + 16 + 14 = 51.
> > If both read 21 and A writes last, x is 21 + 16 = 37.
> > If both read 21 and B writes last, x is 21 + 14 = 35.
> > The smallest is 35.
> > **Answer: $35$**
>
>
> ### Question 35-27
> Thread 1 runs 3 atomic steps and thread 2 runs 5 atomic steps. The steps of each thread stay in their own order. In how many different orders can all the steps be interleaved? [2]
>
> > [!mine]- Worked answer
> > There are 8 positions, and we choose 3 of them for thread 1.
> > 8! / (3! x 5!) = 56.
> > **Answer: $56$**
>
>
> ### Question 35-28
> 3 threads share a pool of identical resources. Each thread needs 4 of them to finish and takes them one at a time, keeping the ones it has while it waits. Finished threads return everything. What is the smallest number of resources that makes deadlock impossible? [3]
>
> > [!mine]- Worked answer
> > The worst case is that every thread holds 3 and waits for one more.
> > That uses 3 x 3 = 9 resources.
> > One extra resource lets some thread finish, so 9 + 1 = 10.
> > **Answer: $10$**
>
>
> ### Question 35-29
> In a program with the threads T1, T2, T3, T4, T5, T6, T1 waits for T5, T2 waits for T6, T3 waits for T6, T4 waits for T1, T5 waits for T3, T6 waits for T4. How many threads are in a cycle of waiting? (Answer 0 if there is no deadlock.) [3]
>
> > [!mine]- Worked answer
> > Follow the waits from each thread and look for a cycle.
> > The cycle contains T1, T3, T4, T5, T6.
> > 5 threads are in it.
> > **Answer: $5$**
>
>
> ### Question 35-30
> A bounded buffer has room for 4 items and is empty at the start. These calls are made in order, each by a different thread: get, get, get, put, get, put, put. A put waits while the buffer is full and a get waits while it is empty. Waiting threads finish as soon as they can. How many items are in the buffer at the end? [3]
>
> > [!mine]- Worked answer
> > get: the buffer is empty, so this consumer waits.
> > get: the buffer is empty, so this consumer waits.
> > get: the buffer is empty, so this consumer waits.
> > put: a waiting consumer takes the item, so the buffer holds 0.
> > get: the buffer is empty, so this consumer waits.
> > put: a waiting consumer takes the item, so the buffer holds 0.
> > put: a waiting consumer takes the item, so the buffer holds 0.
> > The buffer holds 0.
> > **Answer: $0$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
