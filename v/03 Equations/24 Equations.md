---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 24
page: "eqns"
tags: ["oc/ch24", "oc/equations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 24"]]})
```

> [!tabs]
> [[24 Source Notes|Source]] [[24 Simple Notes|Simple]] [[24 Derivations|Proofs]] [[24 Flashcards|Flashcards]] [[24 Practice Questions|Questions]] [[24 Exam Paper|Paper]] [[24 Definitions|Defs]] **Eqns** [[23 Equations|◀ 23]] [[25 Equations|25 ▶]]

# 24 · Equations

> [!hero] Chapter 24: Balanced trees and heaps

> [!lede]
> Chapter 24: Balanced trees and heaps

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Heap index rules (root at index 0)
$$ \text{left}(i)=2i+1,\quad \text{right}(i)=2i+2,\quad \text{parent}(i)=\left\lfloor \frac{i-1}{2} \right\rfloor $$
where $i$ = index of a node in the list
Use when moving up or down a heap stored in a list whose first index is 0.

### Fewest nodes in an AVL tree
$$ N(h)=N(h-1)+N(h-2)+1,\quad N(0)=1,\ N(1)=2 $$
where $N(h)$ = fewest nodes in an AVL tree of height $h$, $h$ = height in edges
Use when bounding the height of an AVL tree or checking whether a height is possible for a given number of nodes.

### Height of a red-black tree
$$ h \le 2\log_2(n+1) $$
where $h$ = height, $n$ = number of keys
Use for the worst-case search cost of a red-black tree.

### Height of a B-tree
$$ h \le \log_t \frac{n+1}{2} $$
where $h$ = height in edges, $t$ = minimum degree, $n$ = number of keys
Use when estimating the number of block reads: at most $h+1$ per search.

### Cost of building a heap
$$ \sum_{h\ge 0} \frac{n}{2^{h+1}}\cdot h = n $$
where $n$ = number of items, $h$ = height of a node above the lowest level
Use for showing that bottom-up heap construction takes $O(n)$ time.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
