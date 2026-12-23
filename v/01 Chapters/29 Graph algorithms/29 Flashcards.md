---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 29
page: "flashcards"
tags: ["oc/ch29", "oc/flashcards"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 29"]]})
```

> [!tabs]
> [[29 Source Notes|Source]] [[29 Simple Notes|Simple]] [[29 Derivations|Proofs]] **Flashcards** [[29 Practice Questions|Questions]] [[29 Exam Paper|Paper]] [[29 Definitions|Defs]] [[29 Equations|Eqns]] [[28 Flashcards|◀ 28]] [[30 Flashcards|30 ▶]]

# 29 · Flashcards

> [!lede]
> 80 flashcards for chapter 29. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch29/definitions
Define: Adjacency list::A graph representation that stores a list of neighbours for each vertex.
Define: Breadth-first search::A graph search that uses a queue to visit vertices in order of their number of edges from the source.
Define: Depth-first search::A graph search that follows each path as far as possible before backtracking.
Define: Back edge::An edge from a vertex to one of its ancestors that is still active in a depth-first search.
Define: DAG::A directed graph that has no cycles.
Define: Topological order::An ordering of the vertices of a directed graph in which every edge goes from an earlier vertex to a later one.
Define: Strongly connected component::A largest possible set of vertices in a directed graph in which every vertex can reach every other.
Define: Minimum spanning tree::A set of edges of least total weight that connects all the vertices of a graph without a cycle.
Define: Cut property::The rule that the strictly lightest edge crossing any division of the vertices into two groups is in every minimum spanning tree.
Define: Union-find::A data structure that keeps track of disjoint sets and can merge two sets or find which set an item is in.
Define: Relaxation::Lowering the known distance to a vertex when an edge gives a cheaper route to it.
Define: Negative cycle::A cycle whose edge weights add up to less than zero.

## Name the term
#flashcards/oc/ch29/terms
Which term means: A graph representation that stores a list of neighbours for each vertex.::Adjacency list
Which term means: A graph search that uses a queue to visit vertices in order of their number of edges from the source.::Breadth-first search
Which term means: A graph search that follows each path as far as possible before backtracking.::Depth-first search
Which term means: An edge from a vertex to one of its ancestors that is still active in a depth-first search.::Back edge
Which term means: A directed graph that has no cycles.::DAG
Which term means: An ordering of the vertices of a directed graph in which every edge goes from an earlier vertex to a later one.::Topological order
Which term means: A largest possible set of vertices in a directed graph in which every vertex can reach every other.::Strongly connected component
Which term means: A set of edges of least total weight that connects all the vertices of a graph without a cycle.::Minimum spanning tree
Which term means: The rule that the strictly lightest edge crossing any division of the vertices into two groups is in every minimum spanning tree.::Cut property
Which term means: A data structure that keeps track of disjoint sets and can merge two sets or find which set an item is in.::Union-find
Which term means: Lowering the known distance to a vertex when an edge gives a cheaper route to it.::Relaxation
Which term means: A cycle whose edge weights add up to less than zero.::Negative cycle

## Equations
#flashcards/oc/ch29/equations
State the formula for: Cost of graph search::$T = O(V+E)$
In $T = O(V+E)$, what does each symbol mean?::$V$ = number of vertices, $E$ = number of edges
When do you use: Cost of graph search?::Use for BFS, DFS, topological sort and strongly connected components with adjacency lists.
State the formula for: Relaxation::$d[v] \leftarrow \min\big(d[v],\; d[u]+w(u,v)\big)$
In $d[v] \leftarrow \min\big(d[v],\; d[u]+w(u,v)\big)$, what does each symbol mean?::$d[v]$ = best known distance to $v$, $w(u,v)$ = weight of the edge from $u$ to $v$
When do you use: Relaxation?::Use in Dijkstra and Bellman-Ford each time an edge is examined.
State the formula for: Bellman-Ford running time::$T = O(VE)$
In $T = O(VE)$, what does each symbol mean?::$V$ = number of vertices, $E$ = number of edges
When do you use: Bellman-Ford running time?::Use for single-source shortest paths when some weights are negative: $V-1$ rounds that each relax $E$ edges.
State the formula for: Floyd-Warshall recurrence::$D_k[i][j] = \min\big(D_{k-1}[i][j],\; D_{k-1}[i][k]+D_{k-1}[k][j]\big)$
In $D_k[i][j] = \min\big(D_{k-1}[i][j],\; D_{k-1}[i][k]+D_{k-1}[k][j]\big)$, what does each symbol mean?::$D_k[i][j]$ = shortest distance from $i$ to $j$ using only vertices $1$ to $k$ in between
When do you use: Floyd-Warshall recurrence?::Use for all-pairs shortest paths in $\Theta(V^3)$ time.

## Key facts
#flashcards/oc/ch29/facts
Which data structure does BFS use?::A queue.
What does BFS guarantee in an unweighted graph?::It finds a path with the fewest edges to every reachable vertex.
How does DFS show that a directed graph has a cycle?::It finds a back edge, which leads to a vertex that is still active.
How do you get a topological order from DFS?::Reverse the order in which the vertices finish.
What does Kahn's algorithm remove at each step?::A vertex with in-degree 0.
How many edges does a spanning tree of n vertices have?::n - 1.
What does Kruskal's algorithm use to detect a cycle?::A union-find structure: it rejects an edge whose ends are already in the same set.
What is the running time of Prim's algorithm with a binary heap?::O(E log V).
How many rounds does Bellman-Ford need for V vertices?::V - 1, plus one more to detect negative cycles.
Which loop is outermost in Floyd-Warshall?::The loop over the intermediate vertex k.
What does a negative diagonal entry after Floyd-Warshall mean?::That vertex lies on a closed walk of negative weight, so there is a negative cycle.

## Explain why
#flashcards/oc/ch29/why
Why does Dijkstra's algorithm fail with negative edges?::It treats a vertex as finished when it has the smallest known distance. A negative edge found later could still give a shorter route to it.
Why are V - 1 rounds enough for Bellman-Ford?::Without negative cycles, some shortest path has no repeated vertex, so it has at most V - 1 edges, and round i settles paths with at most i edges.
Why does every directed graph with a cycle have no topological order?::Each vertex of the cycle would have to come before the next, so a vertex would have to come before itself.
Why does the lightest edge across a cut belong to the minimum spanning tree?::If a spanning tree left it out, adding it would make a cycle with a heavier crossing edge. Swapping the two would give a lighter tree.
Why is an adjacency list better than a matrix for a sparse graph?::It uses space proportional to V + E instead of V squared, and a search does not waste time on edges that do not exist.

## True or false
#flashcards/oc/ch29/truefalse
True or false: A minimum spanning tree always contains the shortest path between any two vertices.::False. It minimises the total weight of the tree, not the distance between a given pair.
True or false: Breadth-first search takes O(V + E) time with adjacency lists.::True. Each vertex is queued once and each list is scanned once.
True or false: A DAG can have more than one topological order.::True. Tasks that do not depend on each other can go in either order.
True or false: Bellman-Ford works correctly on graphs with negative edges but no negative cycles.::True. That is its main advantage over Dijkstra.
True or false: If all the edge weights are different, the minimum spanning tree is unique.::True. Then every cut has a strictly lightest edge, which must be in every minimum spanning tree.
True or false: Adding 10 to every edge weight never changes which path is the shortest.::False. Paths with more edges are increased by more, so a different path can become the shortest.
True or false: Reversing all the edges of a directed graph changes its strongly connected components.::False. Two vertices can reach each other in the reversed graph exactly when they could before.

## Quick questions
#flashcards/oc/ch29/mcq
Which algorithm finds the route with the fewest flights between two airports?::Breadth-first search (Every flight counts as 1, so this is an unweighted shortest path.)
A connected graph has 12 vertices and 30 edges. How many edges are in its minimum spanning tree?::11 (A tree on n vertices always has n - 1 edges.)
DFS on a DAG finishes the vertices in the order D, B, C, A. Which order is guaranteed to be topological?::A, C, B, D (The reverse of the finish order is always topological. Without seeing the edges, no other order is certain.)
Which algorithm should be used for single-source shortest paths when some weights are negative?::Bellman-Ford (Bellman-Ford does not assume that a vertex is final, so it copes with negative edges.)
What is the running time of Floyd-Warshall on a graph with V vertices?::Theta(V cubed) (It has three nested loops, each over all the vertices.)
In a directed graph with edges 1 to 2, 2 to 3, 3 to 1 and 3 to 4, how many strongly connected components are there?::2 (1, 2 and 3 form a cycle, so they are one component. 4 cannot get back, so it is alone.)
Kruskal's algorithm looks at an edge whose two ends are already connected by chosen edges. What does it do?::It rejects the edge (Adding the edge would make a cycle.)
What happens if Bellman-Ford can still lower a distance in round V?::There is a reachable negative cycle (Without a negative cycle all distances are final after V - 1 rounds.)

## Cause and effect
#flashcards/oc/ch29/cause
What does this lead to: Depth-first search meets a vertex that is still active?::The directed graph has a cycle
What does this lead to: A graph has a reachable cycle of negative weight?::Some shortest paths do not exist
What does this lead to: An edge joins two vertices in the same component?::Kruskal's algorithm rejects it
What does this lead to: A directed graph contains a cycle?::It has no topological order
What does this lead to: A weighted graph has a negative edge?::Dijkstra's algorithm may give a wrong answer
What does this lead to: All the edges have the same weight?::Breadth-first search finds the shortest paths

## Common mistakes
#flashcards/oc/ch29/mistakes
What is wrong with: "BFS finds the cheapest path in any weighted graph."::It finds the path with the fewest edges. Use Dijkstra or Bellman-Ford when edges have different weights.
What is wrong with: "Negative edges can be fixed for Dijkstra by adding a constant to every weight."::This penalises paths with more edges, so the shortest path can change.
What is wrong with: "A topological order exists for every directed graph."::It exists only if the graph has no cycle.
What is wrong with: "Prim's algorithm chooses the edge nearest to the start vertex."::It chooses the lightest edge from any vertex in the tree to a vertex outside it. Dijkstra is the one that uses distance from the start.
What is wrong with: "Bellman-Ford needs only one round because it relaxes every edge."::One round is enough only if the edges happen to be in a lucky order. In general V - 1 rounds are needed.

## Sequences
#flashcards/oc/ch29/order
Put in order: Kosaraju's algorithm for strongly connected components::Run depth-first search on the graph and record the finish order → Reverse every edge of the graph → Take the unvisited vertex that finished last → Search from it in the reversed graph → Output the vertices reached as one component → Repeat until every vertex has been visited
Put in order: Breadth-first search::Mark the source with distance 0 and put it in the queue → Take the vertex at the front of the queue → Look at each of its neighbours → Give each undiscovered neighbour a distance one larger and add it to the queue → Repeat until the queue is empty

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
