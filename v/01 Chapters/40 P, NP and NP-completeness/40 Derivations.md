---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 40
page: "derivations"
tags: ["oc/ch40", "oc/derivations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 40"]]})
```

> [!tabs]
> [[40 Source Notes|Source]] [[40 Simple Notes|Simple]] **Proofs** [[40 Flashcards|Flashcards]] [[40 Practice Questions|Questions]] [[40 Exam Paper|Paper]] [[40 Definitions|Defs]] [[40 Equations|Eqns]] [[39 Derivations|◀ 39]] [[41 Derivations|41 ▶]]

# 40 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 40, step by step. Practise putting the steps in order in [[Build the Proof]].

## Independent set and vertex cover are complements

> [!given] Start
> a graph $G = (V, E)$ and a set $S \subseteq V$.

1. Suppose $S$ is independent. Take any edge $(u,v)$.
2. The ends $u$ and $v$ are not both in $S$, so at least one is in $V \setminus S$.
3. This holds for every edge, so $V \setminus S$ is a vertex cover.
4. Now suppose $V \setminus S$ is a vertex cover, and take $u, v \in S$.
5. If $(u,v)$ were an edge, neither end would be in the cover, which is a contradiction.
6. So no two vertices of $S$ are joined, and $S$ is independent.

> [!result] Result
> $G$ has an independent set of size $k$ exactly when it has a vertex cover of size $\lvert V \rvert - k$

## 3-SAT reduces to independent set

> [!given] Start
> a formula $\varphi$ with $m$ clauses, and the triangle graph $G$ with an edge between opposite literals.

1. Suppose $\varphi$ is satisfied by an assignment. Choose one true literal in each clause.
2. The chosen vertices lie in different triangles, so no triangle edge joins them.
3. Two opposite literals cannot both be true, so no other edge joins them. The set is independent with size $m$.
4. Conversely, let $S$ be an independent set of size $m$. It has at most one vertex per triangle, so exactly one in each.
5. $S$ contains no opposite pair, so we can set all of its literals true, and give other variables any value.
6. Every clause then has a true literal.

> [!result] Result
> $\varphi$ is satisfiable exactly when $G$ has an independent set of size $m$

## Splitting a long clause

> [!given] Start
> the clause $(a \lor b \lor c \lor d \lor e)$ with 5 literals must become clauses of 3.

1. Introduce new variables $y_1$ and $y_2$.
2. Write $(a \lor b \lor y_1) \land (\lnot y_1 \lor c \lor y_2) \land (\lnot y_2 \lor d \lor e)$.
3. If one original literal is true, set each $y$ before it to true and each $y$ after it to false. All three clauses hold.
4. If all original literals are false, the first clause forces $y_1$ true, the second forces $y_2$ true, and the third then fails.

> [!result] Result
> the new clauses can be satisfied exactly when the original clause can, using $k-2 = 3$ clauses and $k-3 = 2$ new variables

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
