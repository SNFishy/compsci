---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 42
page: "defs"
tags: ["oc/ch42", "oc/definitions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 42"]]})
```

> [!tabs]
> [[42 Source Notes|Source]] [[42 Simple Notes|Simple]] [[42 Derivations|Proofs]] [[42 Flashcards|Flashcards]] [[42 Practice Questions|Questions]] [[42 Exam Paper|Paper]] **Defs** [[42 Equations|Eqns]] [[41 Definitions|◀ 41]] [[43 Definitions|43 ▶]]

# 42 · Definitions

> [!hero] Chapter 42: Caches and pipelining

> [!lede]
> Chapter 42: Caches and pipelining

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Temporal locality
The tendency to use the same data again soon.

### Spatial locality
The tendency to use data near a recent access soon.

### Cache block
The fixed-size unit, often 64 bytes, moved between levels of the hierarchy.

### Tag
The high address bits stored with a cache line to show which block it holds.

### Associativity
The number of lines in each set, which is the number of places a given block may go.

### Conflict miss
A miss caused by too many blocks mapping to one set although there is room elsewhere.

### AMAT
Average memory access time: the hit time plus the miss rate times the miss penalty.

### Write-back
A policy that writes a changed block to the next level only when it is evicted.

### Write-through
A policy that sends every write to the next level at once.

### Dirty bit
A flag showing that a cached block has been changed and not yet written back.

### Data hazard
A pipeline problem in which an instruction needs a result that is not ready.

### Forwarding
Passing a result directly from a later pipeline stage to an earlier one before it is written to a register.

### Load-use hazard
A data hazard in which an instruction uses the value loaded by the one just before it.

### Branch prediction
Guessing the outcome of a branch so that fetching can continue.

### CPI
The average number of clock cycles per instruction.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
