---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 12
page: "defs"
tags: ["oc/ch12", "oc/definitions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 12"]]})
```

> [!tabs]
> [[12 Source Notes|Source]] [[12 Simple Notes|Simple]] [[12 Derivations|Proofs]] [[12 Flashcards|Flashcards]] [[12 Practice Questions|Questions]] [[12 Exam Paper|Paper]] **Defs** [[12 Equations|Eqns]] [[11 Definitions|◀ 11]] [[13 Definitions|13 ▶]]

# 12 · Definitions

> [!hero] Chapter 12: Data structures

> [!lede]
> Chapter 12: Data structures

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Abstract data type
A description of a structure by the operations it offers, not by how they are carried out.

### Static data structure
A data structure whose size is fixed when it is created.

### Dynamic data structure
A data structure that can grow and shrink while the program is running.

### Record
A group of related fields, which may have different data types, stored under one name.

### Tuple
An ordered collection of items that cannot be changed after it is created.

### Stack
A last in, first out structure in which items are added and removed at the top.

### Queue
A first in, first out structure in which items join at the rear and leave from the front.

### Circular queue
A queue held in an array whose pointers wrap round to the start when they pass the end.

### Priority queue
A queue in which the item with the highest priority leaves first.

### Pointer
A value that gives the location of another item of data.

### Linked list
A dynamic structure of nodes, each holding data and a pointer to the next node.

### Hash table
An array in which the position of an item is calculated from its key by a hash function.

### Collision
The event in which two different keys are given the same position by a hash function.

### Dot product
The sum of the products of matching components of two vectors, which is a single number.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
