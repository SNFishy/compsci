---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 46
page: "derivations"
tags: ["oc/ch46", "oc/derivations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 46"]]})
```

> [!tabs]
> [[46 Source Notes|Source]] [[46 Simple Notes|Simple]] **Proofs** [[46 Flashcards|Flashcards]] [[46 Practice Questions|Questions]] [[46 Exam Paper|Paper]] [[46 Definitions|Defs]] [[46 Equations|Eqns]] [[45 Derivations|◀ 45]]

# 46 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 46, step by step. Practise putting the steps in order in [[Build the Proof]].

## Quorums overlap

> [!given] Start
> $N$ copies, a write set $A$ with $\lvert A \rvert = W$, and a read set $B$ with $\lvert B \rvert = R$.

1. Suppose that $A$ and $B$ have no copy in common.
2. Then together they contain $R + W$ different copies.
3. There are only $N$ copies, so $R + W \le N$.
4. This contradicts the condition $R + W > N$.
5. More exactly, $\lvert A \cap B \rvert \ge R + W - N$.

> [!result] Result
> every read set shares at least $R + W - N \ge 1$ copy with every write set

## Two Byzantine quorums share an honest server

> [!given] Start
> $N = 3f + 1$ servers, of which at most $f$ are faulty, and quorums of $2f + 1$.

1. A quorum can always be reached, because at least $N - f = 2f + 1$ servers are honest.
2. Two quorums overlap in at least $2(2f+1) - (3f+1)$ servers.
3. Simplify: $4f + 2 - 3f - 1 = f + 1$.
4. At most $f$ of these are faulty, so at least one is honest.
5. An honest server never supports two conflicting decisions.

> [!result] Result
> two conflicting decisions cannot both be approved

## Why CAP holds

> [!given] Start
> two groups of machines $G_1$ and $G_2$ cannot communicate, and a variable has the value $v_0$ in both.

1. A client writes $v_1$ at $G_1$. Availability requires $G_1$ to answer, so the write completes.
2. Later another client reads at $G_2$. Availability requires $G_2$ to answer.
3. No message has crossed the partition, so $G_2$ is in the same state as if the write had never happened.
4. $G_2$ must therefore answer $v_0$.
5. The read began after the write had finished, so linearisability requires the answer $v_1$.

> [!result] Result
> a contradiction, so no system can be both available and linearisable during a partition

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
