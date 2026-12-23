---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 24
page: "defs"
tags: ["oc/ch24", "oc/definitions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 24"]]})
```

> [!tabs]
> [[24 Source Notes|Source]] [[24 Simple Notes|Simple]] [[24 Derivations|Proofs]] [[24 Flashcards|Flashcards]] [[24 Practice Questions|Questions]] [[24 Exam Paper|Paper]] **Defs** [[24 Equations|Eqns]] [[23 Definitions|◀ 23]] [[25 Definitions|25 ▶]]

# 24 · Definitions

> [!hero] Chapter 24: Balanced trees and heaps

> [!lede]
> Chapter 24: Balanced trees and heaps

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Binary search tree
A binary tree in which every key in a node's left subtree is smaller than the node's key and every key in its right subtree is larger.

### Height
The number of edges on the longest path from the root to a leaf.

### Balance factor
The height of a node's left subtree minus the height of its right subtree.

### AVL tree
A binary search tree in which every balance factor is -1, 0 or 1.

### Rotation
A constant-time change of shape that swaps a parent-child relationship while keeping the in-order sequence.

### Red-black tree
A binary search tree with coloured nodes, no red node with a red child, and equal numbers of black nodes on all paths from a node to its NIL leaves.

### Black-height
The number of black nodes on any path from a node down to a NIL leaf, not counting the node itself.

### B-tree
A balanced search tree with many keys per node and all leaves at the same depth, designed for block storage.

### Minimum degree
The parameter t of a B-tree, which fixes that non-root nodes hold from t-1 to 2t-1 keys.

### Priority queue
An abstract data type that supports inserting items and removing the item with the smallest (or largest) key.

### Complete binary tree
A binary tree in which every level is full except possibly the last, which is filled from the left.

### Min-heap
A complete binary tree in which each node's key is less than or equal to its children's keys.

### Sift down
Repeatedly swapping an item with its smaller child until the min-heap order holds.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
