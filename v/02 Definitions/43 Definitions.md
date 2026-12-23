---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 43
page: "defs"
tags: ["oc/ch43", "oc/definitions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 43"]]})
```

> [!tabs]
> [[43 Source Notes|Source]] [[43 Simple Notes|Simple]] [[43 Derivations|Proofs]] [[43 Flashcards|Flashcards]] [[43 Practice Questions|Questions]] [[43 Exam Paper|Paper]] **Defs** [[43 Equations|Eqns]] [[42 Definitions|◀ 42]] [[44 Definitions|44 ▶]]

# 43 · Definitions

> [!hero] Chapter 43: Multicore and parallel performance

> [!lede]
> Chapter 43: Multicore and parallel performance

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Speedup
The running time on one core divided by the running time on p cores.

### Efficiency
The speedup divided by the number of cores.

### Amdahl's law
The limit on speedup, for a fixed problem size, set by the fraction of work that is serial.

### Gustafson's law
The speedup when the problem size grows with the number of cores.

### Span
The length of the longest chain of dependent tasks in a computation.

### Cache coherence
The guarantee that all cores agree on the order of writes to each single location.

### MESI
A coherence protocol in which each cache line is Modified, Exclusive, Shared or Invalid.

### False sharing
Slowdown caused by threads updating different variables that lie in the same cache block.

### Sequential consistency
The model in which all operations appear in one order that respects each thread's program order.

### Store buffer
A small queue in a core that holds writes before they reach the cache.

### Memory fence
An instruction that stops memory operations from being reordered across it.

### Data race
Two threads accessing the same location at the same time, at least one writing, without synchronisation.

### Global interpreter lock
The lock in standard CPython that lets only one thread run Python bytecode at a time.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
