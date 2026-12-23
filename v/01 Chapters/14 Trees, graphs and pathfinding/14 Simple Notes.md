---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 14
page: "simple"
tags: ["oc/ch14", "oc/simple"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 14"]]})
```

> [!tabs]
> [[14 Source Notes|Source]] **Simple** [[14 Derivations|Proofs]] [[14 Flashcards|Flashcards]] [[14 Practice Questions|Questions]] [[14 Exam Paper|Paper]] [[14 Definitions|Defs]] [[14 Equations|Eqns]] [[13 Simple Notes|◀ 13]] [[15 Simple Notes|15 ▶]]

# 14 · Trees, graphs and pathfinding (simple)

> [!lede]
> Chapter 14 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 14, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 14})
```

> [!oneline] In one sentence
> A graph is dots joined by lines, and there are neat ways to visit every dot or find the shortest route between two of them.

Think of a map of towns and roads. The towns are the nodes, the roads are the edges, and the lengths of the roads are the weights. A family tree is a special kind of map: there is one person at the top, and there is only one route between any two people.

To explore a maze you can follow one path until you hit a dead end and then go back (depth first). Or you can check everything one step away, then everything two steps away (breadth first). A satnav does something cleverer: it always carries on from the nearest place it knows about, and it can use the direction of the goal to avoid wasted effort.

## Graphs and trees (14.1, 14.2)
- A [[14 Definitions#Weighted graph|weighted graph]] has a number on each edge.
- Store a graph as an [[14 Definitions#Adjacency matrix|adjacency matrix]] (a table) or an [[14 Definitions#Adjacency list|adjacency list]] (neighbours of each node).
- A [[14 Definitions#Tree|tree]] is connected and has no loops.
- In a [[14 Definitions#Binary search tree|binary search tree]], smaller goes left and larger goes right.

## Visiting every node (14.3, 14.4)
- Pre-order: node first. In-order: node in the middle. Post-order: node last.
- [[14 Definitions#Depth-first search|Depth-first]] uses a stack and [[14 Definitions#Breadth-first search|breadth-first]] uses a queue.
- In-order on a binary search tree gives the data in sorted order.

## Shortest paths (14.5, 14.6)
- [[14 Definitions#Dijkstra's algorithm|Dijkstra's algorithm]] always visits the closest unvisited node next.
- [[14 Definitions#A* search|A*]] adds a guess of the distance left, so it heads towards the goal.
- The guess must never be too big, or the answer may be wrong.

## Common mistakes
- Visiting nodes in Dijkstra's algorithm in alphabetical order instead of smallest distance first.
- Forgetting to replace a distance when a shorter route is found.
- Mixing up which traversal uses a stack and which uses a queue.

## Links to related chapters
- [[12 Simple Notes|12 · Data structures]]: stacks and queues are what make the traversals work.
- [[24 Simple Notes|24 · Balanced trees and heaps]]: how to stop a search tree becoming a long chain.
- [[29 Simple Notes|29 · Graph algorithms]]: proves these algorithms correct and adds more of them.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 14})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 14, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
