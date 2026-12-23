---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 24
page: "questions"
tags: ["oc/ch24", "oc/questions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 24"]]})
```

> [!tabs]
> [[24 Source Notes|Source]] [[24 Simple Notes|Simple]] [[24 Derivations|Proofs]] [[24 Flashcards|Flashcards]] **Questions** [[24 Exam Paper|Paper]] [[24 Definitions|Defs]] [[24 Equations|Eqns]] [[23 Practice Questions|◀ 23]] [[25 Practice Questions|25 ▶]]

# 24 · Practice Questions

> [!lede]
> 29 questions for chapter 24

> [!about]- How this page works
> 16 written questions (short answers, proofs, explain-why, true or false) and 13 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 24})
```

> [!list]- Show all 29 questions as one long list (for searching or printing)
> ### Question 24-1
> State the three cases when deleting a node from a binary search tree and say how each is handled. [3]
>
> > [!mine]- Mark scheme
> > - A leaf is simply removed ✓
> > - A node with one child is replaced by that child ✓
> > - A node with two children takes its in-order successor (or predecessor), which is then deleted from its old place ✓
>
>
> ### Question 24-2
> Compare AVL trees and red-black trees. [4]
>
> > [!mine]- Mark scheme
> > - Both are binary search trees with height O(log n) ✓
> > - AVL trees have the stricter balance rule, so they are shorter ✓
> > - AVL trees therefore give slightly faster searches ✓
> > - Red-black trees need fewer rotations for updates, especially deletions ✓
>
>
> ### Question 24-3
> Describe how the smallest item is removed from a binary min-heap stored in a list. [4]
>
> > [!mine]- Mark scheme
> > - The root (index 0) is taken as the result ✓
> > - The last item in the list is moved to the root and the list is shortened ✓
> > - This item is compared with its smaller child and swapped if it is larger ✓
> > - This repeats until the order holds or it reaches a leaf ✓
>
>
> ### Question 24-4
> Explain why a B-tree of minimum degree 500 suits an index stored on disk. [3]
>
> > [!mine]- Mark scheme
> > - A node holds up to 999 keys, so it can fill one disk block ✓
> > - Each node has at least 500 children (except the root), so the tree has very few levels ✓
> > - A search reads one block per level, so it needs only a few slow reads ✓
>
>
> ### Question 24-5
> Why does a rotation keep a binary search tree valid? [2]
>
> > [!mine]- Model answer
> > The subtree that changes parent holds keys between the two rotated keys, so it can sit under either one. The in-order sequence is the same before and after.
>
>
> ### Question 24-6
> Why is bottom-up heap construction O(n) and not O(n log n)? [3]
>
> > [!mine]- Model answer
> > Most nodes are close to the bottom, so they can sift down only a short distance. The sum of the heights of all the nodes is less than n.
>
>
> ### Question 24-7
> Why do databases use B-trees rather than AVL trees on disk? [3]
>
> > [!mine]- Model answer
> > Each node visited can cost one slow block read. A B-tree node fills a block and has hundreds of children, so a search needs only a few reads.
>
>
> ### Question 24-8
> Why can a red-black tree not have one path that is three times as long as another? [3]
>
> > [!mine]- Model answer
> > All paths have the same number of black nodes and red nodes cannot be adjacent. The longest path can therefore only alternate colours, which at most doubles the length.
>
>
> ### Question 24-9
> Why does a heap not need pointers? [2]
>
> > [!mine]- Model answer
> > It is a complete tree, so the nodes fill the list with no gaps and the positions of parents and children can be calculated from the index.
>
>
> ### Question 24-10
> True or false? An in-order traversal of any binary search tree gives the keys in sorted order. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Left keys come first, then the node, then right keys, and this holds at every node.
>
>
> ### Question 24-11
> True or false? Every AVL insertion that breaks the balance needs a rotation at every level up to the root. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** One single or double rotation restores the subtree's old height, so nothing above it changes.
>
>
> ### Question 24-12
> True or false? In a min-heap, the second smallest item is always at index 1. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It is a child of the root, so it may be at index 1 or index 2.
>
>
> ### Question 24-13
> True or false? All leaves of a B-tree are at the same depth. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** The tree grows only when the root splits, which moves every leaf down by one level.
>
>
> ### Question 24-14
> True or false? A red-black tree is always at least as well balanced as an AVL tree. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Red-black trees have the looser rule. Their height can reach about 2 log n, against about 1.44 log n for AVL.
>
>
> ### Question 24-15
> True or false? A list in increasing order is a valid min-heap. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Each parent comes before its children in the list, so it is no larger than they are.
>
>
> ### Question 24-16
> True or false? Building a heap by pushing n items one at a time always takes linear time. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** In the worst case each push moves the full height, giving n log n in total.
>
>
> ### Question 24-17
> The keys 23, 27, 10, 4, 53, 19, 21, 17 are inserted in this order into an empty binary search tree with no balancing. What is the height of the tree, counted in edges (a single node has height 0)? [3]
>
> > [!mine]- Worked answer
> > Level 0: 23.
> > Level 1: 10, 27.
> > Level 2: 4, 19, 53.
> > Level 3: 17, 21.
> > The deepest level is 3, so the height is 3.
> > **Answer: $3$**
>
>
> ### Question 24-18
> The keys 45, 14, 44, 6, 28, 9 are inserted in this order into an empty binary search tree with no balancing. What is the balance factor of the root? (Use height of left subtree minus height of right subtree, where one node has height 0 and an empty tree has height -1.) [3]
>
> > [!mine]- Worked answer
> > The root is 45.
> > The left subtree holds the smaller keys and has height 2.
> > The right subtree has height -1.
> > The balance factor is 2 - (-1) = 3.
> > **Answer: $3$**
>
>
> ### Question 24-19
> The keys 69, 5, 10, 7 are inserted in this order into an empty AVL tree, which is rebalanced after each insertion. List the keys of the final tree in level order (top to bottom, left to right), separated by commas. [4]
>
> > [!mine]- Worked answer
> > Inserting 10 makes node 69 unbalanced (LR case): rotate left at 5, then right at 69.
> > The final tree has root 10.
> > Level order: 10, 5, 69, 7.
> > **Answer: $\texttt{10,\ 5,\ 69,\ 7}$**
>
>
> ### Question 24-20
> What is the smallest number of nodes that an AVL tree of height 9 can have? (Height is counted in edges, so one node has height 0.) [3]
>
> > [!mine]- Worked answer
> > Use N(h) = N(h-1) + N(h-2) + 1 with N(0) = 1 and N(1) = 2.
> > N(2) = 2 + 1 + 1 = 4.
> > N(3) = 4 + 2 + 1 = 7.
> > N(4) = 7 + 4 + 1 = 12.
> > N(5) = 12 + 7 + 1 = 20.
> > N(6) = 20 + 12 + 1 = 33.
> > N(7) = 33 + 20 + 1 = 54.
> > N(8) = 54 + 33 + 1 = 88.
> > N(9) = 88 + 54 + 1 = 143.
> > **Answer: $143$**
>
>
> ### Question 24-21
> A binary min-heap is stored in the list `[19, 21, 20, 22, 50, 55, 71, 38, 75]` with its root at index 0. The key 31 is inserted. Give the new list, separated by commas. [3]
>
> > [!mine]- Worked answer
> > Append 31 at index 9.
> > 31 is smaller than its parent 50 at index 4, so swap them.
> > Now it is not smaller than its parent.
> > The heap is 19, 21, 20, 22, 31, 55, 71, 38, 75, 50.
> > **Answer: $\texttt{19,\ 21,\ 20,\ 22,\ 31,\ 55,\ 71,\ 38,\ 75,\ 50}$**
>
>
> ### Question 24-22
> A binary min-heap is stored in the list `[14, 15, 63, 24, 31, 64, 67, 45]` with its root at index 0. The minimum is removed: the last item is moved to the root and sifted down. Give the new list, separated by commas. [3]
>
> > [!mine]- Worked answer
> > Remove the root 14 and move the last item 45 to index 0.
> > Swap 45 with its smaller child 15.
> > Swap 45 with its smaller child 24.
> > The heap is 15, 24, 63, 45, 31, 64, 67.
> > **Answer: $\texttt{15,\ 24,\ 63,\ 45,\ 31,\ 64,\ 67}$**
>
>
> ### Question 24-23
> The list `[37, 49, 2, 29, 33, 46, 12]` is turned into a min-heap by the bottom-up method: sift down each index from 2 to 0, always swapping with the smaller child. Give the final list, separated by commas. [4]
>
> > [!mine]- Worked answer
> > After index 2: 37, 49, 2, 29, 33, 46, 12.
> > After index 1: 37, 29, 2, 49, 33, 46, 12.
> > After index 0: 2, 29, 12, 49, 33, 46, 37.
> > **Answer: $\texttt{2,\ 29,\ 12,\ 49,\ 33,\ 46,\ 37}$**
>
>
> ### Question 24-24
> A large binary heap is stored in a list with its root at index 0. What is the index of the parent of the item at index 133? [2]
>
> > [!mine]- Worked answer
> > With the root at index 0, the parent is found from the index i by a fixed rule.
> > (133 - 1) // 2 = 66.
> > **Answer: $66$**
>
>
> ### Question 24-25
> A B-tree has minimum degree t = 519, so every node except the root has at least t - 1 keys and no node has more than 2t - 1 keys. What is the smallest number of keys in a node that is not the root? [2]
>
> > [!mine]- Worked answer
> > Use the rules for minimum degree t.
> > The minimum is t - 1 = 519 - 1 = 518.
> > **Answer: $518$**
>
>
> ### Question 24-26
> The keys 45, 25, 28, 35, 41, 49, 55 are inserted in this order into an empty binary search tree with no balancing. What is the height of the tree, counted in edges (a single node has height 0)? [3]
>
> > [!mine]- Worked answer
> > Level 0: 45.
> > Level 1: 25, 49.
> > Level 2: 28, 55.
> > Level 3: 35.
> > Level 4: 41.
> > The deepest level is 4, so the height is 4.
> > **Answer: $4$**
>
>
> ### Question 24-27
> The keys 46, 26, 44, 53, 51, 11, 36, 38 are inserted in this order into an empty binary search tree with no balancing. What is the balance factor of the root? (Use height of left subtree minus height of right subtree, where one node has height 0 and an empty tree has height -1.) [3]
>
> > [!mine]- Worked answer
> > The root is 46.
> > The left subtree holds the smaller keys and has height 3.
> > The right subtree has height 1.
> > The balance factor is 3 - (1) = 2.
> > **Answer: $2$**
>
>
> ### Question 24-28
> The keys 11, 49, 30, 23, 21 are inserted in this order into an empty AVL tree, which is rebalanced after each insertion. List the keys of the final tree in level order (top to bottom, left to right), separated by commas. [5]
>
> > [!mine]- Worked answer
> > Inserting 30 makes node 11 unbalanced (RL case): rotate right at 49, then left at 11.
> > Inserting 21 makes node 11 unbalanced (RL case): rotate right at 23, then left at 11.
> > The final tree has root 30.
> > Level order: 30, 21, 49, 11, 23.
> > **Answer: $\texttt{30,\ 21,\ 49,\ 11,\ 23}$**
>
>
> ### Question 24-29
> What is the greatest possible height of an AVL tree with 81 nodes? (Height is counted in edges, so one node has height 0.) [3]
>
> > [!mine]- Worked answer
> > The fewest nodes for height h are N(h) = N(h-1) + N(h-2) + 1 with N(0) = 1 and N(1) = 2.
> > The values are 1, 2, 4, 7, 12, 20, 33, 54, 88.
> > N(7) = 54 is at most 81, but N(8) = 88 is more than 81.
> > The greatest height is 7.
> > **Answer: $7$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
