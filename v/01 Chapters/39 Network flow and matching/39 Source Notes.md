---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 39
page: "source"
tags: ["oc/ch39", "oc/source"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 39"]]})
```

> [!tabs]
> **Source** [[39 Simple Notes|Simple]] [[39 Derivations|Proofs]] [[39 Flashcards|Flashcards]] [[39 Practice Questions|Questions]] [[39 Exam Paper|Paper]] [[39 Definitions|Defs]] [[39 Equations|Eqns]] [[38 Source Notes|◀ 38]] [[40 Source Notes|40 ▶]]

# 39 · Network flow and matching

> [!lede]
> The full notes for chapter 39, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 39 · Source Notes
> Written for this site from read alongside *Algorithms* (Erickson), with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 39, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 39})
```

## Contents
[[#39.1 Flow networks|39.1]] · [[#39.2 Residual graphs and augmenting paths|39.2]] · [[#39.3 Ford-Fulkerson and Edmonds-Karp|39.3]] · [[#39.4 Max-flow min-cut|39.4]] · [[#39.5 Bipartite matching|39.5]] · [[#39.6 Modelling with flows and cuts|39.6]]

## 39.1 Flow networks

> [!sec]- Read 39.1
> A **flow network** is a directed graph in which each edge $(u,v)$ has a capacity $c(u,v) \ge 0$, with a **source** $s$ and a **sink** $t$. Think of pipes, roads or data links. A **flow** $f$ gives each edge a number that obeys two rules:
>
> - **Capacity constraint**: $0 \le f(u,v) \le c(u,v)$ for every edge.
> - **Conservation**: at every vertex except $s$ and $t$, the flow in equals the flow out.
>
> The **value** of the flow, written $\lvert f \rvert$, is the net flow out of the source. By conservation it equals the net flow into the sink. The maximum flow problem asks for a flow of the largest possible value.
>
> This chapter uses one network throughout:
>
> | Edge | s to a | s to b | a to b | a to t | b to t |
> |---|---|---|---|---|---|
> | Capacity | 10 | 8 | 3 | 6 | 12 |
>
> > [!example] Checking a flow
> > Try $f(s,a)=9$, $f(s,b)=8$, $f(a,b)=3$, $f(a,t)=6$, $f(b,t)=11$.
> > Every flow is within its capacity.
> > At $a$: in 9, out $3 + 6 = 9$. At $b$: in $8 + 3 = 11$, out 11.
> > The value is $9 + 8 = 17$, and $6 + 11 = 17$ arrives at $t$.
>
> Several common variations reduce to this form. Many sources are handled by adding one **super-source** joined to each of them with unlimited capacity. A capacity on a vertex is handled by splitting it into an in-vertex and an out-vertex, joined by an edge with that capacity.


## 39.2 Residual graphs and augmenting paths

> [!sec]- Read 39.2
> Pushing flow greedily along any path with room can get stuck, because an early choice may block a better one. The cure is to allow earlier decisions to be undone.
>
> Given a flow $f$, the **residual graph** $G_f$ has, for each edge $(u,v)$:
>
> - a **forward edge** with residual capacity $c(u,v) - f(u,v)$, the room still left;
> - a **backward edge** $(v,u)$ with residual capacity $f(u,v)$, the flow that could be cancelled.
>
> Edges with zero residual capacity are left out. An **augmenting path** is a path from $s$ to $t$ in $G_f$. Its **bottleneck** $b$ is the smallest residual capacity along it. Augmenting adds $b$ to the flow on forward edges and subtracts $b$ on backward edges.
>
> The result is still a flow. No edge exceeds its capacity or falls below zero, by the choice of $b$. At each middle vertex on the path the changes cancel, so conservation still holds. The value rises by exactly $b$.
>
> > [!example] Using a backward edge
> > All four outer edges of a diamond, $s \to a$, $s \to b$, $a \to t$, $b \to t$, have capacity 1, and so does $a \to b$.
> > A poor first choice is $s \to a \to b \to t$, which gives value 1.
> > Now $s \to a$ and $b \to t$ are full, and no ordinary path is left.
> > In the residual graph, $s \to b \to a \to t$ exists, using the backward edge $b \to a$.
> > Augmenting cancels the flow on $a \to b$ and gives value 2, the maximum.


## 39.3 Ford-Fulkerson and Edmonds-Karp

> [!sec]- Read 39.3
> The **Ford-Fulkerson method** starts with zero flow and augments along any path in the residual graph until none is left. With integer capacities each step adds at least 1, so it stops after at most $\lvert f^* \rvert$ steps, where $f^*$ is a maximum flow. Each search costs $O(E)$, giving $O(E \lvert f^* \rvert)$.
>
> That bound depends on the size of the numbers, not only on the size of the graph, so it is **pseudo-polynomial**. Take a diamond with outer capacities of one million and a middle edge of capacity 1. If every path chosen crosses the middle edge, each step adds only 1 and two million steps are needed. With irrational capacities and bad choices, the method may never stop.
>
> **Edmonds-Karp** fixes this by always choosing a path with the fewest edges, found by breadth-first search. It takes $O(VE^2)$ whatever the capacities.
>
> ```python
> from collections import deque
>
> def max_flow(cap, s, t):
>     r = {u: dict(vs) for u, vs in cap.items()}
>     for u in cap:
>         for v in cap[u]:
>             r.setdefault(v, {}).setdefault(u, 0)
>     total = 0
>     while True:
>         parent, q = {s: None}, deque([s])
>         while q and t not in parent:
>             u = q.popleft()
>             for v in r[u]:
>                 if r[u][v] > 0 and v not in parent:
>                     parent[v] = u
>                     q.append(v)
>         if t not in parent:
>             return total, set(parent)
>         path, v = [], t
>         while parent[v] is not None:
>             path.append((parent[v], v))
>             v = parent[v]
>         b = min(r[u][v] for u, v in path)
>         for u, v in path:
>             r[u][v] -= b
>             r[v][u] += b
>         total += b
>
> cap = {"s": {"a": 10, "b": 8}, "a": {"b": 3, "t": 6}, "b": {"t": 12}, "t": {}}
> value, side = max_flow(cap, "s", "t")
> print(value, sorted(side))   # 17 ['a', 's']
> ```
>
> The proof of the bound has two parts. The BFS distance from $s$ to any vertex never decreases as the algorithm runs. Each augmentation saturates at least one edge, and before that edge can be saturated again, the distance to its tail must have grown by at least 2. So each edge is saturated $O(V)$ times, and there are $O(VE)$ augmentations.


## 39.4 Max-flow min-cut

> [!sec]- Read 39.4
> An **s-t cut** splits the vertices into $S$, containing $s$, and $T$, containing $t$. Its **capacity** is the total capacity of the edges from $S$ to $T$. Edges from $T$ back to $S$ are not counted.
>
> All flow must cross any cut, so for every flow and every cut,
> $$\lvert f \rvert = f(S,T) - f(T,S) \le c(S,T).$$
>
> The **max-flow min-cut theorem** says that the largest flow equals the smallest cut. It follows from showing that three statements are equivalent:
>
> 1. $f$ is a maximum flow.
> 2. The residual graph $G_f$ has no augmenting path.
> 3. $\lvert f \rvert = c(S,T)$ for some cut.
>
> (1) gives (2), because an augmenting path would increase the value. (3) gives (1), because no flow exceeds any cut. For (2) to (3), let $S$ be the set of vertices reachable from $s$ in $G_f$. Since $t$ is not reachable, this is a cut. Every edge from $S$ to $T$ must be full, or its end would be reachable. Every edge from $T$ to $S$ must carry zero flow, or its backward edge would make its tail reachable. So the flow across the cut equals its capacity.
>
> > [!example] The minimum cut of the running example
> > At the end, $s \to a$ has 1 unit left, while $s \to b$, $a \to b$ and $a \to t$ are full.
> > Reachable from $s$: $S = \{s, a\}$.
> > Capacity: $c(s,b) + c(a,b) + c(a,t) = 8 + 3 + 6 = 17$, equal to the flow.
>
> The proof is also an algorithm: run any max-flow method, then search the residual graph from $s$. A cut is a **certificate** that the flow cannot be improved.


## 39.5 Bipartite matching

> [!sec]- Read 39.5
> A graph is **bipartite** if its vertices split into $L$ and $R$ with every edge going between them: students and projects, or jobs and machines. A **matching** is a set of edges that share no vertex. We want the largest one.
>
> Reduce it to flow. Add $s$ with an edge to every vertex of $L$, add $t$ with an edge from every vertex of $R$, direct the original edges from $L$ to $R$, and give everything capacity 1. The **integrality theorem** says that if all capacities are integers, some maximum flow has an integer value on every edge, because Ford-Fulkerson only ever adds and subtracts integers. Here every edge then carries 0 or 1. The middle edges that carry 1 form a matching, since each left vertex receives at most 1 and each right vertex sends at most 1. So the maximum matching size equals the maximum flow.
>
> The flow is at most $V$, so Ford-Fulkerson takes $O(VE)$. The special case can be coded directly:
>
> ```python
> prefers = {"Ana": ["db", "ai"], "Ben": ["db"], "Cy": ["ai", "web"], "Di": ["db", "ai"]}
> owner = {}
>
> def assign(p, seen):
>     for x in prefers[p]:
>         if x not in seen:
>             seen.add(x)
>             if x not in owner or assign(owner[x], seen):
>                 owner[x] = p
>                 return True
>     return False
>
> print(sum(assign(p, set()) for p in prefers))   # 3
> ```
>
> Three is the best possible, since there are only three projects. **Hall's theorem** says when all of $L$ can be matched: exactly when every subset $X$ of $L$ has at least $\lvert X \rvert$ neighbours in $R$. The Hopcroft-Karp algorithm improves the time to $O(E\sqrt{V})$ by finding many shortest augmenting paths in each round.


## 39.6 Modelling with flows and cuts

> [!sec]- Read 39.6
> Most of the skill is in seeing the flow or the cut inside a problem.
>
> - **Edge-disjoint paths**: give every edge capacity 1. The maximum flow is the largest number of paths from $s$ to $t$ that share no edge. By the theorem, it equals the fewest edges whose removal separates $s$ from $t$ (Menger's theorem).
> - **Assignment with limits**: a lecturer can supervise 5 projects, so the edge from that lecturer to the sink has capacity 5.
> - **Project selection**: some projects earn profit, some tools cost money, and projects need tools. Join $s$ to each project with its profit, join each tool to $t$ with its cost, and join a project to each tool it needs with unlimited capacity. A minimum cut never cuts an unlimited edge, so it always respects the requirements. The best profit is the sum of the positive profits minus the minimum cut.
> - **Image segmentation**: pixels are vertices, neighbouring pixels are joined by edges with a cost for separating them, and a minimum cut divides foreground from background.
>
> > [!example] Shifts for nurses
> > Three nurses can each work at most 2 shifts, and there are 5 shifts that need one nurse each.
> > Edges: $s$ to each nurse (2), nurse to each shift they can do (1), each shift to $t$ (1).
> > All shifts can be covered exactly when the maximum flow is 5.
>
> To use such a model, prove both directions: every solution of the problem gives a flow of that value, and every integer flow gives a solution.

## Key Terms

[[39 Definitions#Flow network|flow network]], [[39 Definitions#Capacity|capacity]], [[39 Definitions#Flow conservation|flow conservation]], [[39 Definitions#Value of a flow|value of a flow]], [[39 Definitions#Residual graph|residual graph]], [[39 Definitions#Augmenting path|augmenting path]], [[39 Definitions#Bottleneck|bottleneck]], [[39 Definitions#Cut|cut]], [[39 Definitions#Edmonds-Karp|edmonds-karp]], [[39 Definitions#Bipartite graph|bipartite graph]], [[39 Definitions#Matching|matching]], [[39 Definitions#Integrality theorem|integrality theorem]]

## Summary

The most that can flow through a network equals the capacity of its narrowest cut, and many matching problems are flow problems in disguise.

---
Worked problems are in [[39 Practice Questions]] and the chapter paper is [[39 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 39})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 39, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
