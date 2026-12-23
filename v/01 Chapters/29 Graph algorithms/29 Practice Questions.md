---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 29
page: "questions"
tags: ["oc/ch29", "oc/questions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 29"]]})
```

> [!tabs]
> [[29 Source Notes|Source]] [[29 Simple Notes|Simple]] [[29 Derivations|Proofs]] [[29 Flashcards|Flashcards]] **Questions** [[29 Exam Paper|Paper]] [[29 Definitions|Defs]] [[29 Equations|Eqns]] [[28 Practice Questions|◀ 28]] [[30 Practice Questions|30 ▶]]

# 29 · Practice Questions

> [!lede]
> 30 questions for chapter 29

> [!about]- How this page works
> 16 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 29})
```

> [!list]- Show all 30 questions as one long list (for searching or printing)
> ### Question 29-1
> Compare breadth-first search and depth-first search. [4]
>
> > [!mine]- Mark scheme
> > - BFS uses a queue and DFS uses a stack or recursion ✓
> > - BFS visits vertices in order of distance from the source and DFS goes as deep as possible first ✓
> > - BFS finds shortest paths in unweighted graphs ✓
> > - DFS is used for cycle detection, topological order or components ✓
>
>
> ### Question 29-2
> Describe Kruskal's algorithm. [4]
>
> > [!mine]- Mark scheme
> > - Sort the edges into increasing order of weight ✓
> > - Take each edge in turn ✓
> > - Add it if its ends are in different components and reject it if it would make a cycle ✓
> > - Stop when V - 1 edges have been chosen ✓
>
>
> ### Question 29-3
> Explain how Bellman-Ford detects a negative cycle. [3]
>
> > [!mine]- Mark scheme
> > - After V - 1 rounds all distances are final if there is no negative cycle ✓
> > - One more round of relaxation is carried out ✓
> > - If any distance still falls, there is a reachable negative cycle ✓
>
>
> ### Question 29-4
> State what a topological order is and explain when one exists. [2]
>
> > [!mine]- Mark scheme
> > - It is an order of the vertices in which every edge goes from an earlier vertex to a later one ✓
> > - It exists exactly when the directed graph has no cycle ✓
>
>
> ### Question 29-5
> Why does Dijkstra's algorithm fail with negative edges? [2]
>
> > [!mine]- Model answer
> > It treats a vertex as finished when it has the smallest known distance. A negative edge found later could still give a shorter route to it.
>
>
> ### Question 29-6
> Why are V - 1 rounds enough for Bellman-Ford? [2]
>
> > [!mine]- Model answer
> > Without negative cycles, some shortest path has no repeated vertex, so it has at most V - 1 edges, and round i settles paths with at most i edges.
>
>
> ### Question 29-7
> Why does every directed graph with a cycle have no topological order? [2]
>
> > [!mine]- Model answer
> > Each vertex of the cycle would have to come before the next, so a vertex would have to come before itself.
>
>
> ### Question 29-8
> Why does the lightest edge across a cut belong to the minimum spanning tree? [3]
>
> > [!mine]- Model answer
> > If a spanning tree left it out, adding it would make a cycle with a heavier crossing edge. Swapping the two would give a lighter tree.
>
>
> ### Question 29-9
> Why is an adjacency list better than a matrix for a sparse graph? [2]
>
> > [!mine]- Model answer
> > It uses space proportional to V + E instead of V squared, and a search does not waste time on edges that do not exist.
>
>
> ### Question 29-10
> True or false? A minimum spanning tree always contains the shortest path between any two vertices. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It minimises the total weight of the tree, not the distance between a given pair.
>
>
> ### Question 29-11
> True or false? Breadth-first search takes O(V + E) time with adjacency lists. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Each vertex is queued once and each list is scanned once.
>
>
> ### Question 29-12
> True or false? A DAG can have more than one topological order. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Tasks that do not depend on each other can go in either order.
>
>
> ### Question 29-13
> True or false? Bellman-Ford works correctly on graphs with negative edges but no negative cycles. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** That is its main advantage over Dijkstra.
>
>
> ### Question 29-14
> True or false? If all the edge weights are different, the minimum spanning tree is unique. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Then every cut has a strictly lightest edge, which must be in every minimum spanning tree.
>
>
> ### Question 29-15
> True or false? Adding 10 to every edge weight never changes which path is the shortest. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Paths with more edges are increased by more, so a different path can become the shortest.
>
>
> ### Question 29-16
> True or false? Reversing all the edges of a directed graph changes its strongly connected components. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Two vertices can reach each other in the reversed graph exactly when they could before.
>
>
> ### Question 29-17
> An undirected graph has the edges AB, AC, AD, AE, BF, BG, DF. Breadth-first search starts at D and adds neighbours to the queue in alphabetical order. List the vertices in the order they are visited, separated by commas. [3]
>
> > [!mine]- Worked answer
> > Distance 0: D.
> > Distance 1: A, F.
> > Distance 2: B, C, E.
> > Distance 3: G.
> > The order is D, A, F, B, C, E, G.
> > **Answer: $\texttt{D,\ A,\ F,\ B,\ C,\ E,\ G}$**
>
>
> ### Question 29-18
> An undirected graph has the edges AB, AD, AF, BC, BD, CD, DE, FG. A recursive depth-first search starts at F and tries neighbours in alphabetical order. List the vertices in the order they are first visited, separated by commas. [3]
>
> > [!mine]- Worked answer
> > The search visits F, A, B, C, D, E, G, backtracking when all neighbours have been visited.
> > The order is F, A, B, C, D, E, G.
> > **Answer: $\texttt{F,\ A,\ B,\ C,\ D,\ E,\ G}$**
>
>
> ### Question 29-19
> A directed graph has the vertices A, B, C, D, E, F, G and the edges A to G, B to D, B to G, C to B, C to D, C to E, D to G, E to F. Kahn's algorithm repeatedly removes a vertex with in-degree 0, choosing the first in alphabetical order when there are several. Give the topological order, separated by commas. [4]
>
> > [!mine]- Worked answer
> > In-degrees: A 0, B 1, C 0, D 2, E 1, F 1, G 3.
> > Remove A. Now available: C.
> > Remove C. Now available: B, E.
> > Remove B. Now available: D, E.
> > Remove D. Now available: E, G.
> > Remove E. Now available: F, G.
> > Remove F. Now available: G.
> > Remove G. Now available: none.
> > The order is A, C, B, D, E, F, G.
> > **Answer: $\texttt{A,\ C,\ B,\ D,\ E,\ F,\ G}$**
>
>
> ### Question 29-20
> A graph has these weighted edges: AB 7, AC 25, AD 24, CD 26, CE 28, DE 17. What is the total weight of its minimum spanning tree? [4]
>
> > [!mine]- Worked answer
> > Use Kruskal's algorithm: take the edges from lightest to heaviest.
> > Add AB (7).
> > Add DE (17).
> > Add AD (24).
> > Add AC (25).
> > The total weight is 73.
> > **Answer: $73$**
>
>
> ### Question 29-21
> A directed graph has the vertices A, B, C, D, E and the edges A to B, A to D, B to C, B to D, C to A, C to B, D to B, E to B. How many strongly connected components does it have? [3]
>
> > [!mine]- Worked answer
> > Two vertices are in the same component if each can reach the other.
> > The components are {A, B, C, D}, {E}.
> > There are 2.
> > **Answer: $2$**
>
>
> ### Question 29-22
> A directed graph has these weighted edges: S to D (9), S to C (6), B to D (9), D to C (-1), C to A (3), C to B (6), A to D (8). Give the shortest distances from S to A, B, C and D in that order, separated by commas. [4]
>
> > [!mine]- Worked answer
> > Start with 0 at S and infinity elsewhere, and relax the edges in the given order in each round.
> > After round 1: S 0, A 9, B 12, C 6, D 9.
> > The distances are 9, 12, 6, 9.
> > **Answer: $\texttt{9,\ 12,\ 6,\ 9}$**
>
>
> ### Question 29-23
> During the Floyd-Warshall algorithm the current distance from 1 to 4 is 3, from 1 to 2 is 5, from 2 to 4 is 12 and from 4 to 1 is 10. Vertex 2 is now allowed as an intermediate vertex. What is the new distance from 1 to 4? [2]
>
> > [!mine]- Worked answer
> > The route through 2 costs 5 + 12 = 17.
> > The new value is the minimum of 3 and 17, which is 3.
> > **Answer: $3$**
>
>
> ### Question 29-24
> An undirected graph has the edges AB, AC, AF, BD, CE, DE. What is the smallest number of edges on a path from A to E? [3]
>
> > [!mine]- Worked answer
> > Distance 0: A.
> > Distance 1: B, C, F.
> > Distance 2: D, E.
> > E is at distance 2.
> > **Answer: $2$**
>
>
> ### Question 29-25
> An undirected graph has the edges AB, AC, AE, BD, DE, DF. A recursive depth-first search starts at E and tries neighbours in alphabetical order. List the vertices in the order they are first visited, separated by commas. [3]
>
> > [!mine]- Worked answer
> > The search visits E, A, B, D, F, C, backtracking when all neighbours have been visited.
> > The order is E, A, B, D, F, C.
> > **Answer: $\texttt{E,\ A,\ B,\ D,\ F,\ C}$**
>
>
> ### Question 29-26
> A directed graph has the vertices A, B, C, D, E, F, G and the edges A to B, A to F, B to C, B to E, C to D, D to E, G to B, G to D. Kahn's algorithm repeatedly removes a vertex with in-degree 0, choosing the first in alphabetical order when there are several. Give the topological order, separated by commas. [4]
>
> > [!mine]- Worked answer
> > In-degrees: A 0, B 2, C 1, D 2, E 2, F 1, G 0.
> > Remove A. Now available: F, G.
> > Remove F. Now available: G.
> > Remove G. Now available: B.
> > Remove B. Now available: C.
> > Remove C. Now available: D.
> > Remove D. Now available: E.
> > Remove E. Now available: none.
> > The order is A, F, G, B, C, D, E.
> > **Answer: $\texttt{A,\ F,\ G,\ B,\ C,\ D,\ E}$**
>
>
> ### Question 29-27
> A graph has these weighted edges: AB 20, AD 27, AE 18, BC 2, BD 4, BG 10, DE 1, DF 12, DG 23, EF 13. What is the total weight of its minimum spanning tree? [4]
>
> > [!mine]- Worked answer
> > Use Kruskal's algorithm: take the edges from lightest to heaviest.
> > Add DE (1).
> > Add BC (2).
> > Add BD (4).
> > Add BG (10).
> > Add DF (12).
> > Reject EF (13), because it makes a cycle.
> > Add AE (18).
> > The total weight is 47.
> > **Answer: $47$**
>
>
> ### Question 29-28
> A directed graph has the vertices A, B, C, D, E, F, G and the edges A to E, B to F, B to G, D to G, E to A, E to C, E to D, F to A. How many strongly connected components does it have? [3]
>
> > [!mine]- Worked answer
> > Two vertices are in the same component if each can reach the other.
> > The components are {A, E}, {B}, {C}, {D}, {F}, {G}.
> > There are 6.
> > **Answer: $6$**
>
>
> ### Question 29-29
> A directed graph has these weighted edges: S to D (8), S to B (9), D to B (4), A to C (8), C to B (5), B to A (-1), B to C (-1). Give the shortest distances from S to A, B, C and D in that order, separated by commas. [4]
>
> > [!mine]- Worked answer
> > Start with 0 at S and infinity elsewhere, and relax the edges in the given order in each round.
> > After round 1: S 0, A 8, B 9, C 8, D 8.
> > The distances are 8, 9, 8, 8.
> > **Answer: $\texttt{8,\ 9,\ 8,\ 8}$**
>
>
> ### Question 29-30
> During the Floyd-Warshall algorithm the current distance from 2 to 1 is 4, from 2 to 3 is 12, from 3 to 1 is 2 and from 1 to 2 is 6. Vertex 3 is now allowed as an intermediate vertex. What is the new distance from 2 to 1? [2]
>
> > [!mine]- Worked answer
> > The route through 3 costs 12 + 2 = 14.
> > The new value is the minimum of 4 and 14, which is 4.
> > **Answer: $4$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
