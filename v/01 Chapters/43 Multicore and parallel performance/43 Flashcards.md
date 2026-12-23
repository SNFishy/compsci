---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 43
page: "flashcards"
tags: ["oc/ch43", "oc/flashcards"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 43"]]})
```

> [!tabs]
> [[43 Source Notes|Source]] [[43 Simple Notes|Simple]] [[43 Derivations|Proofs]] **Flashcards** [[43 Practice Questions|Questions]] [[43 Exam Paper|Paper]] [[43 Definitions|Defs]] [[43 Equations|Eqns]] [[42 Flashcards|◀ 42]] [[44 Flashcards|44 ▶]]

# 43 · Flashcards

> [!lede]
> 81 flashcards for chapter 43. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch43/definitions
Define: Speedup::The running time on one core divided by the running time on p cores.
Define: Efficiency::The speedup divided by the number of cores.
Define: Amdahl's law::The limit on speedup, for a fixed problem size, set by the fraction of work that is serial.
Define: Gustafson's law::The speedup when the problem size grows with the number of cores.
Define: Span::The length of the longest chain of dependent tasks in a computation.
Define: Cache coherence::The guarantee that all cores agree on the order of writes to each single location.
Define: MESI::A coherence protocol in which each cache line is Modified, Exclusive, Shared or Invalid.
Define: False sharing::Slowdown caused by threads updating different variables that lie in the same cache block.
Define: Sequential consistency::The model in which all operations appear in one order that respects each thread's program order.
Define: Store buffer::A small queue in a core that holds writes before they reach the cache.
Define: Memory fence::An instruction that stops memory operations from being reordered across it.
Define: Data race::Two threads accessing the same location at the same time, at least one writing, without synchronisation.
Define: Global interpreter lock::The lock in standard CPython that lets only one thread run Python bytecode at a time.

## Name the term
#flashcards/oc/ch43/terms
Which term means: The running time on one core divided by the running time on p cores.::Speedup
Which term means: The speedup divided by the number of cores.::Efficiency
Which term means: The limit on speedup, for a fixed problem size, set by the fraction of work that is serial.::Amdahl's law
Which term means: The speedup when the problem size grows with the number of cores.::Gustafson's law
Which term means: The length of the longest chain of dependent tasks in a computation.::Span
Which term means: The guarantee that all cores agree on the order of writes to each single location.::Cache coherence
Which term means: A coherence protocol in which each cache line is Modified, Exclusive, Shared or Invalid.::MESI
Which term means: Slowdown caused by threads updating different variables that lie in the same cache block.::False sharing
Which term means: The model in which all operations appear in one order that respects each thread's program order.::Sequential consistency
Which term means: A small queue in a core that holds writes before they reach the cache.::Store buffer
Which term means: An instruction that stops memory operations from being reordered across it.::Memory fence
Which term means: Two threads accessing the same location at the same time, at least one writing, without synchronisation.::Data race
Which term means: The lock in standard CPython that lets only one thread run Python bytecode at a time.::Global interpreter lock

## Equations
#flashcards/oc/ch43/equations
State the formula for: Amdahl's law::$S_p = \frac{1}{s + \frac{1-s}{p}}$
In $S_p = \frac{1}{s + \frac{1-s}{p}}$, what does each symbol mean?::$S_p$ = speedup on $p$ cores, $s$ = fraction of the serial running time that cannot be parallelised
When do you use: Amdahl's law?::Use when the problem size is fixed. The limit for many cores is $1/s$.
State the formula for: Gustafson's law::$S_p = p - s'(p - 1)$
In $S_p = p - s'(p - 1)$, what does each symbol mean?::$s'$ = serial fraction of the time measured on the parallel machine, $p$ = number of cores
When do you use: Gustafson's law?::Use when the problem grows with the machine.
State the formula for: Greedy scheduling bound::$\max\left(\frac{T_1}{p}, T_\infty\right) \le T_p \le \frac{T_1}{p} + T_\infty$
In $\max\left(\frac{T_1}{p}, T_\infty\right) \le T_p \le \frac{T_1}{p} + T_\infty$, what does each symbol mean?::$T_1$ = work, $T_\infty$ = span, $T_p$ = time on $p$ cores with a greedy scheduler
When do you use: Greedy scheduling bound?::Use for estimating the running time of a task graph.
State the formula for: Dynamic power::$P = C V^2 f$
In $P = C V^2 f$, what does each symbol mean?::$C$ = switched capacitance, $V$ = supply voltage, $f$ = clock frequency
When do you use: Dynamic power?::Use for explaining why several slower cores can use less power than one fast core.

## Key facts
#flashcards/oc/ch43/facts
What is the largest possible speedup if 5% of a program is serial?::20 (approached but never reached), from 1 / 0.05.
What is efficiency?::Speedup divided by the number of cores.
What does Gustafson's law assume that Amdahl's does not?::That the problem size grows with the number of cores.
What do the letters MESI stand for?::Modified, Exclusive, Shared, Invalid.
Which MESI states allow a write with no message to other caches?::Modified and Exclusive.
What happens to other copies when a core writes to a Shared line?::They are invalidated.
How can false sharing be fixed?::Pad or align data so that each thread's variables have their own block, or use local variables.
Which reordering does x86 allow?::A later load may complete before an earlier store to a different address.
Which Python tool suits CPU-heavy pure Python code?::Several processes, for example a process pool.
When does CPython release the GIL?::While waiting for input or output, in some extension code, and regularly so that threads can take turns.

## Explain why
#flashcards/oc/ch43/why
Why does adding cores give less and less benefit under Amdahl's law?::The parallel part shrinks but the serial part stays the same, so it takes up more and more of the remaining time.
Why did processor designers turn from higher clock rates to more cores?::Power rises with frequency and with the square of the voltage, and the voltage could not be cut much further, so faster clocks produced too much heat.
Why can two threads that share no variables still slow each other down?::Their variables may lie in the same cache block, so each write invalidates the other core's copy.
Why does the MESI protocol have an Exclusive state?::A core that reads and then writes private data can go to Modified with no message, because it knows that nobody else has a copy.
Why does the GIL not remove the need for locks?::An operation such as adding to a shared counter is several bytecode steps, and a thread switch can happen between them.

## True or false
#flashcards/oc/ch43/truefalse
True or false: With 10% serial work, 1000 cores can give a speedup of 50.::False. The limit is 1/0.1 = 10.
True or false: Two caches can hold the same line in the Modified state at once.::False. Modified means that it is the only valid copy.
True or false: Gustafson's law shows that Amdahl's law is wrong.::False. They answer different questions: a fixed problem size and a growing one.
True or false: Speedup can sometimes be greater than the number of cores.::True. Splitting the data may let it fit into caches.
True or false: Cache coherence alone guarantees sequential consistency.::False. Coherence concerns one location. Store buffers can still reorder operations on different ones.
True or false: A program with no data races behaves as if sequentially consistent in languages that promise this.::True. C++, Java and others give this guarantee for correctly synchronised programs.
True or false: In standard CPython, threads never improve performance.::False. They help when threads wait for input or output, or run extension code that releases the GIL.

## Quick questions
#flashcards/oc/ch43/mcq
A program is 80% parallel. What is the speedup on 4 cores according to Amdahl's law?::2.5 (1 / (0.2 + 0.8/4) = 1 / 0.4 = 2.5.)
A job takes 90 s on one core and 15 s on 10 cores. What is the efficiency?::60% (The speedup is 6, and 6/10 = 0.6.)
Core A holds a line in state M and core B reads it. What states result?::A: Shared, B: Shared (A's change is written back and both keep a clean copy.)
Which problem is caused by unrelated variables lying in one cache block?::False sharing (Coherence works on whole blocks.)
Which statement about sequential consistency is true?::Each thread's operations appear in program order (Real processors relax this for speed, for example with store buffers.)
A task graph has work 1000 and span 50. What does Brent's bound give for 20 cores?::At most 100 (1000/20 + 50 = 100.)
You need to download 500 small files in standard CPython. What is a good choice?::Threads, because they spend their time waiting (The GIL is released during network waits.)
A core wants to write to a line that it holds as Shared. What must happen first?::The other copies are invalidated (The core needs sole ownership before it moves to Modified.)

## Cause and effect
#flashcards/oc/ch43/cause
What does this lead to: A thread writes to a block that other cores hold as Shared?::Their copies become Invalid and their next access misses.
What does this lead to: The serial fraction of a program is halved?::The maximum speedup doubles.
What does this lead to: Each core gets an uneven share of the work?::Some cores sit idle and the efficiency falls.
What does this lead to: A processor lets loads pass earlier stores?::Two threads may each miss the other's write, which sequential consistency forbids.
What does this lead to: Many cores spin on one lock with atomic exchange?::The lock's cache block bounces between them and slows every core.
What does this lead to: A CPU-heavy pure Python job is split over threads in standard CPython?::It runs no faster, because only one thread holds the GIL at a time.

## Common mistakes
#flashcards/oc/ch43/mistakes
What is wrong with: "Twice as many cores means half the time."::Only the parallel part gets faster, and overheads take some of that gain.
What is wrong with: "In MESI, Exclusive means that the block has been changed."::Exclusive is an unchanged sole copy. A changed sole copy is Modified.
What is wrong with: "False sharing gives wrong results."::The results are correct. It only harms performance.
What is wrong with: "Python has no GIL any more."::The ordinary CPython build still has it. The free-threaded build is a separate option.
What is wrong with: "Coherence and consistency are two words for the same thing."::Coherence is about one memory location. Consistency is about the order of operations on several.

## Sequences
#flashcards/oc/ch43/order
Put in order: A write to a Shared line in MESI::The core finds the line in the Shared state → It sends an invalidation request for the block → The other caches mark their copies Invalid and acknowledge → The core changes its own copy to Modified → The core carries out the write
Put in order: Making a program parallel sensibly::Measure where the time goes → Estimate the possible gain with Amdahl's law → Split the main work into independent parts → Combine the partial results at the end → Measure the speedup and efficiency → Look for lock contention and false sharing

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
