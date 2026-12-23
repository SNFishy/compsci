---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 39
page: "questions"
tags: ["oc/ch39", "oc/questions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 39"]]})
```

> [!tabs]
> [[39 Source Notes|Source]] [[39 Simple Notes|Simple]] [[39 Derivations|Proofs]] [[39 Flashcards|Flashcards]] **Questions** [[39 Exam Paper|Paper]] [[39 Definitions|Defs]] [[39 Equations|Eqns]] [[38 Practice Questions|◀ 38]] [[40 Practice Questions|40 ▶]]

# 39 · Practice Questions

> [!lede]
> 29 questions for chapter 39

> [!about]- How this page works
> 15 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 39})
```

> [!list]- Show all 29 questions as one long list (for searching or printing)
> ### Question 39-1
> Define an augmenting path and state how its bottleneck is found. [2]
>
> > [!mine]- Mark scheme
> > - a path from the source to the sink in the residual graph ✓
> > - the bottleneck is the smallest residual capacity on the path ✓
>
>
> ### Question 39-2
> Explain how to show that a given flow is a maximum flow. [3]
>
> > [!mine]- Mark scheme
> > - find the set of vertices reachable from the source in the residual graph ✓
> > - the sink is not in it, so it defines a cut ✓
> > - the capacity of the cut equals the value of the flow, and no flow can exceed a cut ✓
>
>
> ### Question 39-3
> Compare Ford-Fulkerson with arbitrary paths and Edmonds-Karp. [3]
>
> > [!mine]- Mark scheme
> > - both repeatedly augment along paths in the residual graph ✓
> > - with arbitrary paths the number of steps can depend on the value of the flow ✓
> > - Edmonds-Karp uses shortest paths found by BFS, giving O(VE squared) whatever the capacities ✓
>
>
> ### Question 39-4
> Describe how to use maximum flow to find a largest bipartite matching. [4]
>
> > [!mine]- Mark scheme
> > - add a source joined to every left vertex and a sink joined from every right vertex ✓
> > - direct the original edges from left to right ✓
> > - give every edge capacity 1 ✓
> > - find a maximum integer flow, and take the middle edges that carry 1 ✓
>
>
> ### Question 39-5
> Why does the residual graph contain backward edges? [3]
>
> > [!mine]- Model answer
> > They allow flow sent earlier to be cancelled and sent another way, so a poor early choice does not block the maximum.
>
>
> ### Question 39-6
> Why can no flow exceed the capacity of any cut? [2]
>
> > [!mine]- Model answer
> > All flow from source to sink must cross from S to T, and the edges that cross can carry at most their total capacity.
>
>
> ### Question 39-7
> Why can Ford-Fulkerson be slow with large capacities? [3]
>
> > [!mine]- Model answer
> > The number of augmentations depends on the flow value, and badly chosen paths may add only one unit each time.
>
>
> ### Question 39-8
> Why does a maximum flow in the unit-capacity network give a valid matching? [3]
>
> > [!mine]- Model answer
> > By integrality each edge carries 0 or 1. Each left vertex receives at most one unit and each right vertex passes on at most one, so no vertex is used twice.
>
>
> ### Question 39-9
> True or false? Every flow network has exactly one maximum flow. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** The maximum value is unique, but several flows may reach it.
>
>
> ### Question 39-10
> True or false? If no augmenting path exists, the flow is maximum. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** This is one part of the max-flow min-cut theorem.
>
>
> ### Question 39-11
> True or false? A minimum cut contains only edges that are full in a maximum flow. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** The flow across the cut equals its capacity, so every edge from S to T is saturated.
>
>
> ### Question 39-12
> True or false? A full edge is always part of a minimum cut. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** An edge may be full in one maximum flow without lying on any minimum cut.
>
>
> ### Question 39-13
> True or false? With integer capacities, Ford-Fulkerson always finds an integer flow. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** It starts at zero and adds integer bottlenecks.
>
>
> ### Question 39-14
> True or false? The bound O(E times the flow value) is polynomial in the input size. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Capacities are written in binary, so the flow value can be exponential in the number of input bits.
>
>
> ### Question 39-15
> True or false? A network with several sources can be solved with the same algorithm. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Add a super-source joined to each of them with unlimited capacity.
>
>
> ### Question 39-16
> A flow network has these edges and capacities: s to a: 13, s to b: 12, a to b: 3, a to c: 4, a to d: 4, b to c: 4, c to d: 3, c to t: 3, d to t: 14. Find the value of the maximum flow from s to t. [4]
>
> > [!mine]- Worked answer
> > Augment along s, a, c, t by 3.
> > Augment along s, a, d, t by 4.
> > Augment along s, a, c, d, t by 1.
> > Augment along s, b, c, d, t by 2.
> > No more augmenting paths. The set reachable from s is a, b, c, s, a cut of capacity 3 + 4 + 3 = 10.
> > The maximum flow is 10.
> > **Answer: $10$**
>
>
> ### Question 39-17
> A flow network has these edges and capacities: s to a: 11, s to b: 5, a to b: 2, a to c: 7, b to c: 6, b to t: 13, c to t: 5. It has exactly one minimum cut (S, T). List the vertices in S, the side containing s, in alphabetical order. [3]
>
> > [!mine]- Worked answer
> > The maximum flow is 12.
> > In the final residual graph, find every vertex that can be reached from s.
> > S is a, c, s, with cut capacity 12.
> > **Answer: $\texttt{a,\ c,\ s}$**
>
>
> ### Question 39-18
> A flow network has these edges and capacities: s to a: 12, s to b: 6, a to b: 9, a to t: 4, b to a: 6, b to t: 11. What is the capacity of the cut with S = {a, s} and T = {b, t}? [2]
>
> > [!mine]- Worked answer
> > Edges from S to T: a to b (9), a to t (4), s to b (6).
> > Edges from T to S are not counted: b to a.
> > Capacity: 9 + 4 + 6 = 19.
> > **Answer: $19$**
>
>
> ### Question 39-19
> Some edges of a network are given as flow/capacity: s to d: 12/15; c to d: 5/10; c to b: 12/19; b to t: 12/16. By how much can the flow be increased along the residual path s, d, c, b, t? [3]
>
> > [!mine]- Worked answer
> > The step from d to c uses a backward edge, whose residual capacity is the flow 5.
> > For forward edges the residual capacity is capacity minus flow.
> > Residuals along the path: 3, 5, 7, 4.
> > The bottleneck is the smallest: 3.
> > **Answer: $3$**
>
>
> ### Question 39-20
> Edmonds-Karp is run on this network, searching neighbours in alphabetical order: s to a: 9, s to b: 3, a to b: 2, a to d: 8, a to t: 5, b to d: 6, c to t: 8, d to t: 5. List the amount added by each augmenting path, in order. [4]
>
> > [!mine]- Worked answer
> > Path s, a, t: bottleneck 5.
> > Path s, a, d, t: bottleneck 4.
> > Path s, b, d, t: bottleneck 1.
> > Amounts: 5, 4, 1.
> > **Answer: $\texttt{5,\ 4,\ 1}$**
>
>
> ### Question 39-21
> Each worker can do these jobs: Ana: 3; Ben: 2; Cy: 2, 4; Dee: 1; Eli: 2, 4, 5. Each worker takes at most one job and each job at most one worker. What is the size of the largest matching? [3]
>
> > [!mine]- Worked answer
> > One largest matching: Dee with 1, Ben with 2, Ana with 3, Cy with 4, Eli with 5.
> > Every worker is matched, so it cannot be larger.
> > The maximum matching has size 5.
> > **Answer: $5$**
>
>
> ### Question 39-22
> A flow network has these edges and capacities: s to a: 3, s to b: 12, a to b: 6, a to c: 2, b to c: 5, b to t: 7, c to t: 10. Find the value of the maximum flow from s to t. [4]
>
> > [!mine]- Worked answer
> > Augment along s, b, t by 7.
> > Augment along s, a, c, t by 2.
> > Augment along s, b, c, t by 5.
> > No more augmenting paths. The set reachable from s is a, b, s, a cut of capacity 7 + 2 + 5 = 14.
> > The maximum flow is 14.
> > **Answer: $14$**
>
>
> ### Question 39-23
> A flow network has these edges and capacities: s to a: 9, s to b: 9, s to c: 6, a to b: 6, a to c: 3, a to d: 4, a to t: 13, b to d: 2, c to t: 10, d to t: 8. It has exactly one minimum cut (S, T). List the vertices in S, the side containing s, in alphabetical order. [3]
>
> > [!mine]- Worked answer
> > The maximum flow is 17.
> > In the final residual graph, find every vertex that can be reached from s.
> > S is b, s, with cut capacity 17.
> > **Answer: $\texttt{b,\ s}$**
>
>
> ### Question 39-24
> A flow network has these edges and capacities: s to a: 3, s to b: 13, s to c: 7, s to d: 5, a to b: 3, a to c: 7, a to d: 3, b to a: 7, b to d: 4, c to d: 2, c to t: 4, d to t: 13. What is the capacity of the cut with S = {a, b, c, s} and T = {d, t}? [2]
>
> > [!mine]- Worked answer
> > Edges from S to T: a to d (3), b to d (4), c to d (2), c to t (4), s to d (5).
> > There are no edges from T to S to ignore.
> > Capacity: 3 + 4 + 2 + 4 + 5 = 18.
> > **Answer: $18$**
>
>
> ### Question 39-25
> Some edges of a network are given as flow/capacity: s to b: 2/6; b to d: 5/7; a to d: 3/6; a to t: 6/18. By how much can the flow be increased along the residual path s, b, d, a, t? [3]
>
> > [!mine]- Worked answer
> > The step from d to a uses a backward edge, whose residual capacity is the flow 3.
> > For forward edges the residual capacity is capacity minus flow.
> > Residuals along the path: 4, 2, 3, 12.
> > The bottleneck is the smallest: 2.
> > **Answer: $2$**
>
>
> ### Question 39-26
> Edmonds-Karp is run on this network, searching neighbours in alphabetical order: s to a: 12, s to b: 13, s to c: 4, a to c: 6, b to t: 6, c to t: 12. List the amount added by each augmenting path, in order. [4]
>
> > [!mine]- Worked answer
> > Path s, b, t: bottleneck 6.
> > Path s, c, t: bottleneck 4.
> > Path s, a, c, t: bottleneck 6.
> > Amounts: 6, 4, 6.
> > **Answer: $\texttt{6,\ 4,\ 6}$**
>
>
> ### Question 39-27
> Each worker can do these jobs: Ana: 1; Ben: 1, 5; Cy: 1, 3; Dee: 1; Eli: 2. Each worker takes at most one job and each job at most one worker. What is the size of the largest matching? [3]
>
> > [!mine]- Worked answer
> > One largest matching: Ana with 1, Eli with 2, Cy with 3, Ben with 5.
> > Ana, Dee can do only job 1 between them, so at least 1 of the workers must be left out.
> > The maximum matching has size 4.
> > **Answer: $4$**
>
>
> ### Question 39-28
> A flow network has these edges and capacities: s to a: 5, s to b: 11, a to c: 5, b to t: 8, c to t: 3. Find the value of the maximum flow from s to t. [4]
>
> > [!mine]- Worked answer
> > Augment along s, b, t by 8.
> > Augment along s, a, c, t by 3.
> > No more augmenting paths. The set reachable from s is a, b, c, s, a cut of capacity 8 + 3 = 11.
> > The maximum flow is 11.
> > **Answer: $11$**
>
>
> ### Question 39-29
> A flow network has these edges and capacities: s to a: 7, s to b: 12, a to b: 3, a to t: 4, b to t: 6. It has exactly one minimum cut (S, T). List the vertices in S, the side containing s, in alphabetical order. [3]
>
> > [!mine]- Worked answer
> > The maximum flow is 10.
> > In the final residual graph, find every vertex that can be reached from s.
> > S is a, b, s, with cut capacity 10.
> > **Answer: $\texttt{a,\ b,\ s}$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
