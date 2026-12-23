---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 23
page: "defs"
tags: ["oc/ch23", "oc/definitions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 23"]]})
```

> [!tabs]
> [[23 Source Notes|Source]] [[23 Simple Notes|Simple]] [[23 Derivations|Proofs]] [[23 Flashcards|Flashcards]] [[23 Practice Questions|Questions]] [[23 Exam Paper|Paper]] **Defs** [[23 Equations|Eqns]] [[22 Definitions|◀ 22]] [[24 Definitions|24 ▶]]

# 23 · Definitions

> [!hero] Chapter 23: Lists, amortisation and hash tables

> [!lede]
> Chapter 23: Lists, amortisation and hash tables

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Linked list
A list in which each node stores an item and a pointer to the next node.

### Dynamic array
An array that copies itself into a larger block when it is full.

### Capacity
The number of slots available in a dynamic array, used or not.

### Amortised cost
The average cost per operation over the worst possible sequence of operations.

### Potential function
A number attached to the state of a structure that measures saved-up work in an amortised analysis.

### Hash function
A function that turns a key into a slot number of a table.

### Collision
The event that two different keys are given the same slot by the hash function.

### Separate chaining
Handling collisions by keeping a list of keys in each slot.

### Open addressing
Handling collisions by storing every key in the array itself and trying other slots in a set order.

### Load factor
The number of keys divided by the number of slots.

### Primary clustering
The growth of long runs of full slots when linear probing is used.

### Tombstone
A mark left in a slot when a key is deleted, so that later searches carry on past it.

### Rehashing
Working out a new slot for every key when the size of the table changes.

### Universal hashing
Choosing a hash function at random from a family in which any two keys rarely collide.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
