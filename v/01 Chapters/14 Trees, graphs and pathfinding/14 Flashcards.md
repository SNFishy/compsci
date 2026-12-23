---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 14
page: "flashcards"
tags: ["oc/ch14", "oc/flashcards"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 14"]]})
```

> [!tabs]
> [[14 Source Notes|Source]] [[14 Simple Notes|Simple]] [[14 Derivations|Proofs]] **Flashcards** [[14 Practice Questions|Questions]] [[14 Exam Paper|Paper]] [[14 Definitions|Defs]] [[14 Equations|Eqns]] [[13 Flashcards|◀ 13]] [[15 Flashcards|15 ▶]]

# 14 · Flashcards

> [!lede]
> 84 flashcards for chapter 14. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch14/definitions
Define: Graph::A set of vertices joined by edges, used to model things that are connected.
Define: Weighted graph::A graph in which every edge has a number such as a distance, time or cost.
Define: Directed graph::A graph in which each edge can be followed in one direction only.
Define: Adjacency matrix::A two-dimensional table that shows, for every pair of vertices, whether they are joined or the weight of the edge.
Define: Adjacency list::A way to store a graph where each vertex has a list of its neighbours.
Define: Tree::A connected, undirected graph with no cycles.
Define: Binary search tree::A binary tree where values in the left subtree are smaller than the node and values in the right subtree are larger.
Define: Leaf node::A node in a tree that has no children.
Define: Depth-first search::A traversal that goes as far as possible along one path before backtracking, using a stack or recursion.
Define: Breadth-first search::A traversal that visits all vertices one step away, then two steps away, and so on, using a queue.
Define: Dijkstra's algorithm::An algorithm that finds the shortest distance from one vertex to all others when no weight is negative.
Define: A* search::A shortest path algorithm that chooses the vertex with the lowest cost so far plus estimated cost to the goal.
Define: Admissible heuristic::An estimate of the remaining cost that is never larger than the true cost.
Define: Priority queue::A queue in which the item with the highest priority, such as the smallest distance, is removed first.

## Name the term
#flashcards/oc/ch14/terms
Which term means: A set of vertices joined by edges, used to model things that are connected.::Graph
Which term means: A graph in which every edge has a number such as a distance, time or cost.::Weighted graph
Which term means: A graph in which each edge can be followed in one direction only.::Directed graph
Which term means: A two-dimensional table that shows, for every pair of vertices, whether they are joined or the weight of the edge.::Adjacency matrix
Which term means: A way to store a graph where each vertex has a list of its neighbours.::Adjacency list
Which term means: A connected, undirected graph with no cycles.::Tree
Which term means: A binary tree where values in the left subtree are smaller than the node and values in the right subtree are larger.::Binary search tree
Which term means: A node in a tree that has no children.::Leaf node
Which term means: A traversal that goes as far as possible along one path before backtracking, using a stack or recursion.::Depth-first search
Which term means: A traversal that visits all vertices one step away, then two steps away, and so on, using a queue.::Breadth-first search
Which term means: An algorithm that finds the shortest distance from one vertex to all others when no weight is negative.::Dijkstra's algorithm
Which term means: A shortest path algorithm that chooses the vertex with the lowest cost so far plus estimated cost to the goal.::A* search
Which term means: An estimate of the remaining cost that is never larger than the true cost.::Admissible heuristic
Which term means: A queue in which the item with the highest priority, such as the smallest distance, is removed first.::Priority queue

## Equations
#flashcards/oc/ch14/equations
State the formula for: Edges in a tree::$E = V - 1$
In $E = V - 1$, what does each symbol mean?::$E$ = number of edges, $V$ = number of vertices
When do you use: Edges in a tree?::Use when checking whether a connected graph is a tree.
State the formula for: Relaxing an edge in Dijkstra's algorithm::$d(v) = \min\big(d(v),\ d(u) + w(u,v)\big)$
In $d(v) = \min\big(d(v),\ d(u) + w(u,v)\big)$, what does each symbol mean?::$d(v)$ = best known distance to vertex v, $d(u)$ = final distance to the current vertex u, $w(u,v)$ = weight of the edge from u to v
When do you use: Relaxing an edge in Dijkstra's algorithm?::Use when visiting vertex u, once for each neighbour v that has not been visited.
State the formula for: A* evaluation function::$f(n) = g(n) + h(n)$
In $f(n) = g(n) + h(n)$, what does each symbol mean?::$f(n)$ = estimated total cost of a path through n, $g(n)$ = actual cost from the start to n, $h(n)$ = estimated cost from n to the goal
When do you use: A* evaluation function?::Use when choosing the next vertex to expand: take the smallest f.
State the formula for: Edges in a complete undirected graph::$E_{\max} = \frac{V(V-1)}{2}$
In $E_{\max} = \frac{V(V-1)}{2}$, what does each symbol mean?::$E_{\max}$ = the most edges possible, $V$ = number of vertices
When do you use: Edges in a complete undirected graph?::Use when comparing an adjacency list with a matrix for a dense graph.

## Key facts
#flashcards/oc/ch14/facts
Which data structure does a breadth-first search use?::A queue.
Which data structure does a depth-first search use?::A stack, or recursion, which uses the call stack.
Which traversal of a binary search tree gives ascending order?::In-order (left, node, right).
Which traversal of an expression tree gives Reverse Polish notation?::Post-order (left, right, node).
How many edges does a tree with 12 vertices have?::11
When is an adjacency matrix better than an adjacency list?::When the graph is dense, or when you often need to check whether one given edge exists.
Which vertex does Dijkstra's algorithm visit next?::The unvisited vertex with the smallest known distance.
What does h(n) mean in A*?::The estimated cost from n to the goal.
What happens to A* if h(n) is 0 for every vertex?::It behaves like Dijkstra's algorithm.
What type of weight can Dijkstra's algorithm not handle?::Negative weights.
What makes a heuristic admissible?::It never overestimates the true remaining cost.

## Explain why
#flashcards/oc/ch14/why
Why does a graph traversal need to record the vertices it has discovered?::A graph can contain cycles. Without a record, the traversal could visit the same vertices again and again and never finish.
Why does breadth-first search find the shortest path in an unweighted graph?::It visits vertices in order of their number of edges from the start. The first time it reaches a vertex must be by a path with the fewest edges.
Why does A* usually explore fewer vertices than Dijkstra's algorithm?::The heuristic estimates the distance to the goal, so vertices that lead towards the goal are chosen first. Dijkstra's algorithm uses only the distance so far and spreads in every direction.
Why does Dijkstra's algorithm fail with negative weights?::It treats the distance of a visited vertex as final. A negative edge found later could give a shorter route to that vertex, but it would not be looked at again.
Why can a binary search tree become slow to search?::If the data is inserted in sorted order, each node has only one child. The tree becomes a chain and a search takes $O(n)$ steps.

## True or false
#flashcards/oc/ch14/truefalse
True or false: Breadth-first search uses a queue.::True. Vertices are processed in the order they were discovered.
True or false: In-order traversal visits the root of the whole tree first.::False. It visits the whole left subtree first. Pre-order visits the root first.
True or false: Every tree is a graph.::True. A tree is a connected graph with no cycles.
True or false: Dijkstra's algorithm works with any weights, including negative ones.::False. It needs weights that are zero or more.
True or false: A* with an admissible heuristic can still find a shortest path.::True. An admissible heuristic never overestimates, so the best path is never ruled out.
True or false: An adjacency matrix for 100 vertices has 100 entries.::False. It has $100^2 = 10{,}000$ entries.
True or false: Searching a binary search tree always takes $O(\log n)$ time.::False. That is true only if the tree is balanced. The worst case is $O(n)$.

## Quick questions
#flashcards/oc/ch14/mcq
A binary tree has root M with left child D and right child T. D has children B and F. What is the post-order traversal?::B, F, D, T, M (Left subtree (B, F, D), right subtree (T), then the root M.)
Which graph is best stored as an adjacency list?::A road network of 10,000 junctions with about 3 roads each (The road network is sparse, and a matrix would hold 100 million entries, nearly all empty.)
In Dijkstra's algorithm the unvisited vertices are P (12), Q (7), R (infinity) and S (9). Which is visited next?::Q (The smallest known distance is chosen.)
Open vertices in A* are P (g = 8, h = 2), Q (g = 4, h = 7), R (g = 6, h = 6), S (g = 2, h = 11). Which is expanded next?::P (The f values are 10, 11, 12 and 13.)
Which statement about a tree with n vertices is always true?::It has n - 1 edges (A tree is connected with no cycles, which forces exactly n - 1 edges.)
Numbers are put into an empty binary search tree in the order 8, 3, 10, 1, 6. Where is 6?::The right child of 3 (6 is less than 8 (go left) and more than 3 (go right).)
A heuristic for A* sometimes overestimates the distance left. What can happen?::The path found may not be the shortest (Without an admissible heuristic the best path can be ignored for too long.)
The adjacency matrix of an undirected graph is always::symmetrical about the leading diagonal (An edge from i to j is also an edge from j to i.)

## Cause and effect
#flashcards/oc/ch14/cause
What does this lead to: Data is inserted into a binary search tree in sorted order?::The tree becomes a chain and searches take $O(n)$ steps
What does this lead to: A graph has a cycle and discovered vertices are not recorded?::The traversal may never end
What does this lead to: The heuristic in A* is always 0?::A* explores the same way as Dijkstra's algorithm
What does this lead to: The heuristic overestimates?::A* may return a path that is not the shortest
What does this lead to: A shorter route to an unvisited vertex is found?::Its distance and previous vertex are replaced
What does this lead to: The graph is sparse?::An adjacency list uses much less memory than a matrix

## Common mistakes
#flashcards/oc/ch14/mistakes
What is wrong with: "Dijkstra's algorithm always moves to the nearest neighbour of the current vertex."::It moves to the unvisited vertex with the smallest total distance from the start, which may not be a neighbour of the current vertex.
What is wrong with: "Depth-first search uses a queue."::Depth-first uses a stack or recursion. Breadth-first uses a queue.
What is wrong with: "Post-order means reading the pre-order list backwards."::Post-order visits left, right, then node. Reversed pre-order gives right, left, node.
What is wrong with: "A* always finds the shortest path whatever heuristic is used."::The heuristic must never overestimate the remaining cost.
What is wrong with: "A tree can have two different paths between the same two vertices."::Two different paths would make a cycle, and a tree has none.

## Sequences
#flashcards/oc/ch14/order
Put in order: Breadth-first traversal of a graph::Mark the start vertex as discovered and add it to the queue → Remove the vertex at the front of the queue and visit it → Mark each undiscovered neighbour and add it to the back of the queue → Repeat while the queue is not empty → Stop when the queue is empty
Put in order: Dijkstra's algorithm::Set the start distance to 0 and all others to infinity → Choose the unvisited vertex with the smallest distance → For each unvisited neighbour, add the edge weight to the current distance → If the new total is smaller, replace the old distance and record the previous vertex → Mark the current vertex as visited → Repeat until every vertex, or the target, has been visited

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
