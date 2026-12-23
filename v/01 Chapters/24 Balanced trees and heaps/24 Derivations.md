---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 24
page: "derivations"
tags: ["oc/ch24", "oc/derivations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 24"]]})
```

> [!tabs]
> [[24 Source Notes|Source]] [[24 Simple Notes|Simple]] **Proofs** [[24 Flashcards|Flashcards]] [[24 Practice Questions|Questions]] [[24 Exam Paper|Paper]] [[24 Definitions|Defs]] [[24 Equations|Eqns]] [[23 Derivations|◀ 23]] [[25 Derivations|25 ▶]]

# 24 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 24, step by step. Practise putting the steps in order in [[Build the Proof]].

## The height of an AVL tree is O(log n)

> [!given] Start
> an AVL tree with $n$ nodes and height $h$, and $N(h)$ = the fewest nodes possible for height $h$

1. A smallest tree of height $h$ has a root, a subtree of height $h-1$, and a subtree that is as short as allowed, which is $h-2$.
2. Both subtrees must also be smallest, so $N(h)=N(h-1)+N(h-2)+1$.
3. Since $N(h-1) > N(h-2)$, we get $N(h) > 2N(h-2)$.
4. Applying this repeatedly down to $N(0)=1$ or $N(1)=2$ gives $N(h) \ge 2^{h/2}$.
5. Any AVL tree of height $h$ has $n \ge N(h) \ge 2^{h/2}$ nodes.
6. Taking logarithms gives $h \le 2\log_2 n$.

> [!result] Result
> $h = O(\log n)$ (a finer argument with Fibonacci numbers improves the constant 2 to about 1.44)

## Bottom-up heap construction is linear

> [!given] Start
> $n$ items in a list, with `sift_down` called for each index from $\lfloor n/2\rfloor-1$ to 0

1. Sifting down from a node of height $h$ costs $O(h)$, because the item falls at most $h$ levels.
2. A complete tree has at most $\lceil n/2^{h+1}\rceil$ nodes of height $h$.
3. So the total cost is at most a constant times $\sum_{h\ge0} h\,n/2^{h+1}$ (rounding up does not change the order).
4. Take out the $n$ to get $\frac{n}{2}\sum_{h\ge0} h/2^{h}$.
5. The series $\sum_{h\ge0} h/2^h$ converges to 2.
6. The total is therefore at most a constant times $n$.

> [!result] Result
> building the heap takes $O(n)$ time

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
