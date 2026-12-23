---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 8
page: "eqns"
tags: ["oc/ch08", "oc/equations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 8"]]})
```

> [!tabs]
> [[08 Source Notes|Source]] [[08 Simple Notes|Simple]] [[08 Derivations|Proofs]] [[08 Flashcards|Flashcards]] [[08 Practice Questions|Questions]] [[08 Exam Paper|Paper]] [[08 Definitions|Defs]] **Eqns** [[07 Equations|◀ 7]] [[09 Equations|9 ▶]]

# 8 · Equations

> [!hero] Chapter 8: Logic gates and circuits

> [!lede]
> Chapter 8: Logic gates and circuits

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Half adder
$$ S = A \oplus B \qquad C = A \cdot B $$
where $S$ = sum bit, $C$ = carry bit, $A$ = first input bit, $B$ = second input bit
Use for adding the rightmost column, which has no carry in.

### Full adder
$$ S = A \oplus B \oplus C_{in} \qquad C_{out} = A \cdot B + C_{in} \cdot (A \oplus B) $$
where $S$ = sum bit, $C_{in}$ = carry from the column to the right, $C_{out}$ = carry to the column on the left
Use for every column of a multi-bit adder.

### Rows and functions
$$ \text{rows} = 2^{n} \qquad \text{functions} = 2^{2^{n}} $$
where $n$ = number of inputs
Use for the size of a truth table. With 2 inputs there are 16 possible functions.

### OR from NAND gates
$$ A + B = \overline{\overline{A} \cdot \overline{B}} $$
where $A$ = first input, $B$ = second input
Use to show that NAND is universal.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
