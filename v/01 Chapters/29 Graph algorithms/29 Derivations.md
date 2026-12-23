---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 29
page: "derivations"
tags: ["oc/ch29", "oc/derivations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 29"]]})
```

> [!tabs]
> [[29 Source Notes|Source]] [[29 Simple Notes|Simple]] **Proofs** [[29 Flashcards|Flashcards]] [[29 Practice Questions|Questions]] [[29 Exam Paper|Paper]] [[29 Definitions|Defs]] [[29 Equations|Eqns]] [[28 Derivations|◀ 28]] [[30 Derivations|30 ▶]]

# 29 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 29, step by step. Practise putting the steps in order in [[Build the Proof]].

## Correctness of the cut property

> [!given] Start
> a connected graph, a division of its vertices into two groups $S$ and $V\setminus S$, and an edge $e$ that is strictly lightest among those crossing

1. Suppose that some minimum spanning tree $T$ does not contain $e$.
2. Adding $e$ to $T$ creates exactly one cycle.
3. The cycle crosses from $S$ to the other side along $e$, so it must cross back along another edge $f$ of $T$.
4. Removing $f$ breaks the cycle, so $T' = T + e - f$ is again a spanning tree.
5. Since $e$ is strictly lighter than $f$, $T'$ has a smaller total weight than $T$.
6. This contradicts the claim that $T$ is minimum.

> [!result] Result
> every minimum spanning tree contains $e$

## Bellman-Ford is correct after $V-1$ rounds

> [!given] Start
> a graph with no reachable negative cycle, $d[s]=0$ and all other $d[v]=\infty$

1. Claim: after round $i$, $d[v]$ is no more than the weight of any path from $s$ to $v$ with at most $i$ edges.
2. For $i=0$ the only such path is from $s$ to itself, and $d[s]=0$.
3. Take a path to $v$ with at most $i$ edges whose last edge is $u\to v$.
4. By the assumption for $i-1$, $d[u]$ is at most the weight of the part up to $u$ before round $i$ starts.
5. Round $i$ relaxes $u\to v$, so afterwards $d[v] \le d[u]+w(u,v)$, which is at most the weight of the whole path.
6. Some shortest path has no repeated vertex, so it has at most $V-1$ edges.
7. Also $d[v]$ is always the weight of a real route, so it is never too small.

> [!result] Result
> after $V-1$ rounds $d[v]$ is the true shortest distance

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
