---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 35
page: "defs"
tags: ["oc/ch35", "oc/definitions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 35"]]})
```

> [!tabs]
> [[35 Source Notes|Source]] [[35 Simple Notes|Simple]] [[35 Derivations|Proofs]] [[35 Flashcards|Flashcards]] [[35 Practice Questions|Questions]] [[35 Exam Paper|Paper]] **Defs** [[35 Equations|Eqns]] [[34 Definitions|◀ 34]] [[36 Definitions|36 ▶]]

# 35 · Definitions

> [!hero] Chapter 35: Concurrency and synchronisation

> [!lede]
> Chapter 35: Concurrency and synchronisation

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Thread
A flow of control within a process that has its own stack but shares the process's memory with other threads.

### Race condition
A fault in which the result of a program depends on the timing of its threads.

### Critical section
A piece of code that uses shared data and must not be run by more than one thread at once.

### Mutual exclusion
The property that at most one thread is in a critical section at a time.

### Lock
An object that only one thread can hold at a time, used to protect shared data.

### Atomic operation
An operation that appears to happen all at once, with no other thread able to see it half done.

### Spinlock
A lock on which a waiting thread keeps testing in a loop and does not sleep.

### Semaphore
A counter with an operation that waits until it is positive and decreases it, and an operation that increases it.

### Condition variable
An object on which a thread can sleep, releasing a lock, until another thread notifies it.

### Deadlock
A state in which each thread in a group waits for something held by another thread in the group.

### Livelock
A state in which threads keep reacting to each other and changing state but make no progress.

### Lock ordering
A rule that all threads acquire locks in the same fixed order, which prevents circular waiting.

### Global interpreter lock
The lock in standard CPython that lets only one thread execute Python code at a time.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
