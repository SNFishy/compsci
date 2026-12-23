---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 26
page: "eqns"
tags: ["oc/ch26", "oc/equations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 26"]]})
```

> [!tabs]
> [[26 Source Notes|Source]] [[26 Simple Notes|Simple]] [[26 Derivations|Proofs]] [[26 Flashcards|Flashcards]] [[26 Practice Questions|Questions]] [[26 Exam Paper|Paper]] [[26 Definitions|Defs]] **Eqns** [[25 Equations|◀ 25]] [[27 Equations|27 ▶]]

# 26 · Equations

> [!hero] Chapter 26: Memory, references and pointers

> [!lede]
> Chapter 26: Memory, references and pointers

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Address of an array item
$$ A(i) = B + i\,s $$
where $A(i)$ = address of item $i$, $B$ = address of the first item, $s$ = size of one item in bytes
Use for any array with items of equal size and indices that start at 0.

### Address in a row-major 2D array
$$ A(i,j) = B + (i\,C + j)\,s $$
where $B$ = address of item $(0{,}0)$, $C$ = number of columns, $s$ = item size in bytes, $i$ = row index, $j$ = column index
Use when a table is stored row by row. For column-major order use $B + (j\,R + i)\,s$ with $R$ rows.

### Size of an address space
$$ M = 2^{n}\ \text{bytes} $$
where $M$ = number of bytes that can be addressed, $n$ = number of bits in an address
Use when each address names one byte.

### Aligned offset
$$ o' = \left\lceil \frac{o}{a} \right\rceil a $$
where $o$ = first free offset, $a$ = alignment of the next field, $o'$ = offset where the field starts
Use when working out padding. The total size is rounded up in the same way, using the largest alignment in the record.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
