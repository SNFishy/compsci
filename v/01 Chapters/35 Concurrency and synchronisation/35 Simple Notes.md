---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 35
page: "simple"
tags: ["oc/ch35", "oc/simple"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 35"]]})
```

> [!tabs]
> [[35 Source Notes|Source]] **Simple** [[35 Derivations|Proofs]] [[35 Flashcards|Flashcards]] [[35 Practice Questions|Questions]] [[35 Exam Paper|Paper]] [[35 Definitions|Defs]] [[35 Equations|Eqns]] [[34 Simple Notes|◀ 34]] [[36 Simple Notes|36 ▶]]

# 35 · Concurrency and synchronisation (simple)

> [!lede]
> Chapter 35 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 35, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 35})
```

> [!oneline] In one sentence
> When several workers use the same things at the same time, they need rules about whose turn it is, or their work gets mixed up.

Two flatmates check the fridge, see that there is no milk, and both go out to buy some. Each acted sensibly, but nobody knew what the other was doing between looking and buying. That is a race condition. A note on the fridge saying "I am buying milk" is a lock, as long as only one person can put it there.

Notes can also cause trouble. If you hold the only pan and wait for the only knife, while your flatmate holds the knife and waits for the pan, nobody eats. That is deadlock.

## Races (35.1)
- [[35 Definitions#Thread|Threads]] share memory, and the computer can switch between them at almost any moment.
- A [[35 Definitions#Race condition|race condition]] means that the result depends on lucky timing.
- `total += 1` is really a read, an addition and a write.

## Locks (35.2)
- Only one thread can hold a [[35 Definitions#Lock|lock]] at a time.
- All code that uses the shared data must use the same lock.
- The check and the change must be inside the same locked block.

## Waiting for each other (35.3-35.4)
- A [[35 Definitions#Semaphore|semaphore]] is a counter of permits.
- A [[35 Definitions#Condition variable|condition variable]] lets a thread sleep until the data changes.
- After waking up, always check the condition again.

## Deadlock and good habits (35.5-35.6)
- [[35 Definitions#Deadlock|Deadlock]] needs a circle of threads that wait for each other.
- Taking locks in the same order everywhere makes such a circle impossible.
- Queues let threads pass messages with no other shared data.

## Common mistakes
- Thinking that Python's global interpreter lock makes `x += 1` safe.
- Using `if` where `while` is needed around `wait`.
- Locking the change but not the check that comes before it.

## Links to related chapters
- [[32 Simple Notes|32 · Processes and system calls]]: processes do not share memory by default, but threads do.
- [[33 Simple Notes|33 · CPU scheduling]]: the scheduler decides when threads are switched.
- [[43 Simple Notes|43 · Multicore and parallel performance]]: how much faster several threads can make a program.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 35})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 35, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
