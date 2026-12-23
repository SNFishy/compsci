---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 14
page: "source"
tags: ["oc/ch14", "oc/source"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 14"]]})
```

> [!tabs]
> **Source** [[14 Simple Notes|Simple]] [[14 Derivations|Proofs]] [[14 Flashcards|Flashcards]] [[14 Practice Questions|Questions]] [[14 Exam Paper|Paper]] [[14 Definitions|Defs]] [[14 Equations|Eqns]] [[13 Source Notes|◀ 13]] [[15 Source Notes|15 ▶]]

# 14 · Trees, graphs and pathfinding

> [!lede]
> The full notes for chapter 14, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 14 · Source Notes
> Written for this site from the AQA and OCR A-level Computer Science specifications; read alongside *Open Data Structures* (Morin) and Isaac Computer Science, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 14, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 14})
```

## Contents
[[#14.1 Graphs and how to store them|14.1]] · [[#14.2 Trees|14.2]] · [[#14.3 Traversing a tree|14.3]] · [[#14.4 Depth-first and breadth-first traversal of a graph|14.4]] · [[#14.5 Dijkstra's shortest path algorithm|14.5]] · [[#14.6 The A* algorithm|14.6]]

## 14.1 Graphs and how to store them

> [!sec]- Read 14.1
> A **graph** is a set of vertices (nodes) joined by edges (arcs). In a **weighted graph** each edge has a number, such as a distance, a time or a cost. In a **directed graph** each edge can be followed in one direction only. Road maps, networks and links between web pages can all be modelled this way.
>
> There are two standard ways to store a graph. An **adjacency matrix** is a two-dimensional table where row $i$, column $j$ shows whether there is an edge from $i$ to $j$, or its weight. An **adjacency list** stores, for each vertex, a list of its neighbours.
>
> ```python
> graph = {"A": {"B": 4, "C": 1}, "B": {"A": 4, "C": 2, "D": 5},
>          "C": {"A": 1, "B": 2, "D": 8}, "D": {"B": 5, "C": 8}}
> names = sorted(graph)
> for u in names:
>     print(u, [graph[u].get(v, 0) for v in names])
> # A [0, 4, 1, 0]
> # B [4, 0, 2, 5]
> # C [1, 2, 0, 8]
> # D [0, 5, 8, 0]
> ```
>
> | | Adjacency matrix | Adjacency list |
> |---|---|---|
> | Memory | $n^2$ entries for $n$ vertices | grows with vertices plus edges |
> | Is there an edge from u to v? | immediate | search u's list |
> | Best for | dense graphs (many edges) | sparse graphs (few edges) |
>
> The matrix of an undirected graph is symmetrical about its leading diagonal, because an edge from A to B is also an edge from B to A.


## 14.2 Trees

> [!sec]- Read 14.2
> A **tree** is a connected, undirected graph with no cycles. A tree with $n$ vertices always has exactly $n - 1$ edges. A **rooted tree** has one vertex chosen as the root, and every other vertex has exactly one parent. A vertex with no children is a **leaf node**, the end of a branch. In a **binary tree** each node has at most two children, called left and right.
>
> A **binary search tree** keeps its data in order: every value in the left subtree of a node is smaller than the node, and every value in the right subtree is larger. To insert a value, start at the root, go left if the value is smaller or right if it is larger, and add it at the first empty place.
>
> > [!example] Building a binary search tree from 50, 30, 70, 40, 60
> > 50 becomes the root.
> > 30 is smaller than 50, so it goes left. 70 is larger, so it goes right.
> > 40: smaller than 50, go left. Larger than 30, so it becomes the right child of 30.
> > 60: larger than 50, go right. Smaller than 70, so it becomes the left child of 70.
> > The tree has 3 levels, so any search needs at most 3 comparisons.
>
> The order of insertion matters. Inserting sorted data (10, 20, 30, 40) gives a tree with only right children, and searching it is no better than a linear search. Trees are also used for file systems, for the structure of expressions, and in compilers to represent program structure.


## 14.3 Traversing a tree

> [!sec]- Read 14.3
> A **tree traversal** visits every node once in a set order. Three of them are depth-first and are easiest to write recursively. They differ only in when the node itself is visited.
>
> | Traversal | Order | Used for |
> |---|---|---|
> | Pre-order | node, left, right | copying a tree |
> | In-order | left, node, right | reading a binary search tree in ascending order |
> | Post-order | left, right, node | converting infix to Reverse Polish, emptying (deleting) a tree |
>
> ```python
> tree = {"+": ("*", "5"), "*": ("3", "4")}   # node: (left, right)
>
> def walk(node, order):
>     if node is None:
>         return []
>     left, right = tree.get(node, (None, None))
>     parts = {"N": [node], "L": walk(left, order), "R": walk(right, order)}
>     return parts[order[0]] + parts[order[1]] + parts[order[2]]
>
> print(walk("+", "NLR"))   # ['+', '*', '3', '4', '5']
> print(walk("+", "LNR"))   # ['3', '*', '4', '+', '5']
> print(walk("+", "LRN"))   # ['3', '4', '*', '5', '+']
> ```
>
> The tree stands for $3 * 4 + 5$. The **post-order traversal** visits both subtrees before the node, and here it gives the Reverse Polish form `3 4 * 5 +`. The **in-order traversal** visits the left subtree, the node and then the right subtree, and here it gives the usual infix form.
>
> A quick method on paper: draw a line around the outside of the tree, starting to the left of the root and moving anticlockwise. Put a dot on the left of each node for pre-order, underneath for in-order, or on the right for post-order. Read off the nodes as the line meets the dots.
>
> **Where the boards differ:** AQA requires pre-order, in-order and post-order. OCR requires depth-first (post-order) and breadth-first traversal of trees.


## 14.4 Depth-first and breadth-first traversal of a graph

> [!sec]- Read 14.4
> A **depth-first search** goes as far as it can along one path, then backtracks to the last vertex with an unvisited neighbour. It uses a stack, or recursion, which uses the call stack. A **breadth-first search** visits all the neighbours of the start first, then their neighbours, spreading out level by level. It uses a queue.
>
> ```python
> g = {"A": "BC", "B": "ADE", "C": "AF", "D": "B", "E": "BF", "F": "CE"}
>
> def dfs(v, seen):
>     seen.append(v)
>     for w in g[v]:
>         if w not in seen:
>             dfs(w, seen)
>     return seen
>
> def bfs(start):
>     seen, queue = [start], [start]
>     while queue:
>         v = queue.pop(0)
>         for w in g[v]:
>             if w not in seen:
>                 seen.append(w)
>                 queue.append(w)
>     return seen
>
> print("".join(dfs("A", [])))   # ABDEFC
> print("".join(bfs("A")))       # ABCDEF
> ```
>
> Graphs can contain cycles, so both must record which vertices are already discovered. Without that, the search could go round a cycle for ever. A tree has no cycles, so a rooted tree traversal does not need the record.
>
> | | Depth-first | Breadth-first |
> |---|---|---|
> | Structure | stack or recursion | queue |
> | Typical use | getting through a maze, finding cycles | shortest path in an **unweighted graph** |
>
> Breadth-first search finds shortest paths when every edge counts the same, because it reaches every vertex at distance 1 before any vertex at distance 2, and so on.


## 14.5 Dijkstra's shortest path algorithm

> [!sec]- Read 14.5
> **Dijkstra's algorithm** finds the shortest distance from one start vertex to every other vertex of a weighted graph whose weights are not negative. It keeps a best known distance for each vertex. At each step it takes the unvisited vertex with the smallest distance and tries to improve its neighbours. A **priority queue** is the usual structure for finding that smallest vertex quickly.
>
> ```python
> import heapq
>
> def dijkstra(graph, start):
>     dist = {v: float("inf") for v in graph}
>     dist[start] = 0
>     queue = [(0, start)]
>     while queue:
>         d, u = heapq.heappop(queue)
>         if d > dist[u]:
>             continue                      # an old, longer entry
>         for v, w in graph[u].items():
>             if d + w < dist[v]:
>                 dist[v] = d + w
>                 heapq.heappush(queue, (dist[v], v))
>     return dist
>
> roads = {"A": {"B": 4, "C": 1}, "B": {"A": 4, "C": 2, "D": 5},
>          "C": {"A": 1, "B": 2, "D": 8}, "D": {"B": 5, "C": 8}}
> print(dijkstra(roads, "A"))   # {'A': 0, 'B': 3, 'C': 1, 'D': 8}
> ```
>
> > [!example] The same graph by hand, starting at A
> > Start: A = 0, the rest infinity.
> > Visit A (0): B becomes 4 (via A), C becomes 1 (via A).
> > Visit C (1): B: 1 + 2 = 3, better than 4, so B = 3 (via C). D: 1 + 8 = 9 (via C).
> > Visit B (3): D: 3 + 5 = 8, better than 9, so D = 8 (via B).
> > Visit D (8): nothing to improve. The shortest path to D, traced back, is A, C, B, D with length 8.
>
> Once a vertex is visited, its distance is final. Any other route to it would have to pass through a vertex that is at least as far away, and weights cannot make a route shorter. That is why negative weights break the algorithm. It is used in satnav systems and in network routing.


## 14.6 The A* algorithm

> [!sec]- Read 14.6
> Dijkstra's algorithm spreads out in every direction, even away from the goal. **A* search** adds a heuristic that estimates the remaining distance to the goal, so promising vertices are explored first. For each vertex it uses
>
> $$ f(n) = g(n) + h(n) $$
>
> where $g(n)$ is the actual cost from the start and $h(n)$ is the estimate to the goal. It always expands the open vertex with the smallest $f$ and stops when the goal is chosen.
>
> > [!example] Choosing the next vertex
> > Three vertices are open: P has g = 5, h = 6, Q has g = 7, h = 3, R has g = 3, h = 9.
> > The f values are P = 11, Q = 10, R = 12.
> > A* chooses Q, although R is closest to the start. Dijkstra's algorithm would choose R.
>
> An **admissible heuristic** never overestimates the true remaining cost. With one, A* is certain to find a shortest path (as long as a vertex is looked at again if a cheaper route to it is found). On a map, the straight-line distance is admissible, because no road can be shorter. If $h(n) = 0$ for every vertex, A* behaves exactly like Dijkstra's algorithm. If the heuristic overestimates, A* may be quicker but can return a path that is not the shortest.
>
> | | Dijkstra | A* |
> |---|---|---|
> | Finds paths to | every vertex | one goal |
> | Uses | distance so far | distance so far plus an estimate |
> | Vertices explored | usually more | usually fewer |
>
> **Where the boards differ:** OCR H446 requires both algorithms. AQA 7517 requires Dijkstra's algorithm only, and asks you to trace it rather than write it from memory.

## Key Terms

[[14 Definitions#Graph|graph]], [[14 Definitions#Weighted graph|weighted graph]], [[14 Definitions#Directed graph|directed graph]], [[14 Definitions#Adjacency matrix|adjacency matrix]], [[14 Definitions#Adjacency list|adjacency list]], [[14 Definitions#Tree|tree]], [[14 Definitions#Binary search tree|binary search tree]], [[14 Definitions#Leaf node|leaf node]], [[14 Definitions#Depth-first search|depth-first search]], [[14 Definitions#Breadth-first search|breadth-first search]], [[14 Definitions#Dijkstra's algorithm|dijkstra's algorithm]], [[14 Definitions#A* search|a* search]], [[14 Definitions#Admissible heuristic|admissible heuristic]], [[14 Definitions#Priority queue|priority queue]]

## Summary

How to visit every node of a tree or graph, and how Dijkstra's algorithm and A* find shortest paths.

---
Worked problems are in [[14 Practice Questions]] and the chapter paper is [[14 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 14})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 14, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
