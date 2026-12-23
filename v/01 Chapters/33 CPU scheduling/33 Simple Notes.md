---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 33
page: "simple"
tags: ["oc/ch33", "oc/simple"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 33"]]})
```

> [!tabs]
> [[33 Source Notes|Source]] **Simple** [[33 Derivations|Proofs]] [[33 Flashcards|Flashcards]] [[33 Practice Questions|Questions]] [[33 Exam Paper|Paper]] [[33 Definitions|Defs]] [[33 Equations|Eqns]] [[32 Simple Notes|◀ 32]] [[34 Simple Notes|34 ▶]]

# 33 · CPU scheduling (simple)

> [!lede]
> Chapter 33 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 33, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 33})
```

> [!oneline] In one sentence
> Scheduling is queue management for the CPU: serving the shortest job first keeps the average wait low, and taking turns keeps everybody feeling served.

Think of a supermarket with one till. First come, first served is fair, but one full trolley holds up ten people with a single item. Letting the smallest baskets go first cuts the average wait, but the person with the full trolley may wait all day. Letting everybody scan three items at a time and then go to the back means that nobody waits long for a first turn, but everybody leaves later.

Operating systems face the same choices, but thousands of times per second, and without knowing how full the baskets are.

## What to measure (33.1)
- [[33 Definitions#Turnaround time|Turnaround time]] is the whole time from arrival to finish.
- [[33 Definitions#Response time|Response time]] is the time until the first turn.
- A rule that is good for one is often bad for the other.

## Running jobs by length (33.2-33.3)
- First come, first served suffers when a long job is at the front.
- Shortest job first gives the best average if all jobs arrive together.
- Shortest remaining time first also lets a new short job interrupt a long one.

## Taking turns (33.4)
- [[33 Definitions#Round robin|Round robin]] gives each process a short [[33 Definitions#Time quantum|time quantum]].
- A shorter quantum feels quicker but wastes more time on switching.

## Learning from behaviour (33.5-33.6)
- A [[33 Definitions#Multi-level feedback queue|multi-level feedback queue]] starts every job at the top and lets long jobs sink.
- A regular boost moves everybody back up, so that nobody starves.
- Modern Linux schedulers aim to give each process a fair share.

## Common mistakes
- Mixing up waiting time and response time. They are equal only if a job is never interrupted.
- Forgetting to subtract the arrival time.
- Letting shortest job first interrupt a running job. That is shortest remaining time first.

## Links to related chapters
- [[32 Simple Notes|32 · Processes and system calls]]: process states and context switches.
- [[30 Simple Notes|30 · Greedy algorithms]]: the exchange argument that proves shortest job first.
- [[43 Simple Notes|43 · Multicore and parallel performance]]: scheduling work across many cores.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 33})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 33, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
