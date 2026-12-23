---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 12
page: "derivations"
tags: ["oc/ch12", "oc/derivations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 12"]]})
```

> [!tabs]
> [[12 Source Notes|Source]] [[12 Simple Notes|Simple]] **Proofs** [[12 Flashcards|Flashcards]] [[12 Practice Questions|Questions]] [[12 Exam Paper|Paper]] [[12 Definitions|Defs]] [[12 Equations|Eqns]] [[11 Derivations|◀ 11]] [[13 Derivations|13 ▶]]

# 12 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 12, step by step. Practise putting the steps in order in [[Build the Proof]].

## Inserting into a linked list

> [!given] Start
> The list is 12, 20, 35 in order. Node 0 holds 12 with next 2, node 1 holds 35 with next null, and node 2 holds 20 with next 1. Start = 0. Insert 27.

1. Put 27 in a free node, here node 3.
2. Follow the pointers to find the place: 12 is less than 27, 20 is less than 27, but 35 is greater.
3. So the new node goes after node 2 (20) and before node 1 (35).
4. Set the next pointer of node 3 to 1, copied from node 2.
5. Set the next pointer of node 2 to 3.

> [!result] Result
> Following from the start gives nodes 0, 2, 3, 1, which hold 12, 20, 27, 35.

## Converting infix to reverse Polish

> [!given] Start
> $(a + b) \times c - d$

1. Work out what is done first: the bracket $a + b$.
2. Write the operator after its operands: `a b +`.
3. This is multiplied by $c$: `a b + c *`.
4. Then $d$ is subtracted: `a b + c * d -`.
5. Check with $a = 2$, $b = 3$, $c = 4$, $d = 1$: the stack gives 5, then 20, then 19, and $(2 + 3) \times 4 - 1 = 19$.

> [!result] Result
> `a b + c * d -`, which needs no brackets.

## Tracing a circular queue

> [!given] Start
> An array has 4 positions, 0 to 3, with front = 0 and count = 0.

1. Enqueue A, B, C: they go in 0, 1 and 2, and count is 3.
2. Dequeue twice: A and B leave, front is 2 and count is 1.
3. Enqueue D at $(2 + 1) \bmod 4 = 3$, and count is 2.
4. Enqueue E at $(2 + 2) \bmod 4 = 0$, and count is 3.
5. The next free position is $(2 + 3) \bmod 4 = 1$.

> [!result] Result
> From the front the queue is C, D, E, held in positions 2, 3 and 0.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
