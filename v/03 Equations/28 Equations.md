---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 28
page: "eqns"
tags: ["oc/ch28", "oc/equations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 28"]]})
```

> [!tabs]
> [[28 Source Notes|Source]] [[28 Simple Notes|Simple]] [[28 Derivations|Proofs]] [[28 Flashcards|Flashcards]] [[28 Practice Questions|Questions]] [[28 Exam Paper|Paper]] [[28 Definitions|Defs]] **Eqns** [[27 Equations|◀ 27]] [[29 Equations|29 ▶]]

# 28 · Equations

> [!hero] Chapter 28: Building a CPU

> [!lede]
> Chapter 28: Building a CPU

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Performance equation
$$ T = IC \times CPI \times T_{clk} = \frac{IC\times CPI}{f} $$
where $T$ = execution time in seconds, $IC$ = instructions executed, $CPI$ = average cycles per instruction, $T_{clk}$ = clock period in seconds, $f$ = clock frequency in hertz
Use when comparing processors or compilers on the same program.

### Average CPI
$$ CPI = \sum_i p_i \times CPI_i $$
where $p_i$ = fraction of executed instructions of type $i$, $CPI_i$ = cycles for type $i$
Use when different kinds of instruction take different numbers of cycles.

### Amdahl's law
$$ S = \frac{1}{(1-p) + p/s} $$
where $S$ = overall speedup, $p$ = fraction of the old time that is improved, $s$ = speedup of that part
Use when only part of the execution time is made faster.

### Branch target
$$ PC_{next} = \begin{cases} PC + imm & \text{if the branch is taken}\\ PC + 4 & \text{otherwise}\end{cases} $$
where $PC$ = address of the branch instruction, $imm$ = sign-extended byte offset
Use for RISC-V conditional branches with 4-byte instructions.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
