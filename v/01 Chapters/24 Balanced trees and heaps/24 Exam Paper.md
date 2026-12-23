---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 24
page: "paper"
paper: "CH24"
marks: 58
type: "paper"
markscheme: "24 Mark Scheme"
chapters: [24]
tags: ["oc/paper", "oc/ch24"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 24"]]})
```

> [!tabs]
> [[24 Source Notes|Source]] [[24 Simple Notes|Simple]] [[24 Derivations|Proofs]] [[24 Flashcards|Flashcards]] [[24 Practice Questions|Questions]] **Paper** [[24 Mark Scheme|Mark scheme]] [[24 Definitions|Defs]] [[24 Equations|Eqns]] [[23 Exam Paper|◀ 23]] [[25 Exam Paper|25 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/24 Balanced trees and heaps/24 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH24 · Chapter paper
> **Chapter 24: Balanced trees and heaps**
> Time allowed: **1 hour** · Total: **58 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[24 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/24 Balanced trees and heaps/24 Exam Paper.md", "code": "CH24", "mins": 60, "qs": [[1, 10], [2, 11], [3, 10], [4, 11], [5, 11], [6, 5]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH24", "paper": "01 Chapters/24 Balanced trees and heaps/24 Exam Paper.md", "marks": 58, "mins": 60, "chapter": 24})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH24", "where": "paper", "marks": 58, "ms": "01 Chapters/24 Balanced trees and heaps/24 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/24 Balanced trees and heaps/24 Exam Paper.md", "ms": "01 Chapters/24 Balanced trees and heaps/24 Mark Scheme.md", "code": "CH24", "marks": 58})
```

<span class="xq">1</span> This question is about **building a heap**.

<span class="xp">(a)</span> The list `[29, 47, 36, 12, 55, 7, 4, 13]` is turned into a min-heap by the bottom-up method: sift down each index from 3 to 0, always swapping with the smaller child. Give the final list, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A binary min-heap is stored in the list `[10, 25, 41, 39, 47, 89, 53]` with its root at index 0. The key 6 is inserted. Give the new list, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> What is the smallest number of nodes that an AVL tree of height 6 can have? (Height is counted in edges, so one node has height 0.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **AVL trees**.

<span class="xp">(a)</span> What is the greatest possible height of an AVL tree with 34 nodes? (Height is counted in edges, so one node has height 0.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> The keys 54, 6, 30, 40, 55, 18, 7 are inserted in this order into an empty binary search tree with no balancing. What is the balance factor of the root? (Use height of left subtree minus height of right subtree, where one node has height 0 and an empty tree has height -1.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A binary min-heap is stored in the list `[6, 18, 11, 24, 49, 30, 29, 89, 73]` with its root at index 0. The key 20 is inserted. Give the new list, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A large binary heap is stored in a list with its root at index 0. What is the index of the left child of the item at index 214? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **AVL trees**.

<span class="xp">(a)</span> The keys 4, 27, 18, 30, 21, 16, 9, 36 are inserted in this order into an empty binary search tree with no balancing. What is the balance factor of the root? (Use height of left subtree minus height of right subtree, where one node has height 0 and an empty tree has height -1.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A B-tree has minimum degree t = 36, so every node except the root has at least t - 1 keys and no node has more than 2t - 1 keys. What is the greatest number of children of any node? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A binary min-heap is stored in the list `[7, 66, 38, 73, 89, 61, 75, 78]` with its root at index 0. The key 10 is inserted. Give the new list, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A large binary heap is stored in a list with its root at index 1. What is the index of the right child of the item at index 45? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **AVL trees**.

<span class="xp">(a)</span> What is the smallest number of nodes that an AVL tree of height 7 can have? (Height is counted in edges, so one node has height 0.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A binary min-heap is stored in the list `[24, 29, 48, 80, 86, 59]` with its root at index 0. The key 12 is inserted. Give the new list, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A B-tree has minimum degree t = 132, so every node except the root has at least t - 1 keys and no node has more than 2t - 1 keys. What is the greatest number of keys in any node? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A binary min-heap is stored in the list `[21, 36, 43, 53, 47, 87]` with its root at index 0. The minimum is removed: the last item is moved to the root and sifted down. Give the new list, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **AVL trees**.

<span class="xp">(a)</span> The keys 61, 9, 79, 34, 21 are inserted in this order into an empty AVL tree, which is rebalanced after each insertion. List the keys of the final tree in level order (top to bottom, left to right), separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A B-tree has minimum degree t = 415, so every node except the root has at least t - 1 keys and no node has more than 2t - 1 keys. What is the greatest number of keys in any node? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A large binary heap is stored in a list with its root at index 0. What is the index of the left child of the item at index 261? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A binary min-heap is stored in the list `[12, 24, 13, 58, 39, 51, 16, 74]` with its root at index 0. The key 20 is inserted. Give the new list, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A program must keep a changing set of a million records. Discuss when you would choose a hash table, a red-black tree, a B-tree or a binary heap. <span class="xm">[5]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
