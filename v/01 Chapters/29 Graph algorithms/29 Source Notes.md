---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 29
page: "source"
tags: ["oc/ch29", "oc/source"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 29"]]})
```

> [!tabs]
> **Source** [[29 Simple Notes|Simple]] [[29 Derivations|Proofs]] [[29 Flashcards|Flashcards]] [[29 Practice Questions|Questions]] [[29 Exam Paper|Paper]] [[29 Definitions|Defs]] [[29 Equations|Eqns]] [[28 Source Notes|◀ 28]] [[30 Source Notes|30 ▶]]

# 29 · Graph algorithms

> [!lede]
> The full notes for chapter 29, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 29 · Source Notes
> Written for this site from read alongside *Algorithms* (Erickson) and *Mathematics for Computer Science* (Lehman, Leighton, Meyer), with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 29, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 29})
```

## Contents
[[#29.1 Representing graphs and breadth-first search|29.1]] · [[#29.2 Depth-first search and edge types|29.2]] · [[#29.3 Topological order and strongly connected components|29.3]] · [[#29.4 Minimum spanning trees|29.4]] · [[#29.5 Shortest paths from one source|29.5]] · [[#29.6 All-pairs shortest paths|29.6]]

## 29.1 Representing graphs and breadth-first search

> [!sec]- Read 29.1
> A graph $G=(V,E)$ has $V$ vertices and $E$ edges (we use the same letters for the sets and their sizes). An **adjacency list** stores the neighbours of each vertex and uses $\Theta(V+E)$ space. An **adjacency matrix** uses $\Theta(V^2)$ space but tests for an edge in $O(1)$. Most real graphs are sparse, so lists are the usual choice.
>
> **Breadth-first search** (BFS) explores a graph in layers from a source $s$. It keeps a queue of vertices that have been discovered but not yet expanded.
>
> ```python
> from collections import deque
>
> def bfs(g, s):
>     dist, parent, q = {s: 0}, {s: None}, deque([s])
>     while q:
>         u = q.popleft()
>         for v in g[u]:
>             if v not in dist:
>                 dist[v], parent[v] = dist[u] + 1, u
>                 q.append(v)
>     return dist, parent
>
> g = {"A": "BC", "B": "AD", "C": "AD", "D": "BCE", "E": "D"}
> print(bfs(g, "A")[0])     # {'A': 0, 'B': 1, 'C': 1, 'D': 2, 'E': 3}
> ```
>
> Each vertex enters the queue at most once and each adjacency list is scanned once, so the time is $O(V+E)$.
>
> BFS finds a path with the fewest edges to every vertex it reaches. The key invariant is that the distances in the queue never decrease from front to back, and that the front and back differ by at most 1. So all vertices at distance $k$ are expanded before any at distance $k+1$, and a vertex at distance $k+1$ is discovered while some vertex at distance $k$ is expanded. Following the parent links back from a vertex gives a shortest path. BFS ignores edge weights, so it solves the unweighted problem only.


## 29.2 Depth-first search and edge types

> [!sec]- Read 29.2
> **Depth-first search** (DFS) follows one path as far as it can and then backtracks. It can be written with recursion or an explicit stack, and it also takes $O(V+E)$ time. If we record a **discovery time** and a **finish time** for each vertex, the intervals are always nested or disjoint, like brackets.
>
> In a directed graph, DFS sorts the edges $u\to v$ into four types:
>
> - a tree edge leads to a new vertex;
> - a **back edge** leads to an ancestor that is not finished yet;
> - a forward edge leads to a descendant that was already visited;
> - a cross edge leads to a finished vertex that is not a descendant.
>
> A directed graph has a cycle if and only if DFS finds a back edge. A back edge plainly closes a cycle. In the other direction, take a cycle and let $v$ be the first of its vertices to be discovered. The rest of the cycle can be reached from $v$ while $v$ is active, so the vertex $u$ before $v$ on the cycle becomes a descendant of $v$, and the edge $u\to v$ is a back edge.
>
> ```python
> def dfs_all(g):
>     colour, finish, cycle = dict.fromkeys(g, "white"), [], []
>     def visit(u):
>         colour[u] = "grey"                       # active
>         for v in g[u]:
>             if colour[v] == "white": visit(v)
>             elif colour[v] == "grey": cycle.append((u, v))
>         colour[u] = "black"; finish.append(u)    # finished
>     for u in g:
>         if colour[u] == "white": visit(u)
>     return finish, cycle
>
> print(dfs_all({1: [2, 3], 2: [4], 3: [4], 4: []}))    # ([4, 2, 3, 1], [])
> print(dfs_all({1: [2], 2: [3], 3: [1]}))              # ([3, 2, 1], [(3, 1)])
> ```


## 29.3 Topological order and strongly connected components

> [!sec]- Read 29.3
> A directed graph with no cycles is a **DAG** (directed acyclic graph). A **topological order** lists its vertices so that every edge goes from left to right. It answers questions such as "in which order can these tasks be done?".
>
> The reverse of the DFS finish order is a topological order. For an edge $u\to v$ in a DAG, $v$ always finishes before $u$: either $v$ is visited from inside $u$'s call, or it has already finished. ($v$ cannot be active, because that would be a back edge.) A second method, **Kahn's algorithm**, repeatedly removes a vertex with in-degree 0. If vertices remain but none has in-degree 0, the graph has a cycle. Both take $O(V+E)$ time.
>
> Two vertices of a directed graph are **strongly connected** if each can reach the other. This splits the vertices into **strongly connected components** (SCCs). If each component is shrunk to a point, the result is always a DAG.
>
> Kosaraju's algorithm finds the SCCs in $O(V+E)$ time:
>
> 1. Run DFS on $G$ and record the finish order.
> 2. Reverse every edge to get $G^R$, which has the same SCCs.
> 3. Run DFS on $G^R$, starting new trees from vertices in decreasing order of finish time. Each tree is one SCC.
>
> The vertex that finishes last lies in a component that no other component leads into. After reversal, that component has no edges leading out to others, so the search is trapped inside it and finds exactly that component. The same argument then applies to the vertices that are left.


## 29.4 Minimum spanning trees

> [!sec]- Read 29.4
> In a connected, undirected, weighted graph, a **spanning tree** is a set of $V-1$ edges that joins all the vertices without a cycle. A **minimum spanning tree** (MST) has the smallest total weight.
>
> The **cut property** justifies the greedy algorithms. Divide the vertices into two non-empty groups. If one edge is strictly the lightest of those that cross between the groups, it belongs to every MST. To see this, suppose that a spanning tree $T$ leaves out this edge $e$. Adding $e$ to $T$ makes a cycle, which must cross back by some other edge $f$. Swapping $f$ for $e$ gives a spanning tree that is lighter, so $T$ was not minimum.
>
> **Kruskal's algorithm** goes through the edges from lightest to heaviest and keeps each edge that joins two different components. A **union-find** structure tracks the components. Sorting dominates, so the time is $O(E\log E)$, the same as $O(E\log V)$.
>
> **Prim's algorithm** grows one tree from any start vertex. At each step it adds the lightest edge from the tree to a new vertex. With a binary heap this takes $O(E\log V)$ time. With a simple array it takes $O(V^2)$, which is better for dense graphs.
>
> ```python
> def kruskal(n, edges):                   # vertices 0 to n - 1
>     root = list(range(n))
>     def find(x):
>         while root[x] != x:
>             root[x] = root[root[x]]      # path halving
>             x = root[x]
>         return x
>     tree = []
>     for w, u, v in sorted(edges):
>         a, b = find(u), find(v)
>         if a != b:
>             root[a] = b
>             tree.append((u, v, w))
>     return tree
>
> print(kruskal(4, [(4, 0, 1), (1, 1, 2), (3, 0, 2), (7, 2, 3), (5, 1, 3)]))
> # [(1, 2, 1), (0, 2, 3), (1, 3, 5)]
> ```


## 29.5 Shortest paths from one source

> [!sec]- Read 29.5
> All the algorithms here keep an upper bound $d[v]$ on the distance from the source, and improve it by **relaxation**: if $d[u] + w(u,v) < d[v]$, set $d[v]$ to $d[u]+w(u,v)$.
>
> **Dijkstra's algorithm** (chapter 14) relaxes the edges out of the closest unfinished vertex. It takes $O((V+E)\log V)$ time with a binary heap, but it is correct only when no edge weight is negative. With a negative edge, a vertex could be finished too early.
>
> The **Bellman-Ford algorithm** allows negative edges. It relaxes every edge, $V-1$ times over. After round $i$, $d[v]$ is at most the length of the shortest path to $v$ that uses at most $i$ edges. A shortest path with no cycle has at most $V-1$ edges, so $V-1$ rounds are enough. The time is $O(VE)$.
>
> A **negative cycle** is a cycle with a negative total weight. If one can be reached, going round it again always lowers the cost, so some shortest paths do not exist. Bellman-Ford detects this with one extra round: if any $d[v]$ still improves, there is a reachable negative cycle.
>
> > [!example] Bellman-Ford in action
> > The edges, in the order they are relaxed, are $s\to a$ (4), $s\to b$ (3), $a\to c$ (2) and $b\to a$ ($-2$).
> > Start: $d[s]=0$ and the rest are $\infty$.
> > Round 1: $a=4$, $b=3$, $c=6$, then $b\to a$ gives $a=1$.
> > Round 2: $a\to c$ gives $c=3$. Nothing else changes.
> > Round 3: no change, so the answers are $a=1$, $b=3$, $c=3$.
> > Dijkstra would also relax $b\to a$ in time here, but in general it can finish a vertex before a negative edge improves it.
>
> In a DAG, relaxing edges in topological order gives all the shortest paths in only $O(V+E)$ time, even with negative weights.


## 29.6 All-pairs shortest paths

> [!sec]- Read 29.6
> To find the distance between every pair of vertices, we could run Dijkstra from each vertex. The **Floyd-Warshall algorithm** is much shorter to write and allows negative edges.
>
> Number the vertices $1$ to $n$. Let $D_k[i][j]$ be the length of the shortest path from $i$ to $j$ whose intermediate vertices all come from $\{1,\dots,k\}$. Such a path either avoids vertex $k$, or goes through it once, so
> $$D_k[i][j] = \min\big(D_{k-1}[i][j],\; D_{k-1}[i][k] + D_{k-1}[k][j]\big).$$
>
> $D_0$ is the weight matrix, with 0 on the diagonal and $\infty$ where there is no edge. One matrix can be updated in place, because row $k$ and column $k$ do not change in round $k$ (if there is no negative cycle). The loop over $k$ must be the outermost one.
>
> ```python
> INF = float("inf")
> d = [[0, 3, INF, 7],
>      [8, 0, 2, INF],
>      [5, INF, 0, 1],
>      [2, INF, INF, 0]]
> n = len(d)
> for k in range(n):
>     for i in range(n):
>         for j in range(n):
>             d[i][j] = min(d[i][j], d[i][k] + d[k][j])
> print(d)    # [[0, 3, 5, 6], [5, 0, 2, 3], [3, 6, 0, 1], [2, 5, 7, 0]]
> ```
>
> The time is $\Theta(V^3)$ and the space is $\Theta(V^2)$. A negative number on the diagonal at the end shows a negative cycle.
>
> > [!example] Choosing an algorithm
> > Fewest train changes: BFS, because each step costs the same.
> > Road distances from one depot: Dijkstra, because distances are never negative.
> > Exchange rates turned into costs that may be negative: Bellman-Ford.
> > Distances between all pairs of 300 cities: Floyd-Warshall, with $300^3 = 27$ million simple steps.
> > The order for installing software packages: topological sort.

## Key Terms

[[29 Definitions#Adjacency list|adjacency list]], [[29 Definitions#Breadth-first search|breadth-first search]], [[29 Definitions#Depth-first search|depth-first search]], [[29 Definitions#Back edge|back edge]], [[29 Definitions#DAG|DAG]], [[29 Definitions#Topological order|topological order]], [[29 Definitions#Strongly connected component|strongly connected component]], [[29 Definitions#Minimum spanning tree|minimum spanning tree]], [[29 Definitions#Cut property|cut property]], [[29 Definitions#Union-find|union-find]], [[29 Definitions#Relaxation|relaxation]], [[29 Definitions#Negative cycle|negative cycle]]

## Summary

Searching a graph in a careful order reveals its layers, cycles and components, and relaxing edges finds cheapest paths.

---
Worked problems are in [[29 Practice Questions]] and the chapter paper is [[29 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 29})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 29, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
