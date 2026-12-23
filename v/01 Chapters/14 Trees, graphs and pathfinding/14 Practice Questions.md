---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 14
page: "questions"
tags: ["oc/ch14", "oc/questions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 14"]]})
```

> [!tabs]
> [[14 Source Notes|Source]] [[14 Simple Notes|Simple]] [[14 Derivations|Proofs]] [[14 Flashcards|Flashcards]] **Questions** [[14 Exam Paper|Paper]] [[14 Definitions|Defs]] [[14 Equations|Eqns]] [[13 Practice Questions|◀ 13]] [[15 Practice Questions|15 ▶]]

# 14 · Practice Questions

> [!lede]
> 31 questions for chapter 14

> [!about]- How this page works
> 17 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 14})
```

> [!list]- Show all 31 questions as one long list (for searching or printing)
> ### Question 14-1
> Describe how to insert a new value into a binary search tree. [3]
>
> > [!mine]- Mark scheme
> > - start at the root and compare the new value with the current node ✓
> > - go left if it is smaller, or right if it is larger ✓
> > - repeat until an empty place is reached and add the value there as a new leaf ✓
>
>
> ### Question 14-2
> Compare depth-first and breadth-first traversal of a graph. [4]
>
> > [!mine]- Mark scheme
> > - depth-first follows one path as far as possible before backtracking ✓
> > - breadth-first visits all neighbours before moving further away ✓
> > - depth-first uses a stack or recursion ✓
> > - breadth-first uses a queue ✓
>
>
> ### Question 14-3
> State two differences between Dijkstra's algorithm and the A* algorithm. [2]
>
> > [!mine]- Mark scheme
> > - A* uses a heuristic estimate of the distance to the goal and Dijkstra does not ✓
> > - Dijkstra finds shortest paths to every vertex while A* finds a path to one goal ✓
>
>
> ### Question 14-4
> Explain why a sparse graph is usually stored as an adjacency list. [3]
>
> > [!mine]- Mark scheme
> > - an adjacency matrix has an entry for every pair of vertices ✓
> > - in a sparse graph most of these entries are empty, so memory is wasted ✓
> > - a list stores only the edges that exist ✓
>
>
> ### Question 14-5
> Explain how the route itself, not just its length, is found with Dijkstra's algorithm. [2]
>
> > [!mine]- Mark scheme
> > - each vertex stores the previous vertex on its best known path ✓
> > - at the end the path is traced back from the goal to the start and reversed ✓
>
>
> ### Question 14-6
> Why does a graph traversal need to record the vertices it has discovered? [2]
>
> > [!mine]- Model answer
> > A graph can contain cycles. Without a record, the traversal could visit the same vertices again and again and never finish.
>
>
> ### Question 14-7
> Why does breadth-first search find the shortest path in an unweighted graph? [2]
>
> > [!mine]- Model answer
> > It visits vertices in order of their number of edges from the start. The first time it reaches a vertex must be by a path with the fewest edges.
>
>
> ### Question 14-8
> Why does A* usually explore fewer vertices than Dijkstra's algorithm? [3]
>
> > [!mine]- Model answer
> > The heuristic estimates the distance to the goal, so vertices that lead towards the goal are chosen first. Dijkstra's algorithm uses only the distance so far and spreads in every direction.
>
>
> ### Question 14-9
> Why does Dijkstra's algorithm fail with negative weights? [2]
>
> > [!mine]- Model answer
> > It treats the distance of a visited vertex as final. A negative edge found later could give a shorter route to that vertex, but it would not be looked at again.
>
>
> ### Question 14-10
> Why can a binary search tree become slow to search? [2]
>
> > [!mine]- Model answer
> > If the data is inserted in sorted order, each node has only one child. The tree becomes a chain and a search takes $O(n)$ steps.
>
>
> ### Question 14-11
> True or false? Breadth-first search uses a queue. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Vertices are processed in the order they were discovered.
>
>
> ### Question 14-12
> True or false? In-order traversal visits the root of the whole tree first. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It visits the whole left subtree first. Pre-order visits the root first.
>
>
> ### Question 14-13
> True or false? Every tree is a graph. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** A tree is a connected graph with no cycles.
>
>
> ### Question 14-14
> True or false? Dijkstra's algorithm works with any weights, including negative ones. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It needs weights that are zero or more.
>
>
> ### Question 14-15
> True or false? A* with an admissible heuristic can still find a shortest path. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** An admissible heuristic never overestimates, so the best path is never ruled out.
>
>
> ### Question 14-16
> True or false? An adjacency matrix for 100 vertices has 100 entries. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It has $100^2 = 10{,}000$ entries.
>
>
> ### Question 14-17
> True or false? Searching a binary search tree always takes $O(\log n)$ time. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** That is true only if the tree is balanced. The worst case is $O(n)$.
>
>
> ### Question 14-18
> The values 10, 21, 51, 48, 37, 94, 93 are inserted into an empty binary search tree in that order. Give the post-order traversal of the tree. [4]
>
> > [!mine]- Worked answer
> > The root is 10.
> > 10 has right child 21; 21 has right child 51; 51 has left child 48 and right child 94; 48 has left child 37; 94 has left child 93.
> > Post-order visits left, right, node.
> > The traversal is 37, 48, 93, 94, 51, 21, 10.
> > **Answer: $\texttt{37,\ 48,\ 93,\ 94,\ 51,\ 21,\ 10}$**
>
>
> ### Question 14-19
> A binary tree has root D. In the tree, D has left child S and right child C; S has left child T and right child G. Give the in-order traversal. [3]
>
> > [!mine]- Worked answer
> > The in-order rule is left, node, right.
> > Left subtree: T, S, G.
> > Right subtree: C.
> > Put the root in its place: T, S, G, D, C.
> > **Answer: $\texttt{T,\ S,\ G,\ D,\ C}$**
>
>
> ### Question 14-20
> The values 52, 43, 54, 89, 38, 8, 27, 6, 17 are inserted into an empty binary search tree in that order. List the values that are compared with 38 when the tree is searched for 38, starting at the root and ending with 38. [3]
>
> > [!mine]- Worked answer
> > The root is 52.
> > 38 is less than 52: go left.
> > 38 is less than 43: go left.
> > The values are 52, 43, 38.
> > **Answer: $\texttt{52,\ 43,\ 38}$**
>
>
> ### Question 14-21
> A graph has these undirected edges with weights: A-B 11, A-E 15, B-C 4, B-D 4, B-E 5, B-F 10, C-D 1, C-E 8, C-F 10. Use Dijkstra's algorithm to find the length of the shortest path from A to F. [4]
>
> > [!mine]- Worked answer
> > Visit A (0): B = 11, E = 15.
> > Visit B (11): C = 15, D = 15, F = 21.
> > Visit C (15): no change.
> > Visit D (15): no change.
> > Visit E (15): no change.
> > Visit F (21): no change.
> > The shortest distance to F is 21.
> > **Answer: $21$**
>
>
> ### Question 14-22
> A graph has these undirected edges with weights: A-B 4, A-C 1, A-D 3, B-C 10, C-D 6, D-E 8. In which order does Dijkstra's algorithm visit the vertices when it starts at A? Include A. [3]
>
> > [!mine]- Worked answer
> > Visit A (0): B = 4, C = 1, D = 3.
> > Visit C (1): no change.
> > Visit D (3): E = 11.
> > Visit B (4): no change.
> > Visit E (11): no change.
> > The order is A, C, D, B, E.
> > **Answer: $\texttt{A,\ C,\ D,\ B,\ E}$**
>
>
> ### Question 14-23
> An undirected graph has this adjacency list. A: B, D; B: A, C; C: B, D, F; D: A, C, E, F; E: D, F; F: C, D, E. Give the order in which a breadth-first traversal starting at D visits the vertices. Neighbours are taken in alphabetical order. [3]
>
> > [!mine]- Worked answer
> > Take D from the queue: add A, C, E, F.
> > Take A from the queue: add B.
> > Take C from the queue: nothing new.
> > Take E from the queue: nothing new.
> > Take F from the queue: nothing new.
> > Take B from the queue: nothing new.
> > The order is D, A, C, E, F, B.
> > **Answer: $\texttt{D,\ A,\ C,\ E,\ F,\ B}$**
>
>
> ### Question 14-24
> In an A* search the open vertices are Q (g = 14, h = 5), U (g = 6, h = 8), W (g = 10, h = 14), T (g = 7, h = 3). Which vertex is expanded next? [2]
>
> > [!mine]- Worked answer
> > A* uses f = g + h.
> > f(Q) = 19, f(U) = 14, f(W) = 24, f(T) = 10.
> > The smallest f belongs to T.
> > **Answer: $\text{T}$**
>
>
> ### Question 14-25
> A simple undirected graph has 52 vertices and 1014 edges, with no loops. It is stored as a full adjacency matrix that holds 1 for an edge and 0 for no edge. How many entries of the matrix are 0? [3]
>
> > [!mine]- Worked answer
> > The matrix has 52 × 52 = 2704 entries.
> > Each edge gives two 1s, so there are 2028 ones.
> > The number of 0s is 2704 - 2028 = 676.
> > **Answer: $676$**
>
>
> ### Question 14-26
> The values 35, 55, 24, 68, 37, 5, 46 are inserted into an empty binary search tree in that order. Give the post-order traversal of the tree. [4]
>
> > [!mine]- Worked answer
> > The root is 35.
> > 35 has left child 24 and right child 55; 55 has left child 37 and right child 68; 24 has left child 5; 37 has right child 46.
> > Post-order visits left, right, node.
> > The traversal is 5, 24, 46, 37, 68, 55, 35.
> > **Answer: $\texttt{5,\ 24,\ 46,\ 37,\ 68,\ 55,\ 35}$**
>
>
> ### Question 14-27
> A binary tree has root T. In the tree, T has left child A and right child H; A has left child R and right child E. Give the in-order traversal. [3]
>
> > [!mine]- Worked answer
> > The in-order rule is left, node, right.
> > Left subtree: R, A, E.
> > Right subtree: H.
> > Put the root in its place: R, A, E, T, H.
> > **Answer: $\texttt{R,\ A,\ E,\ T,\ H}$**
>
>
> ### Question 14-28
> The values 7, 77, 68, 34, 70, 24, 12, 5 are inserted into an empty binary search tree in that order. List the values that are compared with 5 when the tree is searched for 5, starting at the root and ending with 5. [3]
>
> > [!mine]- Worked answer
> > The root is 7.
> > 5 is less than 7: go left.
> > The values are 7, 5.
> > **Answer: $\texttt{7,\ 5}$**
>
>
> ### Question 14-29
> A graph has these undirected edges with weights: A-B 7, A-C 14, A-D 15, A-E 14, B-C 7, B-E 4, C-D 11, D-E 5. Use Dijkstra's algorithm to find the length of the shortest path from A to E. [4]
>
> > [!mine]- Worked answer
> > Visit A (0): B = 7, C = 14, D = 15, E = 14.
> > Visit B (7): E = 11.
> > Visit E (11): no change.
> > Visit C (14): no change.
> > Visit D (15): no change.
> > The shortest distance to E is 11.
> > **Answer: $11$**
>
>
> ### Question 14-30
> A graph has these undirected edges with weights: A-B 3, A-C 9, A-D 11, B-C 6, B-D 8, B-E 1, C-D 14, D-E 12. In which order does Dijkstra's algorithm visit the vertices when it starts at A? Include A. [3]
>
> > [!mine]- Worked answer
> > Visit A (0): B = 3, C = 9, D = 11.
> > Visit B (3): E = 4.
> > Visit E (4): no change.
> > Visit C (9): no change.
> > Visit D (11): no change.
> > The order is A, B, E, C, D.
> > **Answer: $\texttt{A,\ B,\ E,\ C,\ D}$**
>
>
> ### Question 14-31
> An undirected graph has this adjacency list. A: B, C, D, E, F; B: A, E; C: A, D; D: A, C, F; E: A, B; F: A, D. Give the order in which a depth-first traversal starting at A visits the vertices. Neighbours are taken in alphabetical order. [3]
>
> > [!mine]- Worked answer
> > Go to the first unvisited neighbour each time, and backtrack when there is none.
> > Visit A.
> > Visit B.
> > Visit E.
> > Visit C.
> > Visit D.
> > Visit F.
> > The order is A, B, E, C, D, F.
> > **Answer: $\texttt{A,\ B,\ E,\ C,\ D,\ F}$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
