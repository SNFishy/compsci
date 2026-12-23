---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 24
page: "flashcards"
tags: ["oc/ch24", "oc/flashcards"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 24"]]})
```

> [!tabs]
> [[24 Source Notes|Source]] [[24 Simple Notes|Simple]] [[24 Derivations|Proofs]] **Flashcards** [[24 Practice Questions|Questions]] [[24 Exam Paper|Paper]] [[24 Definitions|Defs]] [[24 Equations|Eqns]] [[23 Flashcards|◀ 23]] [[25 Flashcards|25 ▶]]

# 24 · Flashcards

> [!lede]
> 85 flashcards for chapter 24. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch24/definitions
Define: Binary search tree::A binary tree in which every key in a node's left subtree is smaller than the node's key and every key in its right subtree is larger.
Define: Height::The number of edges on the longest path from the root to a leaf.
Define: Balance factor::The height of a node's left subtree minus the height of its right subtree.
Define: AVL tree::A binary search tree in which every balance factor is -1, 0 or 1.
Define: Rotation::A constant-time change of shape that swaps a parent-child relationship while keeping the in-order sequence.
Define: Red-black tree::A binary search tree with coloured nodes, no red node with a red child, and equal numbers of black nodes on all paths from a node to its NIL leaves.
Define: Black-height::The number of black nodes on any path from a node down to a NIL leaf, not counting the node itself.
Define: B-tree::A balanced search tree with many keys per node and all leaves at the same depth, designed for block storage.
Define: Minimum degree::The parameter t of a B-tree, which fixes that non-root nodes hold from t-1 to 2t-1 keys.
Define: Priority queue::An abstract data type that supports inserting items and removing the item with the smallest (or largest) key.
Define: Complete binary tree::A binary tree in which every level is full except possibly the last, which is filled from the left.
Define: Min-heap::A complete binary tree in which each node's key is less than or equal to its children's keys.
Define: Sift down::Repeatedly swapping an item with its smaller child until the min-heap order holds.

## Name the term
#flashcards/oc/ch24/terms
Which term means: A binary tree in which every key in a node's left subtree is smaller than the node's key and every key in its right subtree is larger.::Binary search tree
Which term means: The number of edges on the longest path from the root to a leaf.::Height
Which term means: The height of a node's left subtree minus the height of its right subtree.::Balance factor
Which term means: A binary search tree in which every balance factor is -1, 0 or 1.::AVL tree
Which term means: A constant-time change of shape that swaps a parent-child relationship while keeping the in-order sequence.::Rotation
Which term means: A binary search tree with coloured nodes, no red node with a red child, and equal numbers of black nodes on all paths from a node to its NIL leaves.::Red-black tree
Which term means: The number of black nodes on any path from a node down to a NIL leaf, not counting the node itself.::Black-height
Which term means: A balanced search tree with many keys per node and all leaves at the same depth, designed for block storage.::B-tree
Which term means: The parameter t of a B-tree, which fixes that non-root nodes hold from t-1 to 2t-1 keys.::Minimum degree
Which term means: An abstract data type that supports inserting items and removing the item with the smallest (or largest) key.::Priority queue
Which term means: A binary tree in which every level is full except possibly the last, which is filled from the left.::Complete binary tree
Which term means: A complete binary tree in which each node's key is less than or equal to its children's keys.::Min-heap
Which term means: Repeatedly swapping an item with its smaller child until the min-heap order holds.::Sift down

## Equations
#flashcards/oc/ch24/equations
State the formula for: Heap index rules (root at index 0)::$\text{left}(i)=2i+1,\quad \text{right}(i)=2i+2,\quad \text{parent}(i)=\left\lfloor \frac{i-1}{2} \right\rfloor$
In $\text{left}(i)=2i+1,\quad \text{right}(i)=2i+2,\quad \text{parent}(i)=\left\lfloor \frac{i-1}{2} \right\rfloor$, what does each symbol mean?::$i$ = index of a node in the list
When do you use: Heap index rules (root at index 0)?::Use when moving up or down a heap stored in a list whose first index is 0.
State the formula for: Fewest nodes in an AVL tree::$N(h)=N(h-1)+N(h-2)+1,\quad N(0)=1,\ N(1)=2$
In $N(h)=N(h-1)+N(h-2)+1,\quad N(0)=1,\ N(1)=2$, what does each symbol mean?::$N(h)$ = fewest nodes in an AVL tree of height $h$, $h$ = height in edges
When do you use: Fewest nodes in an AVL tree?::Use when bounding the height of an AVL tree or checking whether a height is possible for a given number of nodes.
State the formula for: Height of a red-black tree::$h \le 2\log_2(n+1)$
In $h \le 2\log_2(n+1)$, what does each symbol mean?::$h$ = height, $n$ = number of keys
When do you use: Height of a red-black tree?::Use for the worst-case search cost of a red-black tree.
State the formula for: Height of a B-tree::$h \le \log_t \frac{n+1}{2}$
In $h \le \log_t \frac{n+1}{2}$, what does each symbol mean?::$h$ = height in edges, $t$ = minimum degree, $n$ = number of keys
When do you use: Height of a B-tree?::Use when estimating the number of block reads: at most $h+1$ per search.
State the formula for: Cost of building a heap::$\sum_{h\ge 0} \frac{n}{2^{h+1}}\cdot h = n$
In $\sum_{h\ge 0} \frac{n}{2^{h+1}}\cdot h = n$, what does each symbol mean?::$n$ = number of items, $h$ = height of a node above the lowest level
When do you use: Cost of building a heap?::Use for showing that bottom-up heap construction takes $O(n)$ time.

## Key facts
#flashcards/oc/ch24/facts
What does the cost of a BST operation depend on?::The height of the tree, because each operation follows one path from the root.
What insertion order gives the worst BST?::Sorted (or reverse sorted) order, which gives a chain of height n - 1.
What balance factors does an AVL tree allow?::-1, 0 and 1.
How do you fix an LR case in an AVL tree?::Rotate left at the left child, then rotate right at the unbalanced node.
What colour is a new node in a red-black tree, and why?::Red, because a black node would change the number of black nodes on some paths.
Why do B-tree nodes hold many keys?::So that one slow block read rules out many keys and the tree is very shallow.
How does a B-tree get taller?::The root splits and a new root is created above it.
Where is the smallest item in a min-heap?::At the root, index 0.
In a heap stored from index 0, where are the children of index i?::At 2i + 1 and 2i + 2.
How long does building a heap from n unsorted items take, bottom up?::O(n).
How long does it take to find the largest item in a min-heap?::O(n), because it could be any of the leaves.

## Explain why
#flashcards/oc/ch24/why
Why does a rotation keep a binary search tree valid?::The subtree that changes parent holds keys between the two rotated keys, so it can sit under either one. The in-order sequence is the same before and after.
Why is bottom-up heap construction O(n) and not O(n log n)?::Most nodes are close to the bottom, so they can sift down only a short distance. The sum of the heights of all the nodes is less than n.
Why do databases use B-trees rather than AVL trees on disk?::Each node visited can cost one slow block read. A B-tree node fills a block and has hundreds of children, so a search needs only a few reads.
Why can a red-black tree not have one path that is three times as long as another?::All paths have the same number of black nodes and red nodes cannot be adjacent. The longest path can therefore only alternate colours, which at most doubles the length.
Why does a heap not need pointers?::It is a complete tree, so the nodes fill the list with no gaps and the positions of parents and children can be calculated from the index.

## True or false
#flashcards/oc/ch24/truefalse
True or false: An in-order traversal of any binary search tree gives the keys in sorted order.::True. Left keys come first, then the node, then right keys, and this holds at every node.
True or false: Every AVL insertion that breaks the balance needs a rotation at every level up to the root.::False. One single or double rotation restores the subtree's old height, so nothing above it changes.
True or false: In a min-heap, the second smallest item is always at index 1.::False. It is a child of the root, so it may be at index 1 or index 2.
True or false: All leaves of a B-tree are at the same depth.::True. The tree grows only when the root splits, which moves every leaf down by one level.
True or false: A red-black tree is always at least as well balanced as an AVL tree.::False. Red-black trees have the looser rule. Their height can reach about 2 log n, against about 1.44 log n for AVL.
True or false: A list in increasing order is a valid min-heap.::True. Each parent comes before its children in the list, so it is no larger than they are.
True or false: Building a heap by pushing n items one at a time always takes linear time.::False. In the worst case each push moves the full height, giving n log n in total.

## Quick questions
#flashcards/oc/ch24/mcq
Keys 1 to 15 are inserted in increasing order into an ordinary BST. What is its height in edges?::14 (Each key goes to the right of the last one, so the tree is a chain of 15 nodes and 14 edges.)
A node in an AVL tree has balance factor 2 after an insertion into the right subtree of its left child. What fixes it?::A left rotation at the left child, then a right rotation at the node (The path is left then right, so it is the LR case, which needs two rotations.)
Which list is a valid min-heap?::[2, 5, 3, 9, 6, 4] (In the right answer 2 is over 5 and 3, 5 is over 9 and 6, and 3 is over 4. In each other list a parent is larger than one of its children.)
What is the maximum number of keys in a non-root B-tree node of minimum degree 50?::99 (The maximum is 2t - 1 = 99.)
Which operation takes linear time in a min-heap of n items?::Searching for an arbitrary key (The heap order says nothing about which side a key is on, so in the worst case every item is checked.)
Which rule of red-black trees might be broken directly after inserting a new red node below a red parent?::No red node has a red child (A red node does not change the black count, so only the red-red rule fails.)
Which structure is best when the program must often list all keys between two limits?::A balanced search tree (A search tree finds the first key in O(log n) time and then follows sorted order. The others keep no usable order.)
What is the smallest number of nodes in an AVL tree of height 3 (one node has height 0)?::7 (N(2) = 2 + 1 + 1 = 4 and N(3) = 4 + 2 + 1 = 7.)

## Cause and effect
#flashcards/oc/ch24/cause
What does this lead to: Keys are inserted in sorted order into a plain BST?::The tree becomes a chain and searches take linear time
What does this lead to: A new red node has a red parent and a red uncle?::The parent and uncle become black, the grandparent becomes red, and the check moves up
What does this lead to: A new red node has a red parent and a black uncle?::One or two rotations and a recolouring restore the rules
What does this lead to: The root of a B-tree is full and must split?::The tree becomes one level taller
What does this lead to: The last item of a heap is moved to the root?::It must be sifted down to restore the order
What does this lead to: The LR case is treated with one rotation only?::The tree is still unbalanced, now on the other side

## Common mistakes
#flashcards/oc/ch24/mistakes
What is wrong with: "A heap stored in a list is in sorted order."::Only the parent-child order is guaranteed. Siblings and cousins can be in any order.
What is wrong with: "Building a heap must take O(n log n) time because there are n items and each costs O(log n)."::That is a valid upper bound but not a tight one. Most nodes fall only a short distance, so the total is O(n).
What is wrong with: "A binary search tree always has O(log n) search."::Only a balanced tree does. A plain BST can have height n - 1.
What is wrong with: "A single right rotation fixes the LR case."::LR needs two rotations: left at the child, then right at the unbalanced node.
What is wrong with: "A node with k keys in a B-tree has k children."::An internal node with k keys has k + 1 children, one for each gap between and around the keys.

## Sequences
#flashcards/oc/ch24/order
Put in order: Inserting a key into an AVL tree::Search down from the root to find the empty place for the key → Add the new node as a leaf → Walk back up, updating the height of each ancestor → Stop at the first node whose balance factor is 2 or -2 → Identify the case from the first two steps towards the new key → Do the single or double rotation
Put in order: Inserting into a full B-tree leaf::Search down to the correct leaf → Find that the leaf already holds the maximum number of keys → Choose the median key of the full leaf → Move the median key up into the parent → Make two leaves from the keys on each side of the median → Put the new key in the correct one of the two leaves

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
