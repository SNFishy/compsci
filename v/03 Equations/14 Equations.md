---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 14
page: "eqns"
tags: ["oc/ch14", "oc/equations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 14"]]})
```

> [!tabs]
> [[14 Source Notes|Source]] [[14 Simple Notes|Simple]] [[14 Derivations|Proofs]] [[14 Flashcards|Flashcards]] [[14 Practice Questions|Questions]] [[14 Exam Paper|Paper]] [[14 Definitions|Defs]] **Eqns** [[13 Equations|◀ 13]] [[15 Equations|15 ▶]]

# 14 · Equations

> [!hero] Chapter 14: Trees, graphs and pathfinding

> [!lede]
> Chapter 14: Trees, graphs and pathfinding

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Edges in a tree
$$ E = V - 1 $$
where $E$ = number of edges, $V$ = number of vertices
Use when checking whether a connected graph is a tree.

### Relaxing an edge in Dijkstra's algorithm
$$ d(v) = \min\big(d(v),\ d(u) + w(u,v)\big) $$
where $d(v)$ = best known distance to vertex v, $d(u)$ = final distance to the current vertex u, $w(u,v)$ = weight of the edge from u to v
Use when visiting vertex u, once for each neighbour v that has not been visited.

### A* evaluation function
$$ f(n) = g(n) + h(n) $$
where $f(n)$ = estimated total cost of a path through n, $g(n)$ = actual cost from the start to n, $h(n)$ = estimated cost from n to the goal
Use when choosing the next vertex to expand: take the smallest f.

### Edges in a complete undirected graph
$$ E_{\max} = \frac{V(V-1)}{2} $$
where $E_{\max}$ = the most edges possible, $V$ = number of vertices
Use when comparing an adjacency list with a matrix for a dense graph.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
