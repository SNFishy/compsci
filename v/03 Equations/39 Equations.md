---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 39
page: "eqns"
tags: ["oc/ch39", "oc/equations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 39"]]})
```

> [!tabs]
> [[39 Source Notes|Source]] [[39 Simple Notes|Simple]] [[39 Derivations|Proofs]] [[39 Flashcards|Flashcards]] [[39 Practice Questions|Questions]] [[39 Exam Paper|Paper]] [[39 Definitions|Defs]] **Eqns** [[38 Equations|◀ 38]] [[40 Equations|40 ▶]]

# 39 · Equations

> [!hero] Chapter 39: Network flow and matching

> [!lede]
> Chapter 39: Network flow and matching

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Max-flow min-cut theorem
$$ \max_f \lvert f \rvert = \min_{(S,T)} c(S,T) $$
where $\lvert f \rvert$ = value of the flow, $c(S,T)$ = total capacity of edges from $S$ to $T$
Use for proving that a flow is maximum: show a cut of equal capacity.

### Residual capacity
$$ c_f(u,v) = c(u,v) - f(u,v), \qquad c_f(v,u) = f(u,v) $$
where $c_f$ = residual capacity, $c$ = capacity, $f$ = current flow
Use for building the residual graph when no edge has an opposite partner in the original graph.

### Running times
$$ T_{FF} = O(E \lvert f^* \rvert), \qquad T_{EK} = O(V E^2) $$
where $T_{FF}$ = Ford-Fulkerson with integer capacities, $T_{EK}$ = Edmonds-Karp, $f^*$ = a maximum flow
Use for choosing a method: the first bound is good only when the flow value is small.

### Hall's condition
$$ \lvert N(X) \rvert \ge \lvert X \rvert \quad \text{for every } X \subseteq L $$
where $N(X)$ = the set of neighbours of $X$, $L$ = the left side of the bipartite graph
Use for deciding whether every vertex on the left can be matched.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
