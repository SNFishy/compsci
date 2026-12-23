---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 26
page: "derivations"
tags: ["oc/ch26", "oc/derivations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 26"]]})
```

> [!tabs]
> [[26 Source Notes|Source]] [[26 Simple Notes|Simple]] **Proofs** [[26 Flashcards|Flashcards]] [[26 Practice Questions|Questions]] [[26 Exam Paper|Paper]] [[26 Definitions|Defs]] [[26 Equations|Eqns]] [[25 Derivations|◀ 25]] [[27 Derivations|27 ▶]]

# 26 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 26, step by step. Practise putting the steps in order in [[Build the Proof]].

## Address formula for a row-major array

> [!given] Start
> a 2D array with $C$ columns, item size $s$ and first item at address $B$

1. Before row $i$ there are $i$ complete rows.
2. Each row has $C$ items, so those rows contain $i\,C$ items.
3. Before item $j$ of row $i$ there are $j$ more items.
4. So $i\,C + j$ items come before item $(i,j)$.
5. Each takes $s$ bytes, so the item starts $(i\,C + j)\,s$ bytes after $B$.

> [!result] Result
> $A(i,j)=B+(i\,C+j)\,s$

## Working out the size of a record

> [!given] Start
> fields of 1, 4, 2 and 8 bytes in that order, each aligned to its own size

1. The 1-byte field takes offset 0, so the first free offset is 1.
2. The 4-byte field needs a multiple of 4, so it takes offsets 4 to 7 after 3 bytes of padding.
3. The 2-byte field can start at 8, so it takes offsets 8 and 9.
4. The 8-byte field needs a multiple of 8, so it starts at 16 after 6 bytes of padding.
5. It ends at offset 23, so 24 bytes are used.
6. The largest alignment is 8 and 24 is a multiple of 8, so no padding is needed at the end.

> [!result] Result
> the record takes 24 bytes, of which 9 are padding

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
