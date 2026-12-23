---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 42
page: "derivations"
tags: ["oc/ch42", "oc/derivations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 42"]]})
```

> [!tabs]
> [[42 Source Notes|Source]] [[42 Simple Notes|Simple]] **Proofs** [[42 Flashcards|Flashcards]] [[42 Practice Questions|Questions]] [[42 Exam Paper|Paper]] [[42 Definitions|Defs]] [[42 Equations|Eqns]] [[41 Derivations|◀ 41]] [[43 Derivations|43 ▶]]

# 42 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 42, step by step. Practise putting the steps in order in [[Build the Proof]].

## Pipeline speedup

> [!given] Start
> $n$ instructions, $k$ stages that each take time $t$, and no stalls or register overhead.

1. Without a pipeline each instruction takes $kt$, so the total is $nkt$.
2. With a pipeline the first instruction finishes after $kt$.
3. Each of the other $n-1$ instructions finishes $t$ later than the one before.
4. The pipelined time is $(k + n - 1)t$.
5. The speedup is $S = \dfrac{nk}{k + n - 1}$.
6. As $n$ grows, $k - 1$ becomes negligible and $S \to k$.

> [!result] Result
> the ideal speedup approaches the number of stages for long programs

## Misses when scanning an array

> [!given] Start
> an array of $n$ elements of $e$ bytes, aligned to a block, is read in order with block size $B$, starting with an empty cache.

1. The first element of each block misses and loads the whole block.
2. A block holds $B/e$ elements, so the next $B/e - 1$ accesses hit.
3. The miss rate is one in every $B/e$ accesses, which is $e/B$.
4. For 8-byte elements and 64-byte blocks this is $1/8$.
5. If the stride is at least $B$ bytes, every access touches a new block and every access misses.

> [!result] Result
> sequential miss rate $= e/B$, compared with 1 for a stride of a block or more

## Two-level AMAT

> [!given] Start
> L1 has hit time $h_1$ and miss rate $m_1$, L2 has hit time $h_2$ and local miss rate $m_2$, and memory takes $M$.

1. Every access pays $h_1$.
2. A fraction $m_1$ of accesses go on to L2 and pay $h_2$.
3. Of those, a fraction $m_2$ also pay $M$.
4. Add the expected costs: $h_1 + m_1 h_2 + m_1 m_2 M$.
5. Take out the common factor $m_1$.

> [!result] Result
> $AMAT = h_1 + m_1(h_2 + m_2 M)$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
