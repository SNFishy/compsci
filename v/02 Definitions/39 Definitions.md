---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 39
page: "defs"
tags: ["oc/ch39", "oc/definitions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 39"]]})
```

> [!tabs]
> [[39 Source Notes|Source]] [[39 Simple Notes|Simple]] [[39 Derivations|Proofs]] [[39 Flashcards|Flashcards]] [[39 Practice Questions|Questions]] [[39 Exam Paper|Paper]] **Defs** [[39 Equations|Eqns]] [[38 Definitions|◀ 38]] [[40 Definitions|40 ▶]]

# 39 · Definitions

> [!hero] Chapter 39: Network flow and matching

> [!lede]
> Chapter 39: Network flow and matching

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Flow network
A directed graph with edge capacities, a source and a sink.

### Capacity
The largest flow that an edge may carry.

### Flow conservation
The rule that flow in equals flow out at every vertex except the source and sink.

### Value of a flow
The net flow leaving the source.

### Residual graph
The graph of remaining room on edges, together with backward edges for flow that can be undone.

### Augmenting path
A path from source to sink in the residual graph.

### Bottleneck
The smallest residual capacity on an augmenting path.

### Cut
A division of the vertices into two sets, one with the source and one with the sink.

### Edmonds-Karp
Ford-Fulkerson with each augmenting path chosen by breadth-first search.

### Bipartite graph
A graph whose vertices split into two sets with every edge joining one set to the other.

### Matching
A set of edges in which no two share a vertex.

### Integrality theorem
With integer capacities, some maximum flow has an integer on every edge.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
