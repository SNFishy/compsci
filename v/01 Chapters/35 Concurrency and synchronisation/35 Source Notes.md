---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 35
page: "source"
tags: ["oc/ch35", "oc/source"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 35"]]})
```

> [!tabs]
> **Source** [[35 Simple Notes|Simple]] [[35 Derivations|Proofs]] [[35 Flashcards|Flashcards]] [[35 Practice Questions|Questions]] [[35 Exam Paper|Paper]] [[35 Definitions|Defs]] [[35 Equations|Eqns]] [[34 Source Notes|◀ 34]] [[36 Source Notes|36 ▶]]

# 35 · Concurrency and synchronisation

> [!lede]
> The full notes for chapter 35, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 35 · Source Notes
> Written for this site from read alongside *The Little Book of Semaphores* (Downey) and *Operating Systems: Three Easy Pieces* (Arpaci-Dusseau), with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 35, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 35})
```

## Contents
[[#35.1 Threads and race conditions|35.1]] · [[#35.2 Locks|35.2]] · [[#35.3 Semaphores|35.3]] · [[#35.4 Condition variables and the producer-consumer problem|35.4]] · [[#35.5 Deadlock|35.5]] · [[#35.6 Classic problems and Python in practice|35.6]]

## 35.1 Threads and race conditions

> [!sec]- Read 35.1
> A **thread** is a separate flow of control inside a process. Each thread has its own stack and registers, but all the threads of a process share its heap, global data and open files. Threads make it easy to share work, to keep a program responsive while something slow happens, and to use several cores.
>
> Sharing is also the danger. The scheduler can switch threads between almost any two machine steps. A **race condition** exists when the result depends on the timing of the threads. The classic case is the lost update. The statement `total += 1` is really three steps: read, add, write. If two threads both read the old value before either one writes, one update disappears.
>
> The program below uses a barrier to force that unlucky timing, so that it happens every time.
>
> ```python
> import threading
> total = 0
> both_have_read = threading.Barrier(2)
>
> def add_one():
>     global total
>     copy = total              # read
>     both_have_read.wait()     # wait until both threads have read
>     total = copy + 1          # write
>
> ts = [threading.Thread(target=add_one) for _ in range(2)]
> for t in ts: t.start()
> for t in ts: t.join()
> print(total)                  # 1
> ```
>
> In a real program the bad order may occur once in a million runs. That makes such bugs hard to find: a test that passes proves very little.
>
> A **critical section** is a piece of code that uses shared data and must not be run by two threads at once. The property we want is **mutual exclusion**: at most one thread is inside at a time. A good solution also guarantees progress (if the section is free, some waiting thread gets in) and bounded waiting (nobody waits for ever).


## 35.2 Locks

> [!sec]- Read 35.2
> A **lock** (or mutex) has two operations. `acquire` waits until the lock is free and then takes it. `release` gives it back. If every access to some shared data happens while holding the same lock, the critical sections cannot overlap.
>
> ```python
> import threading
> total, lock = 0, threading.Lock()
>
> def work(n):
>     global total
>     for _ in range(n):
>         with lock:            # acquire here, release at the end of the block
>             total += 1
>
> ts = [threading.Thread(target=work, args=(10000,)) for _ in range(4)]
> for t in ts: t.start()
> for t in ts: t.join()
> print(total)                  # 40000
> ```
>
> The `with` statement releases the lock even if an exception is raised, which is safer than calling `release` yourself.
>
> How is a lock built? An ordinary read followed by a write is not enough, because two threads could both see "free". The hardware provides an **atomic operation**, one that cannot be divided. **Test-and-set** writes 1 to a memory word and returns the old value in one step. Whoever gets 0 back has the lock. **Compare-and-swap** is a more general form. A lock that tries again and again is a **spinlock**. Spinning is fine if the wait is very short and another core holds the lock. Otherwise the thread should sleep and let the kernel wake it.
>
> The choice of what each lock protects is called its **granularity**. One big lock is simple but makes threads queue. Many small locks allow more parallel work but are easier to get wrong. Keep critical sections short, and never do slow input or output while holding a lock if it can be avoided.
>
> > [!example] What does this lock protect?
> > A bank keeps `balance` with a lock. `withdraw` checks `balance >= amount` and then subtracts, but it takes the lock only for the subtraction.
> > Two threads both withdraw 80 from a balance of 100. Both checks happen first, and both pass.
> > The subtractions are then done one after the other, and the balance becomes $-60$.
> > The check and the subtraction depend on each other, so they must be in the same critical section.


## 35.3 Semaphores

> [!sec]- Read 35.3
> A **semaphore** is an integer counter with two atomic operations. `acquire` (also called wait, down or P) waits until the counter is greater than 0 and then decreases it by 1. `release` (signal, up or V) increases it by 1 and wakes a waiting thread if there is one. The counter never goes below 0 in this form.
>
> The initial value decides what the semaphore does.
>
> | Initial value | Use |
> |---|---|
> | 1 | mutual exclusion, like a lock |
> | 0 | ordering: one thread waits for an event in another |
> | $n$ | at most $n$ threads may use a resource at once |
>
> ```python
> import threading
> ready, log = threading.Semaphore(0), []
>
> def first():
>     log.append("data prepared")
>     ready.release()               # signal the event
>
> def second():
>     ready.acquire()               # wait for the event
>     log.append("data used")
>
> b = threading.Thread(target=second); a = threading.Thread(target=first)
> b.start(); a.start(); a.join(); b.join()
> print(log)                        # ['data prepared', 'data used']
> ```
>
> The order is guaranteed, although `second` starts first. If the signal comes before the wait, the counter remembers it, so nothing is lost.
>
> A lock and a **binary semaphore** are similar but have different rules. A lock has an owner, and the thread that took it should release it. Any thread may release a semaphore, which is why it is suitable for signalling. (Python's `Lock` does not check the owner, but its `RLock` does.)


## 35.4 Condition variables and the producer-consumer problem

> [!sec]- Read 35.4
> In the **producer-consumer problem**, producers put items into a buffer of limited size and consumers take them out. A producer must wait while the buffer is full, and a consumer must wait while it is empty.
>
> A **condition variable** lets a thread sleep until some condition on shared data may have become true. It is always used with a lock. `wait` releases the lock and puts the thread to sleep in one atomic step, and takes the lock again before it returns. `notify` wakes one waiting thread, and `notify_all` wakes them all.
>
> ```python
> import threading
> from collections import deque
>
> class Buffer:
>     def __init__(self, size):
>         self.items, self.size = deque(), size
>         self.lock = threading.Lock()
>         self.not_full = threading.Condition(self.lock)
>         self.not_empty = threading.Condition(self.lock)
>
>     def put(self, x):
>         with self.lock:
>             while len(self.items) == self.size: self.not_full.wait()
>             self.items.append(x)
>             self.not_empty.notify()
>
>     def get(self):
>         with self.lock:
>             while not self.items: self.not_empty.wait()
>             x = self.items.popleft()
>             self.not_full.notify()
>             return x
>
> buf, out = Buffer(2), []
> p = threading.Thread(target=lambda: [buf.put(i) for i in range(6)])
> c = threading.Thread(target=lambda: out.extend(buf.get() for _ in range(6)))
> p.start(); c.start(); p.join(); c.join()
> print(out)        # [0, 1, 2, 3, 4, 5]
> ```
>
> The condition is tested in a `while` loop, not an `if`. When a woken thread finally gets the lock, another thread may already have changed the data, so it must check again. Some systems also allow **spurious wake-ups**, where a thread wakes without a notification.
>
> A condition variable has no memory. A notification with nobody waiting is lost, which is why the shared data itself must record the state. Python's `queue.Queue` packages all this, and it is the best choice in ordinary programs.


## 35.5 Deadlock

> [!sec]- Read 35.5
> **Deadlock** is a state in which each thread in a group waits for something that only another thread in the group can provide. Suppose that thread 1 holds lock A and wants B, while thread 2 holds B and wants A. Neither can ever continue.
>
> Deadlock can happen only if all four **Coffman conditions** hold at once:
>
> 1. mutual exclusion: a resource can be held by only one thread;
> 2. hold and wait: a thread holds one resource while it waits for another;
> 3. no pre-emption: a resource cannot be taken away by force;
> 4. circular wait: there is a cycle of threads, each waiting for the next.
>
> Removing any one of them prevents deadlock. The most practical method is a **lock ordering**: give all the locks a fixed order and always acquire them in that order. A cycle would need some thread to go backwards in the order, so circular wait is impossible.
>
> > [!example] Two bank transfers
> > `transfer(a, b)` locks account a and then account b.
> > `transfer(x, y)` and `transfer(y, x)` run at the same time. The first locks x and the second locks y.
> > Each now waits for the lock that the other one holds. This is deadlock.
> > Fix: lock the account with the smaller number first, whatever the direction of the transfer.
> > Both threads now try x first (if x is smaller). One gets it, takes y as well, finishes and releases both.
>
> Other approaches exist. A thread can try to take a second lock and release the first if it fails, but two threads may then repeat this for ever, which is **livelock**. A system can check each request with the **banker's algorithm** and grant it only if all threads could still finish, but this requires knowing the maximum needs in advance. Databases often let deadlock happen, detect a cycle in the graph of waiting transactions, and cancel one of them.


## 35.6 Classic problems and Python in practice

> [!sec]- Read 35.6
> The **dining philosophers** sit round a table with one fork between each pair, and each needs both neighbouring forks to eat. If all of them pick up the left fork first, all wait for ever. Lock ordering solves it: number the forks and take the lower number first, so one philosopher reaches right first.
>
> In the **readers-writers problem** many threads may read at the same time, but a writer needs to be alone. A simple solution counts the readers: the first one locks out writers and the last one lets them in again. If readers keep arriving, a writer may starve, so practical versions stop new readers once a writer is waiting.
>
> In standard CPython a **global interpreter lock** (GIL) lets only one thread run Python code at a time. This has two effects. Threads do not speed up pure Python calculations, but they do help when most of the time is spent waiting for files or networks, because the GIL is released during the wait. For calculations on several cores, use processes, for example with `multiprocessing`. Recent versions also offer an optional build without the GIL.
>
> The GIL does not make programs safe. It protects the interpreter's own data, not yours. A switch can still happen between the read and the write of `total += 1`.
>
> ```python
> import threading, queue
> jobs, done = queue.Queue(), queue.Queue()
>
> def worker():
>     while (n := jobs.get()) is not None:      # None means stop
>         done.put(n * n)
>
> ts = [threading.Thread(target=worker) for _ in range(3)]
> for t in ts: t.start()
> for n in range(5): jobs.put(n)
> for _ in ts: jobs.put(None)
> for t in ts: t.join()
> print(sorted(done.get() for _ in range(5)))   # [0, 1, 4, 9, 16]
> ```
>
> Here the threads share nothing except two queues. Passing messages in place of sharing variables removes most chances for races. Good habits are to share as little as possible, make shared data immutable where you can, and write down which lock protects which data.

## Key Terms

[[35 Definitions#Thread|thread]], [[35 Definitions#Race condition|race condition]], [[35 Definitions#Critical section|critical section]], [[35 Definitions#Mutual exclusion|mutual exclusion]], [[35 Definitions#Lock|lock]], [[35 Definitions#Atomic operation|atomic operation]], [[35 Definitions#Spinlock|spinlock]], [[35 Definitions#Semaphore|semaphore]], [[35 Definitions#Condition variable|condition variable]], [[35 Definitions#Deadlock|deadlock]], [[35 Definitions#Livelock|livelock]], [[35 Definitions#Lock ordering|lock ordering]], [[35 Definitions#Global interpreter lock|global interpreter lock]]

## Summary

Threads that share data can interleave in any order, so programs need locks, semaphores and condition variables to stay correct.

---
Worked problems are in [[35 Practice Questions]] and the chapter paper is [[35 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 35})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 35, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
