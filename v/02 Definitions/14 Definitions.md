---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 14
page: "defs"
tags: ["oc/ch14", "oc/definitions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 14"]]})
```

> [!tabs]
> [[14 Source Notes|Source]] [[14 Simple Notes|Simple]] [[14 Derivations|Proofs]] [[14 Flashcards|Flashcards]] [[14 Practice Questions|Questions]] [[14 Exam Paper|Paper]] **Defs** [[14 Equations|Eqns]] [[13 Definitions|◀ 13]] [[15 Definitions|15 ▶]]

# 14 · Definitions

> [!hero] Chapter 14: Trees, graphs and pathfinding

> [!lede]
> Chapter 14: Trees, graphs and pathfinding

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Graph
A set of vertices joined by edges, used to model things that are connected.

### Weighted graph
A graph in which every edge has a number such as a distance, time or cost.

### Directed graph
A graph in which each edge can be followed in one direction only.

### Adjacency matrix
A two-dimensional table that shows, for every pair of vertices, whether they are joined or the weight of the edge.

### Adjacency list
A way to store a graph where each vertex has a list of its neighbours.

### Tree
A connected, undirected graph with no cycles.

### Binary search tree
A binary tree where values in the left subtree are smaller than the node and values in the right subtree are larger.

### Leaf node
A node in a tree that has no children.

### Depth-first search
A traversal that goes as far as possible along one path before backtracking, using a stack or recursion.

### Breadth-first search
A traversal that visits all vertices one step away, then two steps away, and so on, using a queue.

### Dijkstra's algorithm
An algorithm that finds the shortest distance from one vertex to all others when no weight is negative.

### A* search
A shortest path algorithm that chooses the vertex with the lowest cost so far plus estimated cost to the goal.

### Admissible heuristic
An estimate of the remaining cost that is never larger than the true cost.

### Priority queue
A queue in which the item with the highest priority, such as the smallest distance, is removed first.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
