---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 35
page: "flashcards"
tags: ["oc/ch35", "oc/flashcards"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 35"]]})
```

> [!tabs]
> [[35 Source Notes|Source]] [[35 Simple Notes|Simple]] [[35 Derivations|Proofs]] **Flashcards** [[35 Practice Questions|Questions]] [[35 Exam Paper|Paper]] [[35 Definitions|Defs]] [[35 Equations|Eqns]] [[34 Flashcards|◀ 34]] [[36 Flashcards|36 ▶]]

# 35 · Flashcards

> [!lede]
> 82 flashcards for chapter 35. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch35/definitions
Define: Thread::A flow of control within a process that has its own stack but shares the process's memory with other threads.
Define: Race condition::A fault in which the result of a program depends on the timing of its threads.
Define: Critical section::A piece of code that uses shared data and must not be run by more than one thread at once.
Define: Mutual exclusion::The property that at most one thread is in a critical section at a time.
Define: Lock::An object that only one thread can hold at a time, used to protect shared data.
Define: Atomic operation::An operation that appears to happen all at once, with no other thread able to see it half done.
Define: Spinlock::A lock on which a waiting thread keeps testing in a loop and does not sleep.
Define: Semaphore::A counter with an operation that waits until it is positive and decreases it, and an operation that increases it.
Define: Condition variable::An object on which a thread can sleep, releasing a lock, until another thread notifies it.
Define: Deadlock::A state in which each thread in a group waits for something held by another thread in the group.
Define: Livelock::A state in which threads keep reacting to each other and changing state but make no progress.
Define: Lock ordering::A rule that all threads acquire locks in the same fixed order, which prevents circular waiting.
Define: Global interpreter lock::The lock in standard CPython that lets only one thread execute Python code at a time.

## Name the term
#flashcards/oc/ch35/terms
Which term means: A flow of control within a process that has its own stack but shares the process's memory with other threads.::Thread
Which term means: A fault in which the result of a program depends on the timing of its threads.::Race condition
Which term means: A piece of code that uses shared data and must not be run by more than one thread at once.::Critical section
Which term means: The property that at most one thread is in a critical section at a time.::Mutual exclusion
Which term means: An object that only one thread can hold at a time, used to protect shared data.::Lock
Which term means: An operation that appears to happen all at once, with no other thread able to see it half done.::Atomic operation
Which term means: A lock on which a waiting thread keeps testing in a loop and does not sleep.::Spinlock
Which term means: A counter with an operation that waits until it is positive and decreases it, and an operation that increases it.::Semaphore
Which term means: An object on which a thread can sleep, releasing a lock, until another thread notifies it.::Condition variable
Which term means: A state in which each thread in a group waits for something held by another thread in the group.::Deadlock
Which term means: A state in which threads keep reacting to each other and changing state but make no progress.::Livelock
Which term means: A rule that all threads acquire locks in the same fixed order, which prevents circular waiting.::Lock ordering
Which term means: The lock in standard CPython that lets only one thread execute Python code at a time.::Global interpreter lock

## Equations
#flashcards/oc/ch35/equations
State the formula for: Number of possible interleavings::$N=\frac{(a+b)!}{a!\,b!}$
In $N=\frac{(a+b)!}{a!\,b!}$, what does each symbol mean?::$N$ = number of orders, $a$ = atomic steps in thread 1, $b$ = atomic steps in thread 2
When do you use: Number of possible interleavings?::Use for showing why testing cannot cover all timings of even short threads.
State the formula for: Semaphore invariant::$v = v_0 + R - A,\qquad v\ge 0$
In $v = v_0 + R - A,\qquad v\ge 0$, what does each symbol mean?::$v$ = current value, $v_0$ = initial value, $R$ = number of completed releases, $A$ = number of completed acquires
When do you use: Semaphore invariant?::Use for reasoning about how many threads can have passed an acquire.
State the formula for: Range of an unprotected counter::$2 \le \text{final} \le n\,m$
In $2 \le \text{final} \le n\,m$, what does each symbol mean?::$n$ = number of threads (at least 2), $m$ = increments by each thread (at least 2)
When do you use: Range of an unprotected counter?::Use when a shared counter starts at 0 and has no lock. The upper value needs every update to survive, and the lower one is reached only by a very unlucky interleaving.
State the formula for: Bounded buffer rule::$0 \le P - C \le B$
In $0 \le P - C \le B$, what does each symbol mean?::$P$ = items produced, $C$ = items consumed, $B$ = size of the buffer
When do you use: Bounded buffer rule?::Use when checking a producer-consumer solution: every state must satisfy it.

## Key facts
#flashcards/oc/ch35/facts
What do the threads of a process share?::The heap, global data and open files. Each thread has its own stack and registers.
What three steps make `total += 1` unsafe?::Read the value, add 1 and write it back. A switch can happen between them.
What does mutual exclusion mean?::At most one thread is in the critical section at a time.
What does test-and-set do?::It writes 1 to a memory word and returns the old value in one atomic step.
Which initial value makes a semaphore act like a lock?::1.
Which initial value is used to make one thread wait for an event in another?::0.
What does wait do on a condition variable?::It releases the lock and sleeps in one atomic step, then takes the lock again before returning.
What are the four Coffman conditions?::Mutual exclusion, hold and wait, no pre-emption and circular wait.
How does lock ordering prevent deadlock?::It makes a circular wait impossible.
What is livelock?::Threads keep changing state in response to each other but make no progress.
When do Python threads speed up a program in standard CPython?::When they spend most of their time waiting for input or output.

## Explain why
#flashcards/oc/ch35/why
Why is a condition tested in a while loop around wait?::Another thread may change the data between the notification and the moment the woken thread gets the lock. The loop checks again before going on.
Why must wait release the lock and sleep in one atomic step?::If there were a gap between the two, a notification could arrive in it and be lost, and the thread would sleep for ever.
Why can a lock not be built from an ordinary read and an ordinary write by checking a flag?::Two threads could both read "free" before either writes "taken", so both would enter.
Why are race conditions hard to find by testing?::They need a particular timing that may occur very rarely, so a program can pass many tests and still be wrong.
Why does the GIL not remove the need for locks?::A thread switch can happen between the read and the write of a compound operation on your own data. The GIL only keeps the interpreter itself consistent.

## True or false
#flashcards/oc/ch35/truefalse
True or false: Threads of one process each have their own stack.::True. Each thread needs its own local variables and return addresses.
True or false: If a program passes 1000 tests, it has no race conditions.::False. The bad timing may simply not have happened during the tests.
True or false: A semaphore can be released by a thread that did not acquire it.::True. This is what makes it useful for signalling between threads.
True or false: A notification on a condition variable is remembered until some thread waits.::False. It is lost if nobody is waiting. The state must be stored in shared data.
True or false: Deadlock needs all four Coffman conditions at the same time.::True. So preventing any one of them prevents deadlock.
True or false: A spinlock is a good choice when the wait may last for seconds.::False. The waiting thread would waste CPU time. It should sleep.
True or false: In standard CPython, threads make pure Python calculations run in parallel on several cores.::False. The global interpreter lock lets only one thread run Python code at a time.

## Quick questions
#flashcards/oc/ch35/mcq
A semaphore starts at 3. Five threads call acquire and none has called release. How many threads are waiting?::2 (The first 3 pass and bring the counter to 0. The other 2 must wait.)
Two threads each run `x = x + 1` once without a lock, and x starts at 0. Which final values are possible?::1 or 2 (One update can be lost if both threads read 0. At least one write of 1 always happens.)
Which condition does a fixed lock order remove?::Circular wait (Threads may still hold one lock and wait for another, but the waiting can never form a cycle.)
Which tool lets a thread sleep until a buffer is no longer empty?::A condition variable (The consumer waits on the condition and the producer notifies it after adding an item.)
What is the main problem with holding a lock during a slow network request?::Other threads that need the lock must wait for a long time (The program is still correct, but it loses most of the benefit of threads.)
Which program gains most from threads in standard CPython with the GIL?::One that downloads 100 web pages (The GIL is released while a thread waits for the network. The others need the CPU all the time.)
What is a critical section?::Code that uses shared data and must be run by one thread at a time (The definition is about shared data, not about speed or importance.)
Thread 1 holds A and waits for B. Thread 2 holds B and waits for C. Thread 3 holds C and waits for nothing. Is there a deadlock?::No, because thread 3 can finish and release C (The chain of waiting has no cycle, so it will clear.)

## Cause and effect
#flashcards/oc/ch35/cause
What does this lead to: Two threads read a counter before either writes it back?::One update is lost
What does this lead to: Two threads take the same two locks in opposite orders?::Deadlock is possible
What does this lead to: A condition is tested with if and not while?::A woken thread may continue although the condition is false again
What does this lead to: A lock is held during a slow operation?::Other threads queue and the program runs almost like a single thread
What does this lead to: A thread stops without releasing its lock?::Every other thread that wants the lock waits for ever
What does this lead to: Readers keep arriving in a simple readers-writers solution?::A writer may starve

## Common mistakes
#flashcards/oc/ch35/mistakes
What is wrong with: "`x += 1` is one step, so it needs no lock."::It is a read, an addition and a write, and another thread can run in between.
What is wrong with: "Using a different lock in each thread protects the data."::All threads must use the same lock for the same data, or they do not exclude each other.
What is wrong with: "Deadlock and starvation are the same thing."::In deadlock a group of threads can never continue. In starvation one thread keeps being passed over while others make progress.
What is wrong with: "More locks always make a program safer."::They can cause deadlock and slow the program down. Each lock should have a clear purpose and order.
What is wrong with: "After notify, the waiting thread runs immediately."::It must first get the lock back, so other threads may run before it.

## Sequences
#flashcards/oc/ch35/order
Put in order: Producer adding to a bounded buffer::Acquire the lock → Wait while the buffer is full → Add the item to the buffer → Notify the not-empty condition → Release the lock
Put in order: How two transfers reach deadlock::Thread 1 acquires the lock of account x → Thread 2 acquires the lock of account y → Thread 1 asks for y and must wait → Thread 2 asks for x and must wait → Neither thread can ever continue

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
