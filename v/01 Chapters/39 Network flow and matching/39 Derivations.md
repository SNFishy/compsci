---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 39
page: "derivations"
tags: ["oc/ch39", "oc/derivations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 39"]]})
```

> [!tabs]
> [[39 Source Notes|Source]] [[39 Simple Notes|Simple]] **Proofs** [[39 Flashcards|Flashcards]] [[39 Practice Questions|Questions]] [[39 Exam Paper|Paper]] [[39 Definitions|Defs]] [[39 Equations|Eqns]] [[38 Derivations|◀ 38]] [[40 Derivations|40 ▶]]

# 39 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 39, step by step. Practise putting the steps in order in [[Build the Proof]].

## No flow exceeds a cut

> [!given] Start
> a flow $f$ and a cut $(S,T)$ with $s \in S$ and $t \in T$.

1. The value $\lvert f \rvert$ is the net flow out of $s$.
2. Every other vertex in $S$ has zero net flow out, by conservation, so $\lvert f \rvert$ is the sum of net flow out over all of $S$.
3. Edges with both ends inside $S$ cancel in the sum, leaving $\lvert f \rvert = f(S,T) - f(T,S)$.
4. Flows are not negative, so $f(T,S) \ge 0$.
5. Each edge obeys its capacity, so $f(S,T) \le c(S,T)$.

> [!result] Result
> $\lvert f \rvert \le c(S,T)$ for every flow and every cut

## No augmenting path means a matching cut

> [!given] Start
> $f$ is a flow whose residual graph $G_f$ has no path from $s$ to $t$.

1. Let $S$ be the vertices reachable from $s$ in $G_f$ and let $T$ be the rest, so $t \in T$.
2. Take an edge $(u,v)$ with $u \in S$, $v \in T$. If it had room, $v$ would be reachable, so $f(u,v) = c(u,v)$.
3. Take an edge $(v,u)$ with $v \in T$, $u \in S$. If it carried flow, the backward edge would make $v$ reachable, so $f(v,u) = 0$.
4. Therefore $f(S,T) - f(T,S) = c(S,T) - 0$.

> [!result] Result
> $\lvert f \rvert = c(S,T)$, so $f$ is maximum and $(S,T)$ is minimum

## Edmonds-Karp on the running example

> [!given] Start
> capacities are $s \to a$ 10, $s \to b$ 8, $a \to b$ 3, $a \to t$ 6, $b \to t$ 12, searching neighbours in alphabetical order.

1. The first BFS finds $s \to a \to t$ with bottleneck 6. Flow is 6.
2. The edge $a \to t$ is full. The next path is $s \to b \to t$ with bottleneck 8. Flow is 14.
3. The edge $s \to b$ is full. The next path is $s \to a \to b \to t$ with residuals 4, 3, 4 and bottleneck 3. Flow is 17.
4. From $s$ only $a$ is reachable, and its other edges are full, so there is no augmenting path.

> [!result] Result
> the maximum flow is 17, with minimum cut $S = \{s, a\}$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
