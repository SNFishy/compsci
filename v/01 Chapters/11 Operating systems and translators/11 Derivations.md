---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 11
page: "derivations"
tags: ["oc/ch11", "oc/derivations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 11"]]})
```

> [!tabs]
> [[11 Source Notes|Source]] [[11 Simple Notes|Simple]] **Proofs** [[11 Flashcards|Flashcards]] [[11 Practice Questions|Questions]] [[11 Exam Paper|Paper]] [[11 Definitions|Defs]] [[11 Equations|Eqns]] [[10 Derivations|◀ 10]] [[12 Derivations|12 ▶]]

# 11 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 11, step by step. Practise putting the steps in order in [[Build the Proof]].

## Translating a logical address

> [!given] Start
> The page size is 512 bytes and the logical address is 1300. The page table maps page 0 to frame 6, page 1 to frame 2 and page 2 to frame 9.

1. Page number: $1300 \operatorname{DIV} 512 = 2$, because $2 \times 512 = 1024$.
2. Offset: $1300 - 1024 = 276$.
3. Look up page 2 in the table: frame 9.
4. The start of frame 9 is $9 \times 512 = 4608$.
5. Add the offset: $4608 + 276 = 4884$.

> [!result] Result
> The physical address is 4884.

## A trace of round robin

> [!given] Start
> P needs 4, Q needs 2 and R needs 5 units. All arrive at time 0 in that order, and the time slice is 3.

1. P runs from 0 to 3, with 1 left, and joins the back of the queue.
2. Q runs from 3 to 5 and finishes.
3. R runs from 5 to 8, with 2 left, and joins the back.
4. P runs from 8 to 9 and finishes.
5. R runs from 9 to 11 and finishes.

> [!result] Result
> Completion times are P 9, Q 5 and R 11, with a mean of $25 \div 3 = 8.33$.

## Why shortest job first gives the lowest mean

> [!given] Start
> Two neighbouring jobs in the running order take $a$ and then $b$, with $a > b$. All jobs arrive together, and the pair starts at time $t$.

1. In this order the pair finishes at $t + a$ and $t + a + b$, which add up to $2t + 2a + b$.
2. Swap them, and they finish at $t + b$ and $t + a + b$, which add up to $2t + a + 2b$.
3. The difference is $a - b$, which is positive, so the swap lowers the total.
4. No other job is affected, as the pair still ends at $t + a + b$.
5. So any order with a longer job before a shorter neighbour can be improved.

> [!result] Result
> The best order has no such pair, so it is shortest first.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
