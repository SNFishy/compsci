---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 33
page: "eqns"
tags: ["oc/ch33", "oc/equations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 33"]]})
```

> [!tabs]
> [[33 Source Notes|Source]] [[33 Simple Notes|Simple]] [[33 Derivations|Proofs]] [[33 Flashcards|Flashcards]] [[33 Practice Questions|Questions]] [[33 Exam Paper|Paper]] [[33 Definitions|Defs]] **Eqns** [[32 Equations|◀ 32]] [[34 Equations|34 ▶]]

# 33 · Equations

> [!hero] Chapter 33: CPU scheduling

> [!lede]
> Chapter 33: CPU scheduling

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Turnaround, response and waiting time
$$ T_{turn}=T_{done}-T_{arr},\quad T_{resp}=T_{first}-T_{arr},\quad T_{wait}=T_{turn}-T_{burst} $$
where $T_{done}$ = completion time, $T_{arr}$ = arrival time, $T_{first}$ = time of first running, $T_{burst}$ = CPU time needed
Use for one job. Average the results over all jobs to compare schedulers.

### Exponential average of bursts
$$ \tau_{n+1}=\alpha\,t_n+(1-\alpha)\,\tau_n $$
where $\tau_{n+1}$ = next estimate, $t_n$ = last measured burst, $\tau_n$ = last estimate, $\alpha$ = weight between 0 and 1
Use for predicting the next CPU burst in shortest job first.

### Longest wait in round robin
$$ W_{max}=(n-1)\,q $$
where $n$ = number of ready processes, $q$ = time quantum
Use for the longest time until a process gets its next turn, ignoring context switches.

### CPU utilisation with context switches
$$ U=\frac{q}{q+s} $$
where $U$ = fraction of time spent on useful work, $q$ = time quantum, $s$ = context switch time
Use when every process uses its full quantum.

### Utilisation test for earliest deadline first
$$ \sum_i \frac{C_i}{T_i}\le 1 $$
where $C_i$ = CPU time per period of task $i$, $T_i$ = period of task $i$
Use for independent periodic tasks on one core with deadlines equal to their periods.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
