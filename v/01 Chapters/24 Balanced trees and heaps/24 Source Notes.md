---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 24
page: "source"
tags: ["oc/ch24", "oc/source"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 24"]]})
```

> [!tabs]
> **Source** [[24 Simple Notes|Simple]] [[24 Derivations|Proofs]] [[24 Flashcards|Flashcards]] [[24 Practice Questions|Questions]] [[24 Exam Paper|Paper]] [[24 Definitions|Defs]] [[24 Equations|Eqns]] [[23 Source Notes|◀ 23]] [[25 Source Notes|25 ▶]]

# 24 · Balanced trees and heaps

> [!lede]
> The full notes for chapter 24, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 24 · Source Notes
> Written for this site from read alongside *Open Data Structures* (Morin) and *Algorithms* (Erickson), with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 24, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 24})
```

## Contents
[[#24.1 Binary search trees and the height problem|24.1]] · [[#24.2 AVL trees and rotations|24.2]] · [[#24.3 Red-black trees|24.3]] · [[#24.4 B-trees|24.4]] · [[#24.5 Binary heaps|24.5]] · [[#24.6 Building a heap in linear time|24.6]]

## 24.1 Binary search trees and the height problem

> [!sec]- Read 24.1
> A **binary search tree** stores keys so that, at every node, all keys in the left subtree are smaller and all keys in the right subtree are larger. This is the **search-tree invariant**, and it means that one comparison at a node rules out a whole subtree.
>
> Search, insert and delete each follow one path down from the root, so they cost $O(h)$, where $h$ is the height. In this chapter the **height of a tree** is the number of edges on the longest path from the root to a leaf, so one node has height 0 and an empty tree has height $-1$.
>
> Deletion has three cases. A leaf is removed. A node with one child is replaced by that child. A node with two children takes the key of its **in-order successor**, which is the smallest key in its right subtree, and the successor's old node is then deleted. That node has no left child, so this is an easy case.
>
> The trouble is that $h$ depends on the insertion order. A tree with $n$ nodes has height at least $\lfloor \log_2 n \rfloor$, but it can be as bad as $n-1$.
>
> ```python
> def insert(t, k):                 # a tree is None or [left, key, right]
>     if t is None: return [None, k, None]
>     if k < t[1]: t[0] = insert(t[0], k)
>     elif k > t[1]: t[2] = insert(t[2], k)
>     return t
>
> def height(t): return -1 if t is None else 1 + max(height(t[0]), height(t[2]))
> def inorder(t): return [] if t is None else inorder(t[0]) + [t[1]] + inorder(t[2])
>
> for order in ([4, 2, 6, 1, 3, 5, 7], [1, 2, 3, 4, 5, 6, 7]):
>     t = None
>     for k in order: t = insert(t, k)
>     print(height(t), inorder(t))
> # 2 [1, 2, 3, 4, 5, 6, 7]
> # 6 [1, 2, 3, 4, 5, 6, 7]
> ```
>
> Both trees give the same sorted list, but sorted insertion produced a chain. If keys arrive in random order the expected height is $O(\log n)$, but real data is often nearly sorted, so we want a guarantee.


## 24.2 AVL trees and rotations

> [!sec]- Read 24.2
> An **AVL tree** is a binary search tree in which the heights of the two subtrees of every node differ by at most 1. The **balance factor** of a node is the height of its left subtree minus the height of its right subtree, so an AVL tree allows only $-1$, $0$ and $+1$.
>
> A **tree rotation** changes the shape of a tree in $O(1)$ time without changing the in-order sequence. In a right rotation at $y$, its left child $x$ moves up, $y$ becomes the right child of $x$, and the old right subtree of $x$ becomes the left subtree of $y$. Those moved keys lie between $x$ and $y$, so the search-tree invariant still holds.
>
> After an insertion, walk back up to the first node whose balance factor is $\pm 2$. There are four cases, named after the first two steps from that node towards the new key.
>
> | Case | Shape | Fix |
> |---|---|---|
> | LL | left, then left | rotate right at the node |
> | RR | right, then right | rotate left at the node |
> | LR | left, then right | rotate left at the child, then right at the node |
> | RL | right, then left | rotate right at the child, then left at the node |
>
> One single or double rotation restores the old height of that subtree, so an insertion never needs a second fix higher up. A deletion can shorten the subtree, so it may need a fix at every level, which is still $O(\log n)$.
>
> > [!example] Inserting 30, 10, 20 into an empty AVL tree
> > After 30 and 10, the root 30 has balance factor $0-(-1)=1$. This is allowed.
> > Inserting 20 puts it to the right of 10. Node 30 now has left height 1 and right height $-1$, so its balance factor is 2.
> > The path from 30 to 20 is left then right, so this is the LR case.
> > Rotate left at 10: 20 moves above 10. Rotate right at 30: 20 moves above 30.
> > The result has root 20 with children 10 and 30, and height 1.
>
> Why is the height logarithmic? Let $N(h)$ be the fewest nodes in an AVL tree of height $h$. Such a tree has a root, one subtree of height $h-1$ and one of height $h-2$, so $N(h)=N(h-1)+N(h-2)+1$ with $N(0)=1$ and $N(1)=2$. This grows like the Fibonacci numbers, which gives $h < 1.45\log_2(n+2)$.


## 24.3 Red-black trees

> [!sec]- Read 24.3
> A **red-black tree** relaxes the balance rule and stores one colour bit per node instead of a height. Missing children are treated as black leaves called NIL. The rules are:
>
> 1. Every node is red or black.
> 2. The root is black.
> 3. Every NIL leaf is black.
> 4. A red node has no red child.
> 5. For each node, every path from it down to a NIL leaf contains the same number of black nodes.
>
> The number in rule 5, not counting the node itself, is the **black-height** of the node. Rules 4 and 5 together limit the shape. The shortest possible path is all black. The longest alternates red and black, so no path is more than twice as long as any other. A subtree with black-height $b$ holds at least $2^b-1$ keys, and at least half of the nodes on any path are black, so a tree with $n$ keys has height at most $2\log_2(n+1)$.
>
> A new key is inserted as a red node, because a black node would break rule 5 on every path through it. The only rule that may then fail is a **red-red violation** (or a red root). If the new node's uncle is red, recolour the parent and uncle black and the grandparent red, then continue from the grandparent. If the uncle is black, one or two rotations and a recolouring finish the job.
>
> An AVL tree is shorter, so searching is a little faster. A red-black tree needs at most 2 rotations per insertion and 3 per deletion, so it does less restructuring when updates are common. Many standard library maps use red-black trees. Python's `dict` is a hash table and keeps no sorted order.
>
> > [!example] Counting black nodes
> > A red-black tree has root 20 (black), children 10 (red) and 30 (black), and 10 has children 5 and 15 (both black).
> > Path 20, 10, 5, NIL: the black nodes after 20 are 5 and NIL, so 2.
> > Path 20, 30, NIL: the black nodes after 20 are 30 and NIL, so 2.
> > The counts agree and the only red node, 10, has black children, so all the rules hold. The black-height of the root is 2.


## 24.4 B-trees

> [!sec]- Read 24.4
> A binary tree is a poor fit for a disk or SSD, because each node visited may cost one slow block transfer. A **B-tree** makes each node as large as one block, so a node holds many keys and has many children. The tree is then very shallow.
>
> In a B-tree of **minimum degree** $t \ge 2$:
>
> - every node has at most $2t-1$ keys;
> - every node except the root has at least $t-1$ keys;
> - an internal node with $k$ sorted keys has exactly $k+1$ children, and the keys separate the ranges of the children;
> - all leaves are at the same depth.
>
> A search does a binary search inside the node and then moves to one child, so it reads $O(\log_t n)$ blocks. With $n$ keys the height satisfies $h \le \log_t \frac{n+1}{2}$. With $t=500$ and a thousand million keys, $h$ is at most 3, so a search reads at most 4 blocks.
>
> To insert, go to the correct leaf and add the key there. If a node is full, a **node split** moves its median key up into the parent and leaves two nodes of $t-1$ keys each. When the root splits, a new root is created. This is the only way that the height grows, so the tree grows at the top and the leaves always stay level.
>
> Databases and file systems usually use a **B+ tree**, a variant that keeps all records in the leaves and links the leaves in order. Internal nodes then hold only separator keys, which raises the branching factor, and range queries simply follow the leaf links.


## 24.5 Binary heaps

> [!sec]- Read 24.5
> Sometimes we need only the smallest item, not a full sorted order. A **priority queue** supports inserting an item and removing the one with the smallest key. A **binary heap** implements it with a tree that has two properties:
>
> - shape: it is a **complete binary tree**, with every level full except perhaps the last, which is filled from the left;
> - order: in a **min-heap**, each node's key is less than or equal to the keys of its children.
>
> The shape property means that no pointers are needed. Store the tree level by level in a list. With the root at index 0, the children of index $i$ are at $2i+1$ and $2i+2$, and the parent is at $\lfloor (i-1)/2 \rfloor$.
>
> To insert, append the new item and **sift up**: swap it with its parent while it is smaller. To remove the minimum, take the root, move the last item to the root and **sift down**: swap it with its smaller child while that child is smaller. The height is $\lfloor \log_2 n \rfloor$, so both operations are $O(\log n)$. Reading the minimum is $O(1)$.
>
> ```python
> def push(h, x):
>     h.append(x)
>     i = len(h) - 1
>     while i > 0 and h[i] < h[(i - 1) // 2]:
>         p = (i - 1) // 2
>         h[i], h[p] = h[p], h[i]
>         i = p
>
> h = []
> for x in [5, 3, 8, 1, 4]:
>     push(h, x)
>     print(h)
> # [5]
> # [3, 5]
> # [3, 5, 8]
> # [1, 3, 8, 5]
> # [1, 3, 8, 5, 4]
> ```
>
> A heap is not sorted, and siblings have no fixed order. Finding an arbitrary key, or the largest key in a min-heap, takes $O(n)$ time. Python's `heapq` module provides a min-heap on an ordinary list.


## 24.6 Building a heap in linear time

> [!sec]- Read 24.6
> Pushing $n$ items one at a time can cost $\Theta(n\log n)$. For example, items in decreasing order pushed into a min-heap each travel all the way up.
>
> There is a better way, called **bottom-up heap construction**. Put the items in the list in any order. The leaves, at indices $\lfloor n/2 \rfloor$ to $n-1$, are already heaps of one item. Then sift down each remaining index from $\lfloor n/2 \rfloor - 1$ back to 0. When index $i$ is processed, both of its subtrees are already heaps, so one sift down makes the whole subtree at $i$ a heap. That statement is the loop invariant, and at $i=0$ it says that the whole list is a heap.
>
> ```python
> def sift_down(h, i, n):
>     while 2 * i + 1 < n:
>         c = 2 * i + 1
>         if c + 1 < n and h[c + 1] < h[c]: c += 1
>         if h[i] <= h[c]: return
>         h[i], h[c] = h[c], h[i]
>         i = c
>
> def build_heap(h):
>     for i in range(len(h) // 2 - 1, -1, -1):
>         sift_down(h, i, len(h))
>
> a = [9, 4, 7, 1, 8, 2]
> build_heap(a)
> print(a)      # [1, 4, 2, 9, 8, 7]
> ```
>
> The cost looks like $O(n \log n)$, but most nodes are near the bottom, where the distance to fall is short. There are at most $\lceil n/2^{h+1} \rceil$ nodes of height $h$, and each costs $O(h)$. The total is
> $$\sum_{h=0}^{\lfloor \log_2 n \rfloor} \left\lceil \frac{n}{2^{h+1}} \right\rceil O(h) = O\!\left(n\sum_{h\ge 0}\frac{h}{2^h}\right) = O(n),$$
> because $\sum_{h\ge0} h/2^h = 2$. Pushing is worse because then the many leaves at the bottom may each travel the full height.
>
> Building in $O(n)$ matters when only a few items are needed. The $k$ smallest of $n$ items can be found in $O(n + k\log n)$ time, without sorting them all.

## Key Terms

[[24 Definitions#Binary search tree|binary search tree]], [[24 Definitions#Height|height]], [[24 Definitions#Balance factor|balance factor]], [[24 Definitions#AVL tree|avl tree]], [[24 Definitions#Rotation|rotation]], [[24 Definitions#Red-black tree|red-black tree]], [[24 Definitions#Black-height|black-height]], [[24 Definitions#B-tree|b-tree]], [[24 Definitions#Minimum degree|minimum degree]], [[24 Definitions#Priority queue|priority queue]], [[24 Definitions#Complete binary tree|complete binary tree]], [[24 Definitions#Min-heap|min-heap]], [[24 Definitions#Sift down|sift down]]

## Summary

Search trees stay fast only if their height stays logarithmic, and heaps give the smallest item quickly by keeping a much weaker order.

---
Worked problems are in [[24 Practice Questions]] and the chapter paper is [[24 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 24})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 24, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
