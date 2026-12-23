---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 23
page: "derivations"
tags: ["oc/ch23", "oc/derivations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 23"]]})
```

> [!tabs]
> [[23 Source Notes|Source]] [[23 Simple Notes|Simple]] **Proofs** [[23 Flashcards|Flashcards]] [[23 Practice Questions|Questions]] [[23 Exam Paper|Paper]] [[23 Definitions|Defs]] [[23 Equations|Eqns]] [[22 Derivations|◀ 22]] [[24 Derivations|24 ▶]]

# 23 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 23, step by step. Practise putting the steps in order in [[Build the Proof]].

## Potential method for a doubling array

> [!given] Start
> size $s$, capacity $C$, $\Phi = 2s - C$ measured after each append, for an array that is always at least half full (with $\Phi = 0$ for the empty array)

1. Since $s \ge C/2$, $\Phi \ge 0$ at all times.
2. An append with free space costs $c = 1$. $s$ rises by 1, so $\Phi$ rises by 2.
3. Its amortised cost is $1 + 2 = 3$.
4. An append when $s = C$ copies $s$ items and writes one: $c = s + 1$. Before it, $\Phi = 2s - s = s$.
5. After it the size is $s + 1$ and the capacity $2s$, so $\Phi = 2(s+1) - 2s = 2$.
6. Its amortised cost is $(s + 1) + 2 - s = 3$.

> [!result] Result
> every append has amortised cost at most 3, so n appends cost at most $3n$

## Probes for an unsuccessful search in open addressing

> [!given] Start
> $n$ keys in $m$ slots, $\alpha = n/m < 1$, and every probe order is equally likely

1. The first probe is always made.
2. A second probe is made only if the first slot is full, which has probability $n/m = \alpha$.
3. Given that, the next slot is full with probability $\frac{n-1}{m-1} \le \alpha$, and so on.
4. So the probability that at least $i$ probes are made is at most $\alpha^{i-1}$.
5. The expected number of probes is $\sum_{i \ge 1} \Pr(\text{at least } i \text{ probes}) \le \sum_{i \ge 1} \alpha^{i-1}$.

> [!result] Result
> the expected number is at most $\frac{1}{1-\alpha}$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
