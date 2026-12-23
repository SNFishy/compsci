---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 33
page: "defs"
tags: ["oc/ch33", "oc/definitions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 33"]]})
```

> [!tabs]
> [[33 Source Notes|Source]] [[33 Simple Notes|Simple]] [[33 Derivations|Proofs]] [[33 Flashcards|Flashcards]] [[33 Practice Questions|Questions]] [[33 Exam Paper|Paper]] **Defs** [[33 Equations|Eqns]] [[32 Definitions|◀ 32]] [[34 Definitions|34 ▶]]

# 33 · Definitions

> [!hero] Chapter 33: CPU scheduling

> [!lede]
> Chapter 33: CPU scheduling

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Turnaround time
The time from the arrival of a job to its completion.

### Response time
The time from the arrival of a job to the moment it first runs.

### Waiting time
The total time a job spends ready but not running.

### CPU burst
A period in which a process calculates without waiting for input or output.

### Pre-emptive scheduling
Scheduling in which a running process can be stopped so that another can run.

### First come, first served
A rule that runs jobs to completion in order of arrival.

### Convoy effect
The delay of many short jobs behind one long job.

### Shortest job first
A non-pre-emptive rule that runs the ready job with the shortest CPU burst.

### Shortest remaining time first
A pre-emptive rule that always runs the ready job with the least CPU time left.

### Round robin
A rule in which the ready processes take turns, each running for at most one time quantum.

### Time quantum
The longest time a process may run before the scheduler gives another process a turn.

### Starvation
The situation in which a process waits without limit because others are always chosen first.

### Ageing
Slowly raising the priority of a process that has waited for a long time.

### Multi-level feedback queue
A scheduler with several priority queues that moves processes between them according to their past CPU use.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
