---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 12
page: "eqns"
tags: ["oc/ch12", "oc/equations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 12"]]})
```

> [!tabs]
> [[12 Source Notes|Source]] [[12 Simple Notes|Simple]] [[12 Derivations|Proofs]] [[12 Flashcards|Flashcards]] [[12 Practice Questions|Questions]] [[12 Exam Paper|Paper]] [[12 Definitions|Defs]] **Eqns** [[11 Equations|◀ 11]] [[13 Equations|13 ▶]]

# 12 · Equations

> [!hero] Chapter 12: Data structures

> [!lede]
> Chapter 12: Data structures

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Address of an array item
$$ A_i = B + i \times s $$
where $A_i$ = address of the item with index $i$, $B$ = address of the first item, $i$ = index counting from 0, $s$ = size of one item in bytes
Use to explain why arrays give direct access.

### Circular pointer
$$ p' = (p + 1) \bmod m $$
where $p'$ = new pointer, $p$ = old pointer, $m$ = number of positions in the array
Use for the front and rear of a circular queue, and for linear probing.

### Load factor
$$ L = \frac{n}{m} $$
where $L$ = load factor, $n$ = number of items stored, $m$ = number of positions
Use for judging when to rehash. A high value means more collisions with open addressing.

### Dot product and angle
$$ u \cdot v = \sum_{i=1}^{n} u_i v_i \qquad \cos\theta = \frac{u \cdot v}{\lvert u \rvert \, \lvert v \rvert} $$
where $u$ = first vector, $v$ = second vector, $n$ = number of components, $\theta$ = angle between the vectors
Use for finding the angle between two vectors (AQA). The value 0 means a right angle.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
