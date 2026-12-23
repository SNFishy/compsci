---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 42
page: "eqns"
tags: ["oc/ch42", "oc/equations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 42"]]})
```

> [!tabs]
> [[42 Source Notes|Source]] [[42 Simple Notes|Simple]] [[42 Derivations|Proofs]] [[42 Flashcards|Flashcards]] [[42 Practice Questions|Questions]] [[42 Exam Paper|Paper]] [[42 Definitions|Defs]] **Eqns** [[41 Equations|◀ 41]] [[43 Equations|43 ▶]]

# 42 · Equations

> [!hero] Chapter 42: Caches and pipelining

> [!lede]
> Chapter 42: Caches and pipelining

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Average memory access time
$$ AMAT = t_{hit} + m \times t_{penalty} $$
where $t_{hit}$ = hit time, $m$ = miss rate, $t_{penalty}$ = extra time for a miss
Use for one level. For several levels, put the AMAT of the next level in as the penalty.

### Address fields
$$ b = \log_2 B, \qquad s = \log_2 \frac{C}{B E}, \qquad t = a - s - b $$
where $B$ = block size in bytes, $C$ = cache size in bytes, $E$ = ways per set, $a$ = address bits, $b$ = offset bits, $s$ = index bits, $t$ = tag bits
Use for splitting an address into its tag, index and offset.

### Pipeline cycles
$$ N = k + (n - 1) + \text{stalls} $$
where $N$ = total cycles, $k$ = number of stages, $n$ = number of instructions
Use for a single-issue pipeline.

### CPI with branch prediction
$$ CPI = 1 + f \times m \times p $$
where $f$ = fraction of instructions that are branches, $m$ = misprediction rate, $p$ = penalty in cycles
Use when wrong predictions are the only source of stalls.

### Processor time
$$ T = I \times CPI \times t_{cycle} $$
where $T$ = running time, $I$ = number of instructions, $t_{cycle}$ = clock cycle time
Use for comparing processors. Clock speed alone is not enough.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
