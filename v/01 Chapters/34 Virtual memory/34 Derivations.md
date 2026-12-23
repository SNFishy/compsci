---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 34
page: "derivations"
tags: ["oc/ch34", "oc/derivations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 34"]]})
```

> [!tabs]
> [[34 Source Notes|Source]] [[34 Simple Notes|Simple]] **Proofs** [[34 Flashcards|Flashcards]] [[34 Practice Questions|Questions]] [[34 Exam Paper|Paper]] [[34 Definitions|Defs]] [[34 Equations|Eqns]] [[33 Derivations|◀ 33]] [[35 Derivations|35 ▶]]

# 34 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 34, step by step. Practise putting the steps in order in [[Build the Proof]].

## Effective access time with a TLB

> [!given] Start
> TLB time $t$, memory time $m$, hit rate $h$, a single-level page table and no page faults

1. On a hit the TLB is read and then the data, which costs $t+m$.
2. On a miss the TLB is read, then the page table entry in memory, then the data, which costs $t+m+m$.
3. Hits happen with probability $h$ and misses with probability $1-h$.
4. The average is $h(t+m)+(1-h)(t+2m)$.
5. Collect terms: $t+m+(1-h)m$.

> [!result] Result
> $EAT = t + m + (1-h)\,m$, so the only extra costs are the TLB time and one memory read on each miss

## Splitting a 39-bit virtual address into three levels

> [!given] Start
> 4 KiB pages and 8-byte page table entries

1. The offset needs $\log_2 4096 = 12$ bits.
2. The page number has $39-12=27$ bits.
3. Each table should fill one page, so it has $4096/8=512$ entries.
4. An index into 512 entries needs $\log_2 512 = 9$ bits.
5. So the number of levels is $27/9=3$.

> [!result] Result
> the address has three 9-bit indices and a 12-bit offset

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
