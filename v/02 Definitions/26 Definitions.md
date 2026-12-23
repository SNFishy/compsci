---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 26
page: "defs"
tags: ["oc/ch26", "oc/definitions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 26"]]})
```

> [!tabs]
> [[26 Source Notes|Source]] [[26 Simple Notes|Simple]] [[26 Derivations|Proofs]] [[26 Flashcards|Flashcards]] [[26 Practice Questions|Questions]] [[26 Exam Paper|Paper]] **Defs** [[26 Equations|Eqns]] [[25 Definitions|◀ 25]] [[27 Definitions|27 ▶]]

# 26 · Definitions

> [!hero] Chapter 26: Memory, references and pointers

> [!lede]
> Chapter 26: Memory, references and pointers

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Address
The number that gives the position of a byte in memory.

### Pointer
A value that is the address of some other data.

### Dereferencing
Following a pointer or reference to reach the data it refers to.

### Reference
A pointer that the programming language manages, which can be copied and followed but not calculated with.

### Aliasing
The situation in which two or more references lead to the same object.

### Shallow copy
A new outer object whose contents are the same references as in the original.

### Deep copy
A new object in which everything that can be reached from the original has been copied too.

### Stack frame
The block of memory that holds the parameters, local variables and return address of one function call.

### Heap (memory)
The region of memory for data whose lifetime does not depend on a single function call.

### Memory leak
Memory that is no longer needed but has not been freed.

### Stride
The number of bytes between items that are neighbours along one index of an array.

### Row-major order
A layout of a 2D array in which the rows are stored one after another.

### Padding
Unused bytes added to a record so that its fields are aligned.

### Endianness
The order in which the bytes of a multi-byte value are stored in memory.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
