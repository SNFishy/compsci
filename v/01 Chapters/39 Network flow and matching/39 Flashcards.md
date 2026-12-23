---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 39
page: "flashcards"
tags: ["oc/ch39", "oc/flashcards"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 39"]]})
```

> [!tabs]
> [[39 Source Notes|Source]] [[39 Simple Notes|Simple]] [[39 Derivations|Proofs]] **Flashcards** [[39 Practice Questions|Questions]] [[39 Exam Paper|Paper]] [[39 Definitions|Defs]] [[39 Equations|Eqns]] [[38 Flashcards|◀ 38]] [[40 Flashcards|40 ▶]]

# 39 · Flashcards

> [!lede]
> 77 flashcards for chapter 39. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch39/definitions
Define: Flow network::A directed graph with edge capacities, a source and a sink.
Define: Capacity::The largest flow that an edge may carry.
Define: Flow conservation::The rule that flow in equals flow out at every vertex except the source and sink.
Define: Value of a flow::The net flow leaving the source.
Define: Residual graph::The graph of remaining room on edges, together with backward edges for flow that can be undone.
Define: Augmenting path::A path from source to sink in the residual graph.
Define: Bottleneck::The smallest residual capacity on an augmenting path.
Define: Cut::A division of the vertices into two sets, one with the source and one with the sink.
Define: Edmonds-Karp::Ford-Fulkerson with each augmenting path chosen by breadth-first search.
Define: Bipartite graph::A graph whose vertices split into two sets with every edge joining one set to the other.
Define: Matching::A set of edges in which no two share a vertex.
Define: Integrality theorem::With integer capacities, some maximum flow has an integer on every edge.

## Name the term
#flashcards/oc/ch39/terms
Which term means: A directed graph with edge capacities, a source and a sink.::Flow network
Which term means: The largest flow that an edge may carry.::Capacity
Which term means: The rule that flow in equals flow out at every vertex except the source and sink.::Flow conservation
Which term means: The net flow leaving the source.::Value of a flow
Which term means: The graph of remaining room on edges, together with backward edges for flow that can be undone.::Residual graph
Which term means: A path from source to sink in the residual graph.::Augmenting path
Which term means: The smallest residual capacity on an augmenting path.::Bottleneck
Which term means: A division of the vertices into two sets, one with the source and one with the sink.::Cut
Which term means: Ford-Fulkerson with each augmenting path chosen by breadth-first search.::Edmonds-Karp
Which term means: A graph whose vertices split into two sets with every edge joining one set to the other.::Bipartite graph
Which term means: A set of edges in which no two share a vertex.::Matching
Which term means: With integer capacities, some maximum flow has an integer on every edge.::Integrality theorem

## Equations
#flashcards/oc/ch39/equations
State the formula for: Max-flow min-cut theorem::$\max_f \lvert f \rvert = \min_{(S,T)} c(S,T)$
In $\max_f \lvert f \rvert = \min_{(S,T)} c(S,T)$, what does each symbol mean?::$\lvert f \rvert$ = value of the flow, $c(S,T)$ = total capacity of edges from $S$ to $T$
When do you use: Max-flow min-cut theorem?::Use for proving that a flow is maximum: show a cut of equal capacity.
State the formula for: Residual capacity::$c_f(u,v) = c(u,v) - f(u,v), \qquad c_f(v,u) = f(u,v)$
In $c_f(u,v) = c(u,v) - f(u,v), \qquad c_f(v,u) = f(u,v)$, what does each symbol mean?::$c_f$ = residual capacity, $c$ = capacity, $f$ = current flow
When do you use: Residual capacity?::Use for building the residual graph when no edge has an opposite partner in the original graph.
State the formula for: Running times::$T_{FF} = O(E \lvert f^* \rvert), \qquad T_{EK} = O(V E^2)$
In $T_{FF} = O(E \lvert f^* \rvert), \qquad T_{EK} = O(V E^2)$, what does each symbol mean?::$T_{FF}$ = Ford-Fulkerson with integer capacities, $T_{EK}$ = Edmonds-Karp, $f^*$ = a maximum flow
When do you use: Running times?::Use for choosing a method: the first bound is good only when the flow value is small.
State the formula for: Hall's condition::$\lvert N(X) \rvert \ge \lvert X \rvert \quad \text{for every } X \subseteq L$
In $\lvert N(X) \rvert \ge \lvert X \rvert \quad \text{for every } X \subseteq L$, what does each symbol mean?::$N(X)$ = the set of neighbours of $X$, $L$ = the left side of the bipartite graph
When do you use: Hall's condition?::Use for deciding whether every vertex on the left can be matched.

## Key facts
#flashcards/oc/ch39/facts
What two rules must a flow obey?::The capacity constraint on every edge and conservation at every vertex other than s and t.
What is the residual capacity of a backward edge?::The flow currently on the forward edge.
By how much does an augmentation raise the flow value?::By the bottleneck of the path.
How does Edmonds-Karp choose its path?::Breadth-first search, giving a path with the fewest edges.
Running time of Edmonds-Karp?::$O(VE^2)$.
How do you find a minimum cut after running max-flow?::Take the set of vertices reachable from s in the final residual graph.
Which edges count towards the capacity of a cut (S, T)?::Only edges from S to T.
What capacities are used to turn bipartite matching into flow?::Capacity 1 on every edge.
How is a vertex capacity modelled?::Split the vertex into an in-vertex and an out-vertex joined by an edge with that capacity.
What does Hall's theorem decide?::Whether every vertex on the left of a bipartite graph can be matched.

## Explain why
#flashcards/oc/ch39/why
Why does the residual graph contain backward edges?::They allow flow sent earlier to be cancelled and sent another way, so a poor early choice does not block the maximum.
Why can no flow exceed the capacity of any cut?::All flow from source to sink must cross from S to T, and the edges that cross can carry at most their total capacity.
Why can Ford-Fulkerson be slow with large capacities?::The number of augmentations depends on the flow value, and badly chosen paths may add only one unit each time.
Why does a maximum flow in the unit-capacity network give a valid matching?::By integrality each edge carries 0 or 1. Each left vertex receives at most one unit and each right vertex passes on at most one, so no vertex is used twice.

## True or false
#flashcards/oc/ch39/truefalse
True or false: Every flow network has exactly one maximum flow.::False. The maximum value is unique, but several flows may reach it.
True or false: If no augmenting path exists, the flow is maximum.::True. This is one part of the max-flow min-cut theorem.
True or false: A minimum cut contains only edges that are full in a maximum flow.::True. The flow across the cut equals its capacity, so every edge from S to T is saturated.
True or false: A full edge is always part of a minimum cut.::False. An edge may be full in one maximum flow without lying on any minimum cut.
True or false: With integer capacities, Ford-Fulkerson always finds an integer flow.::True. It starts at zero and adds integer bottlenecks.
True or false: The bound O(E times the flow value) is polynomial in the input size.::False. Capacities are written in binary, so the flow value can be exponential in the number of input bits.
True or false: A network with several sources can be solved with the same algorithm.::True. Add a super-source joined to each of them with unlimited capacity.

## Quick questions
#flashcards/oc/ch39/mcq
An edge has capacity 9 and carries flow 5. What are its forward and backward residual capacities?::4 and 5 (Forward is what is left, 9 - 5. Backward is the flow that can be undone.)
An augmenting path has residual capacities 7, 3, 12 and 5. By how much can the flow rise?::3 (The bottleneck is the smallest value.)
A flow of value 20 exists, and some cut has capacity 20. What follows?::The flow is maximum and the cut is minimum (No flow exceeds any cut, so equality proves that both are optimal.)
What makes Edmonds-Karp run in polynomial time?::It uses an augmenting path with the fewest edges (BFS paths limit the number of augmentations to O(VE).)
Which set gives a minimum cut after the algorithm stops?::Vertices reachable from the source in the residual graph (Every edge leaving this set is saturated.)
In a bipartite graph with 6 vertices on the left and 4 on the right, what is the largest possible matching?::4 (Each edge uses up one right-hand vertex.)
A cut has edges S to T of capacity 4, 6 and 2, and an edge T to S of capacity 5. What is its capacity?::12 (Edges from T to S are not counted.)
What is the maximum number of edge-disjoint paths from s to t equal to?::The fewest edges whose removal separates s from t (This is max-flow min-cut with unit capacities, known as Menger's theorem.)

## Cause and effect
#flashcards/oc/ch39/cause
What does this lead to: An augmentation of size b is made?::The value of the flow rises by b and at least one residual edge becomes full.
What does this lead to: Backward edges are left out of the residual graph?::The algorithm may stop early with a flow that is not maximum.
What does this lead to: All capacities are integers?::Some maximum flow uses only integers.
What does this lead to: The capacity of an edge that is not in any minimum cut is raised?::The maximum flow does not change.
What does this lead to: A set of 4 students between them like only 3 projects?::By Hall's theorem, not all of them can be matched.

## Common mistakes
#flashcards/oc/ch39/mistakes
What is wrong with: "The capacity of a cut includes edges in both directions."::Only edges from the source side to the sink side count.
What is wrong with: "A greedy choice of paths without backward edges always works."::It can get stuck. Backward edges are needed to undo poor choices.
What is wrong with: "The maximum flow is the total capacity of the edges out of the source."::That is only one cut. A smaller cut elsewhere may be the limit.
What is wrong with: "Every edge is full in a maximum flow."::Only the edges across a minimum cut must be full.
What is wrong with: "Raising the capacity of any full edge raises the maximum flow."::It helps only if the edge lies in every minimum cut.

## Sequences
#flashcards/oc/ch39/order
Put in order: One round of Edmonds-Karp::Build or update the residual graph → Run breadth-first search from the source → Stop if the sink was not reached → Trace the path back from the sink → Find the bottleneck of the path → Update forward and backward residual capacities along the path
Put in order: Solving a matching problem with flow::Identify the two groups and the allowed pairs → Add a source and a sink → Give every edge capacity 1 → Run a maximum flow algorithm → Read off the middle edges that carry flow

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
