---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 24
page: "simple"
tags: ["oc/ch24", "oc/simple"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 24"]]})
```

> [!tabs]
> [[24 Source Notes|Source]] **Simple** [[24 Derivations|Proofs]] [[24 Flashcards|Flashcards]] [[24 Practice Questions|Questions]] [[24 Exam Paper|Paper]] [[24 Definitions|Defs]] [[24 Equations|Eqns]] [[23 Simple Notes|◀ 23]] [[25 Simple Notes|25 ▶]]

# 24 · Balanced trees and heaps (simple)

> [!lede]
> Chapter 24 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 24, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 24})
```

> [!oneline] In one sentence
> A tree is quick to search only while it is short and bushy, so balanced trees repair themselves after each change, and heaps keep just enough order to find the smallest item fast.

Think of a phone tree at a club. If each person calls two others, a message reaches a thousand people in about ten rounds. If each person calls only one other, it takes a thousand rounds. A search tree is the same: bushy is fast, a long chain is slow. AVL and red-black trees use small local moves, called rotations, to stay bushy.

A heap is like a hospital waiting room that always knows who is the most urgent. It does not keep everybody in perfect order, because that would be wasted work. It only promises that the most urgent person is at the front.

## Why balance matters (24.1)
- In a [[24 Definitions#Binary search tree|binary search tree]], smaller keys go left and larger keys go right.
- Every operation follows one path from the top, so its cost depends on the height.
- Adding keys in sorted order makes a chain, which is as slow as a list.

## Keeping a tree balanced (24.2-24.3)
- An [[24 Definitions#AVL tree|AVL tree]] lets the two sides of a node differ in height by at most 1.
- A [[24 Definitions#Rotation|rotation]] lifts one node and lowers another without changing the sorted order.
- A [[24 Definitions#Red-black tree|red-black tree]] uses colours and is a little less strict, so updates need fewer repairs.

## Trees for disks (24.4)
- A [[24 Definitions#B-tree|B-tree]] puts hundreds of keys in one node, because reading a block from a disk is slow.
- A few levels are enough for a thousand million keys.
- A full node splits in two and passes its middle key up.

## Heaps (24.5-24.6)
- In a [[24 Definitions#Min-heap|min-heap]] every parent is no larger than its children, so the smallest item is at the top.
- The tree is stored in a plain list, using index arithmetic instead of pointers.
- Building a heap from a full list takes only linear time if you work from the bottom up.

## Common mistakes
- Thinking that a heap is a sorted list. Only the first item is guaranteed.
- Doing one rotation in a zig-zag (LR or RL) case, which needs two.
- Mixing up the index rules for lists that start at 0 and lists that start at 1.

## Links to related chapters
- [[14 Simple Notes|14 · Trees, graphs and pathfinding]]: introduces trees, traversals and Dijkstra's algorithm, which uses a priority queue.
- [[25 Simple Notes|25 · Sorting in depth]]: heap sort is built from the heap in this chapter.
- [[36 Simple Notes|36 · File systems and storage]]: B-trees are designed for block storage.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 24})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 24, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
