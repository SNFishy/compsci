---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 36
page: "derivations"
tags: ["oc/ch36", "oc/derivations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 36"]]})
```

> [!tabs]
> [[36 Source Notes|Source]] [[36 Simple Notes|Simple]] **Proofs** [[36 Flashcards|Flashcards]] [[36 Practice Questions|Questions]] [[36 Exam Paper|Paper]] [[36 Definitions|Defs]] [[36 Equations|Eqns]] [[35 Derivations|◀ 35]] [[37 Derivations|37 ▶]]

# 36 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 36, step by step. Practise putting the steps in order in [[Build the Proof]].

## Deriving the small-write rule for RAID 5

> [!given] Start
> a stripe has data blocks $D_1, \dots, D_n$ and parity $P = D_1 \oplus D_2 \oplus \dots \oplus D_n$. Block $D_1$ changes to $D_1'$.

1. The new parity must be $P' = D_1' \oplus D_2 \oplus \dots \oplus D_n$.
2. XOR the old parity with the old block: $P \oplus D_1 = D_2 \oplus \dots \oplus D_n$, because $D_1 \oplus D_1 = 0$.
3. Substitute this into the first line: $P' = D_1' \oplus (P \oplus D_1)$.
4. So only $P$ and $D_1$ need to be read, and only $P'$ and $D_1'$ need to be written.

> [!result] Result
> $P' = P \oplus D_1 \oplus D_1'$, costing two reads and two writes for any $n$

## Deriving write amplification

> [!given] Start
> garbage collection reclaims blocks of $b$ pages in which a fraction $u$ of the pages is live.

1. Reclaiming one block requires copying its $ub$ live pages elsewhere.
2. The erased block offers $b$ free pages, of which $ub$ are used by the copies.
3. That leaves $(1-u)b$ pages for new host data.
4. In total $b$ pages of flash are written for every $(1-u)b$ pages of host data.
5. Divide the two: $W = b / ((1-u)b)$.

> [!result] Result
> $W = \dfrac{1}{1-u}$

## Why an average rotational delay is half a revolution

> [!given] Start
> the time for one revolution is $r$, and the wanted sector is equally likely to be at any angle.

1. The wait $X$ is uniformly distributed between $0$ and $r$.
2. The expected value is $E[X] = \int_0^r x \cdot \frac{1}{r}\,dx$.
3. Evaluate the integral: $\frac{1}{r} \cdot \frac{r^2}{2} = \frac{r}{2}$.
4. At $R$ revolutions per minute, $r = 60/R$ seconds.

> [!result] Result
> the average delay is $30/R$ seconds

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
