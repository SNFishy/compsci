---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 29
page: "eqns"
tags: ["oc/ch29", "oc/equations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 29"]]})
```

> [!tabs]
> [[29 Source Notes|Source]] [[29 Simple Notes|Simple]] [[29 Derivations|Proofs]] [[29 Flashcards|Flashcards]] [[29 Practice Questions|Questions]] [[29 Exam Paper|Paper]] [[29 Definitions|Defs]] **Eqns** [[28 Equations|◀ 28]] [[30 Equations|30 ▶]]

# 29 · Equations

> [!hero] Chapter 29: Graph algorithms

> [!lede]
> Chapter 29: Graph algorithms

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Cost of graph search
$$ T = O(V+E) $$
where $V$ = number of vertices, $E$ = number of edges
Use for BFS, DFS, topological sort and strongly connected components with adjacency lists.

### Relaxation
$$ d[v] \leftarrow \min\big(d[v],\; d[u]+w(u,v)\big) $$
where $d[v]$ = best known distance to $v$, $w(u,v)$ = weight of the edge from $u$ to $v$
Use in Dijkstra and Bellman-Ford each time an edge is examined.

### Bellman-Ford running time
$$ T = O(VE) $$
where $V$ = number of vertices, $E$ = number of edges
Use for single-source shortest paths when some weights are negative: $V-1$ rounds that each relax $E$ edges.

### Floyd-Warshall recurrence
$$ D_k[i][j] = \min\big(D_{k-1}[i][j],\; D_{k-1}[i][k]+D_{k-1}[k][j]\big) $$
where $D_k[i][j]$ = shortest distance from $i$ to $j$ using only vertices $1$ to $k$ in between
Use for all-pairs shortest paths in $\Theta(V^3)$ time.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
