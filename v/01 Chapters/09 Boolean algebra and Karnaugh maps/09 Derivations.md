---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 9
page: "derivations"
tags: ["oc/ch09", "oc/derivations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 9"]]})
```

> [!tabs]
> [[09 Source Notes|Source]] [[09 Simple Notes|Simple]] **Proofs** [[09 Flashcards|Flashcards]] [[09 Practice Questions|Questions]] [[09 Exam Paper|Paper]] [[09 Definitions|Defs]] [[09 Equations|Eqns]] [[08 Derivations|◀ 8]] [[10 Derivations|10 ▶]]

# 9 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 9, step by step. Practise putting the steps in order in [[Build the Proof]].

## Proving a De Morgan law from the other laws

> [!given] Start
> To prove $\overline{A + B} = \overline{A} \cdot \overline{B}$, show that $\overline{A}\,\overline{B}$ behaves as the complement of $A + B$.

1. The complement $X$ of $A + B$ is the only value with $(A + B) + X = 1$ and $(A + B) \cdot X = 0$.
2. Try $X = \overline{A}\,\overline{B}$. First: $A + B + \overline{A}\,\overline{B} = A + (B + \overline{A})(B + \overline{B})$.
3. This is $A + B + \overline{A} = 1 + B = 1$, so the first condition holds.
4. Second: $(A + B)\overline{A}\,\overline{B} = A\overline{A}\,\overline{B} + \overline{A}B\overline{B}$.
5. This is $0 + 0 = 0$, so the second condition holds.

> [!result] Result
> $\overline{A}\,\overline{B}$ is the complement of $A + B$, which proves the law. The other law follows by duality.

## Simplifying the majority function

> [!given] Start
> $Q = \overline{A}BC + A\overline{B}C + AB\overline{C} + ABC$

1. Because $ABC = ABC + ABC + ABC$, write the last term three times.
2. Pair it with the first term: $\overline{A}BC + ABC = BC(\overline{A} + A) = BC$.
3. Pair it with the second term: $A\overline{B}C + ABC = AC(\overline{B} + B) = AC$.
4. Pair it with the third term: $AB\overline{C} + ABC = AB(\overline{C} + C) = AB$.
5. Join the three results with OR.

> [!result] Result
> $Q = AB + BC + AC$

## Reading a Karnaugh map with a wrapped group

> [!given] Start
> $F$ is 1 for ABC = 000, 010, 100, 110 and 101, with A down the side and BC along the top.

1. Row A = 0 is 1, 0, 0, 1 in the order BC = 00, 01, 11, 10.
2. Row A = 1 is 1, 1, 0, 1.
3. Columns 00 and 10 are neighbours when the map wraps round, so their four 1s form one group.
4. In that group A and B change and C is always 0, so the term is $\overline{C}$.
5. The 1 at 101 pairs with 100. There A = 1 and B = 0, so the term is $A\overline{B}$.

> [!result] Result
> $F = \overline{C} + A\overline{B}$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
