---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 43
page: "source"
tags: ["oc/ch43", "oc/source"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 43"]]})
```

> [!tabs]
> **Source** [[43 Simple Notes|Simple]] [[43 Derivations|Proofs]] [[43 Flashcards|Flashcards]] [[43 Practice Questions|Questions]] [[43 Exam Paper|Paper]] [[43 Definitions|Defs]] [[43 Equations|Eqns]] [[42 Source Notes|◀ 42]] [[44 Source Notes|44 ▶]]

# 43 · Multicore and parallel performance

> [!lede]
> The full notes for chapter 43, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 43 · Source Notes
> Written for this site from read alongside *Dive Into Systems* (Matthews, Newhall, Webb) and *Basic Computer Architecture* (Sarangi), with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 43, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 43})
```

## Contents
[[#43.1 Why multicore, and how to measure speedup|43.1]] · [[#43.2 Amdahl's law|43.2]] · [[#43.3 Gustafson's law, work and span|43.3]] · [[#43.4 Cache coherence and MESI|43.4]] · [[#43.5 False sharing and the cost of sharing|43.5]] · [[#43.6 Memory consistency|43.6]] · [[#43.7 Parallelism in Python|43.7]]

## 43.1 Why multicore, and how to measure speedup

> [!sec]- Read 43.1
> For decades single processors got faster with every generation. In the mid-2000s this slowed sharply. The power used by switching transistors is roughly $P = CV^2f$, where $C$ is the switched capacitance, $V$ the voltage and $f$ the frequency. As voltages could no longer be reduced much, higher clock rates meant more heat than a chip could shed. Designers used the extra transistors for more **cores** instead.
>
> Let $T_p$ be the running time on $p$ cores. The **speedup** is $S_p = T_1/T_p$ and the **efficiency** is $S_p/p$, the share of the cores' time that is well used. A speedup of $p$ is called linear. $T_1$ should be the time of the best serial program, not the parallel program run on one core, or the result looks better than it is.
>
> > [!example] Speedup and efficiency
> > A job takes 60 s on one core and 10 s on eight cores.
> > Speedup: $60/10 = 6$. Efficiency: $6/8 = 75\%$.
>
> Speedup is lost to several causes: serial sections, **synchronisation** (waiting for locks), **load imbalance** (some cores finish early), communication, and competition for shared caches and memory bandwidth. Occasionally the speedup is greater than $p$, called superlinear. The usual reason is that the data, once divided, fits into the cores' caches.
>
> Work can be split by data (**data parallelism**: the same operation on different elements) or by job (**task parallelism**: different operations at the same time).


## 43.2 Amdahl's law

> [!sec]- Read 43.2
> Suppose a fraction $s$ of the serial running time cannot be done in parallel, and the rest divides perfectly among $p$ cores. Then $T_p = sT_1 + (1-s)T_1/p$, which gives **Amdahl's law**:
>
> $$S_p = \frac{1}{s + \dfrac{1-s}{p}} \qquad \text{and} \qquad S_p < \frac{1}{s}$$
>
> > [!example] A program that is 90% parallel
> > $s = 0.1$ and $p = 8$: $S = 1/(0.1 + 0.9/8) = 1/0.2125 = 4.71$.
> > $p = 64$: $S = 1/(0.1 + 0.9/64) = 8.77$.
> > However many cores there are, $S$ stays below $1/0.1 = 10$.
>
> ```python
> def amdahl(s, p):
>     return 1 / (s + (1 - s) / p)
>
> for s in (0.01, 0.1, 0.25):
>     print(s, [round(amdahl(s, p), 1) for p in (4, 16, 64, 1024)])
> # 0.01 [3.9, 13.9, 39.3, 91.2]
> # 0.1 [3.1, 6.4, 8.8, 9.9]
> # 0.25 [2.3, 3.4, 3.8, 4.0]
> ```
>
> The lesson is that the serial part soon dominates. The same formula applies to any improvement: if a part that takes a fraction $f$ of the time is made $k$ times faster, the overall speedup is $1/((1-f) + f/k)$. So optimise the part where the time goes.
>
> The law can be used in reverse. From a measured speedup, the serial fraction is estimated by $s = \dfrac{1/S - 1/p}{1 - 1/p}$, known as the Karp-Flatt metric. If this grows as cores are added, overhead is growing as well.


## 43.3 Gustafson's law, work and span

> [!sec]- Read 43.3
> Amdahl fixes the problem size. In practice people with bigger machines solve bigger problems: a finer weather grid, not the same forecast sooner. Let $s'$ be the serial fraction measured on the parallel machine, so the parallel run takes time 1, made of $s'$ and $1-s'$. A single core would need $s' + p(1-s')$ for the same work, which gives **Gustafson's law**:
>
> $$S_p = s' + p(1-s') = p - s'(p-1)$$
>
> With $s' = 0.1$ and $p = 64$ this gives 57.7. It does not contradict Amdahl. The two laws answer different questions, and the two serial fractions are measured in different runs. **Strong scaling** keeps the total problem fixed as cores are added. **Weak scaling** keeps the problem per core fixed.
>
> A finer model draws the computation as a graph of tasks and their dependencies. The **work** $T_1$ is the total of all tasks. The **span** $T_\infty$ is the longest chain of dependent tasks, which no number of cores can shorten. Any schedule obeys $T_p \ge T_1/p$ and $T_p \ge T_\infty$. A greedy scheduler, which never leaves a core idle while a task is ready, achieves **Brent's bound**:
>
> $$T_p \le \frac{T_1}{p} + T_\infty$$
>
> > [!example] Summing $n$ numbers with a tree of additions
> > The work is $n - 1$ additions, and the span is $\lceil \log_2 n \rceil$.
> > For $n = 1024$ and $p = 16$: at most $1023/16 + 10 \approx 73.9$ steps, compared with 1023.
> > The available parallelism is $T_1/T_\infty = 1023/10 \approx 102$, so more than about 100 cores would be wasted.


## 43.4 Cache coherence and MESI

> [!sec]- Read 43.4
> Each core has private caches, so one block may be held in several places. **Coherence** requires that all cores agree on the order of writes to each single location, and that a write eventually becomes visible to the others. Most hardware uses an **invalidation** protocol: before writing, a core gets exclusive ownership by making all the other copies invalid.
>
> In **MESI**, each line in each cache is in one of four states:
>
> | State | Meaning | Other copies? | Same as memory? |
> |---|---|---|---|
> | Modified | Changed here | None | No |
> | Exclusive | Only copy, not changed | None | Yes |
> | Shared | May be in several caches | Possibly | Yes |
> | Invalid | Not usable | - | - |
>
> A read miss loads the block as Exclusive if nobody else has it, or as Shared otherwise. If another core holds it as Modified, that core supplies the data, the change is written back, and both end up Shared. A write needs Modified. From Exclusive this is silent. From Shared or Invalid, the other copies are invalidated first.
>
> ```python
> def access(state, core, op):
>     others = [c for c in state if c != core]
>     if op == "W":
>         for c in others:
>             state[c] = "I"
>         state[core] = "M"
>     elif state[core] == "I":                      # read miss
>         shared = any(state[c] != "I" for c in others)
>         for c in others:
>             if state[c] != "I":
>                 state[c] = "S"
>         state[core] = "S" if shared else "E"
>
> st = {0: "I", 1: "I", 2: "I"}
> for core, op in [(0, "R"), (0, "W"), (1, "R"), (2, "W"), (0, "R")]:
>     access(st, core, op)
>     print(core, op, "".join(st.values()))
> # 0 R EII
> # 0 W MII
> # 1 R SSI
> # 2 W IIM
> # 0 R SIS
> ```
>
> Small systems **snoop** on a shared interconnect. Larger ones keep a **directory** recording which caches hold each block, so messages go only where they are needed.


## 43.5 False sharing and the cost of sharing

> [!sec]- Read 43.5
> Coherence works on whole blocks, not on variables. If two threads update different variables that happen to lie in the same 64-byte block, each write invalidates the other core's copy. The block bounces between the caches, although the threads share no data. This is **false sharing**.
>
> > [!example] Eight counters in one block
> > Eight threads each add to their own 8-byte counter in one array aligned to 64 bytes.
> > $8 \times 8 = 64$ bytes, so all the counters share one block, and every core fights for it.
> > Fix 1: pad each counter to 64 bytes, so that every one has its own block.
> > Fix 2: count in a local variable and add it to the shared array once at the end.
>
> The second fix is usually the better one, because it also removes traffic for truly shared data. **True sharing**, where threads really do update the same variable, needs a different algorithm: split the data, combine at the end, or update less often.
>
> A contended lock is a cache block that every core wants to write. In a simple spinlock using an atomic exchange, each attempt is a write, so waiting cores flood the interconnect with invalidations. The **test and test-and-set** lock improves this by reading first. Waiting cores then spin on a Shared copy in their own cache and only attempt the exchange when the value changes. Queue-based locks go further, giving each waiter its own block to spin on.
>
> Large machines often have **non-uniform memory access** (NUMA): each processor socket has its own memory, and reaching another socket's memory takes longer. Threads should run close to their data.


## 43.6 Memory consistency

> [!sec]- Read 43.6
> Coherence is about one location. **Consistency** is about the order in which operations on different locations appear to happen. The simplest model is **sequential consistency**: the result is as if all operations were carried out in one single order, with each thread's operations in program order.
>
> Take this test, where `x` and `y` start at 0. Thread 1 runs `x = 1; r1 = y`. Thread 2 runs `y = 1; r2 = x`. Can both `r1` and `r2` be 0?
>
> ```python
> from itertools import permutations
>
> T1, T2 = ["x=1", "r1=y"], ["y=1", "r2=x"]
> results = set()
> for order in permutations(T1 + T2):
>     if order.index(T1[0]) < order.index(T1[1]) and order.index(T2[0]) < order.index(T2[1]):
>         m = {"x": 0, "y": 0}
>         for step in order:
>             exec(step, {}, m)
>         results.add((m["r1"], m["r2"]))
> print(sorted(results))   # [(0, 1), (1, 0), (1, 1)]
> ```
>
> Under sequential consistency the result (0, 0) never appears. On real processors it can. A store waits in the core's private **store buffer** while the later load goes ahead, so each thread may read the old value before the other's store is visible. The x86 model, called total store order, allows this one kind of reordering. ARM allows many more.
>
> A **memory fence** instruction stops operations from moving past it. High-level languages offer a simpler deal: if a program has no **data races** (it uses locks or atomic variables for all shared data), it behaves as if memory were sequentially consistent. So the practical rule is to use the language's locks and atomics and not to invent your own signals with plain variables.


## 43.7 Parallelism in Python

> [!sec]- Read 43.7
> CPython, the standard Python interpreter, has traditionally had a **global interpreter lock** (GIL). Only the thread that holds it can run Python bytecode, so threads in pure Python code take turns instead of running in parallel.
>
> Threads are still useful. The GIL is released while a thread waits for input or output, so threads suit programs that wait on networks or disks. Many extension libraries also release it during long calculations in C. For CPU-heavy pure Python, use **processes**: each has its own interpreter and its own GIL. The price is start-up time, and copying data between processes.
>
> The GIL does not make your code thread-safe. `n += 1` is several steps (read, add, write), and a thread switch can fall between them, so a shared counter still needs a lock:
>
> ```python
> import threading
>
> total, lock = 0, threading.Lock()
>
> def add(times):
>     global total
>     for _ in range(times):
>         with lock:
>             total += 1
>
> threads = [threading.Thread(target=add, args=(10_000,)) for _ in range(4)]
> for t in threads:
>     t.start()
> for t in threads:
>     t.join()
> print(total)   # 40000
> ```
>
> The situation is changing. Python 3.13 added an experimental **free-threaded** build of CPython without the GIL. In Python 3.14 that build became officially supported, but it is still optional, and the ordinary download still has the GIL. The free-threaded build runs single-threaded code a little more slowly, and extension modules have to be adapted to it.
>
> > [!example] Choosing a tool
> > Download 200 web pages: threads or `asyncio`, because nearly all the time is spent waiting.
> > Resize 200 photos in pure Python: a process pool, because the work is computation.
> > Multiply large NumPy matrices: call the library, which may already use several cores.

## Key Terms

[[43 Definitions#Speedup|speedup]], [[43 Definitions#Efficiency|efficiency]], [[43 Definitions#Amdahl's law|amdahl's law]], [[43 Definitions#Gustafson's law|gustafson's law]], [[43 Definitions#Span|span]], [[43 Definitions#Cache coherence|cache coherence]], [[43 Definitions#MESI|MESI]], [[43 Definitions#False sharing|false sharing]], [[43 Definitions#Sequential consistency|sequential consistency]], [[43 Definitions#Store buffer|store buffer]], [[43 Definitions#Memory fence|memory fence]], [[43 Definitions#Data race|data race]], [[43 Definitions#Global interpreter lock|global interpreter lock]]

## Summary

More cores help only as far as the work can be split, the caches can agree and the threads can stay out of each other's way.

---
Worked problems are in [[43 Practice Questions]] and the chapter paper is [[43 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 43})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 43, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
