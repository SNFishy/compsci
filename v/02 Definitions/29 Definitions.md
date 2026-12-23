---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 29
page: "defs"
tags: ["oc/ch29", "oc/definitions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 29"]]})
```

> [!tabs]
> [[29 Source Notes|Source]] [[29 Simple Notes|Simple]] [[29 Derivations|Proofs]] [[29 Flashcards|Flashcards]] [[29 Practice Questions|Questions]] [[29 Exam Paper|Paper]] **Defs** [[29 Equations|Eqns]] [[28 Definitions|◀ 28]] [[30 Definitions|30 ▶]]

# 29 · Definitions

> [!hero] Chapter 29: Graph algorithms

> [!lede]
> Chapter 29: Graph algorithms

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Adjacency list
A graph representation that stores a list of neighbours for each vertex.

### Breadth-first search
A graph search that uses a queue to visit vertices in order of their number of edges from the source.

### Depth-first search
A graph search that follows each path as far as possible before backtracking.

### Back edge
An edge from a vertex to one of its ancestors that is still active in a depth-first search.

### DAG
A directed graph that has no cycles.

### Topological order
An ordering of the vertices of a directed graph in which every edge goes from an earlier vertex to a later one.

### Strongly connected component
A largest possible set of vertices in a directed graph in which every vertex can reach every other.

### Minimum spanning tree
A set of edges of least total weight that connects all the vertices of a graph without a cycle.

### Cut property
The rule that the strictly lightest edge crossing any division of the vertices into two groups is in every minimum spanning tree.

### Union-find
A data structure that keeps track of disjoint sets and can merge two sets or find which set an item is in.

### Relaxation
Lowering the known distance to a vertex when an edge gives a cheaper route to it.

### Negative cycle
A cycle whose edge weights add up to less than zero.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
