---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 32
page: "eqns"
tags: ["oc/ch32", "oc/equations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 32"]]})
```

> [!tabs]
> [[32 Source Notes|Source]] [[32 Simple Notes|Simple]] [[32 Derivations|Proofs]] [[32 Flashcards|Flashcards]] [[32 Practice Questions|Questions]] [[32 Exam Paper|Paper]] [[32 Definitions|Defs]] **Eqns** [[31 Equations|◀ 31]] [[33 Equations|33 ▶]]

# 32 · Equations

> [!hero] Chapter 32: Processes and system calls

> [!lede]
> Chapter 32: Processes and system calls

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Processes after repeated forks
$$ P = 2^{n} $$
where $P$ = total number of processes, $n$ = number of fork calls that every process executes in a row
Use when no process exits or branches between the calls. The number of new processes is $2^n - 1$.

### Context switch overhead
$$ L = \frac{s}{q+s} $$
where $L$ = fraction of time lost, $s$ = time for one context switch, $q$ = length of the time slice
Use when every time slice is fully used and followed by one switch.

### Cost of system calls in file reading
$$ N = \left\lceil \frac{B}{b} \right\rceil $$
where $N$ = number of read calls, $B$ = number of bytes wanted, $b$ = buffer size in bytes
Use for showing why a larger buffer reduces overhead: the total cost of the calls is $N$ times the cost of one.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
