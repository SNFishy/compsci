---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 29
page: "simple"
tags: ["oc/ch29", "oc/simple"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 29"]]})
```

> [!tabs]
> [[29 Source Notes|Source]] **Simple** [[29 Derivations|Proofs]] [[29 Flashcards|Flashcards]] [[29 Practice Questions|Questions]] [[29 Exam Paper|Paper]] [[29 Definitions|Defs]] [[29 Equations|Eqns]] [[28 Simple Notes|◀ 28]] [[30 Simple Notes|30 ▶]]

# 29 · Graph algorithms (simple)

> [!lede]
> Chapter 29 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 29, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 29})
```

> [!oneline] In one sentence
> Many different questions about networks can be answered by visiting the points in the right order and keeping the best route found so far.

Drop a stone in a pond and the ripple reaches near things first, then far things. Breadth-first search works like that ripple. Depth-first search is more like exploring a cave with a ball of string: keep going until you are stuck, then follow the string back to the last choice.

Finding a cheapest route is like improving a rumour. At first you know only a rough price for each city. Each time you hear of a cheaper way through a neighbour, you update your list. When no update helps, the list is right.

## Two ways to search (29.1-29.2)
- [[29 Definitions#Breadth-first search|Breadth-first search]] uses a queue and finds the fewest steps.
- [[29 Definitions#Depth-first search|Depth-first search]] uses a stack (or recursion) and is good at finding cycles.
- Both look at every vertex and edge once, so they are fast.

## Order and groups (29.3)
- A [[29 Definitions#Topological order|topological order]] puts tasks in a line so that nothing comes before something it needs.
- It exists only when there is no cycle.
- [[29 Definitions#Strongly connected component|Strongly connected components]] are groups in which you can travel from any point to any other and back.

## Joining everything cheaply (29.4)
- A [[29 Definitions#Minimum spanning tree|minimum spanning tree]] connects all points with the least total cost.
- Kruskal takes the cheapest safe edge anywhere, and Prim grows one tree outwards.

## Cheapest routes (29.5-29.6)
- Dijkstra is fast but needs weights that are not negative.
- Bellman-Ford copes with negative weights and spots negative cycles.
- Floyd-Warshall finds the distances between all pairs.

## Common mistakes
- Using BFS on a weighted graph to find the cheapest path.
- Thinking that a minimum spanning tree contains the shortest path between every two points.
- Putting the `k` loop inside the others in Floyd-Warshall.

## Links to related chapters
- [[14 Simple Notes|14 · Trees, graphs and pathfinding]]: Dijkstra's algorithm and A* at A-level.
- [[30 Simple Notes|30 · Greedy algorithms]]: Kruskal, Prim and Dijkstra are all greedy.
- [[31 Simple Notes|31 · Dynamic programming]]: Bellman-Ford and Floyd-Warshall are dynamic programs.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 29})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 29, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
