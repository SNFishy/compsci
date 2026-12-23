---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 9
page: "eqns"
tags: ["oc/ch09", "oc/equations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 9"]]})
```

> [!tabs]
> [[09 Source Notes|Source]] [[09 Simple Notes|Simple]] [[09 Derivations|Proofs]] [[09 Flashcards|Flashcards]] [[09 Practice Questions|Questions]] [[09 Exam Paper|Paper]] [[09 Definitions|Defs]] **Eqns** [[08 Equations|◀ 8]] [[10 Equations|10 ▶]]

# 9 · Equations

> [!hero] Chapter 9: Boolean algebra and Karnaugh maps

> [!lede]
> Chapter 9: Boolean algebra and Karnaugh maps

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### De Morgan's laws
$$ \overline{A + B} = \overline{A} \cdot \overline{B} \qquad \overline{A \cdot B} = \overline{A} + \overline{B} $$
where $A$ = any Boolean expression, $B$ = any Boolean expression
Use whenever a bar covers more than one variable.

### Absorption
$$ A + A \cdot B = A \qquad A \cdot (A + B) = A $$
where $A$ = any Boolean expression, $B$ = any Boolean expression
Use to delete a term that contains the whole of another term.

### Removing an extra complement
$$ A + \overline{A} \cdot B = A + B $$
where $A$ = any Boolean expression, $B$ = any Boolean expression
Use when one term contains the inverse of another term.

### Exclusive OR
$$ A \oplus B = A \cdot \overline{B} + \overline{A} \cdot B $$
where $A$ = first input, $B$ = second input
Use to change between the XOR symbol and AND, OR and NOT.

### Size of a Karnaugh group
$$ v = n - k $$
where $v$ = letters left in the term, $n$ = number of variables in the map, $k$ = power of 2 giving the group size $2^k$
Use to check a reading. A group of 4 on a four-variable map leaves 2 letters.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
