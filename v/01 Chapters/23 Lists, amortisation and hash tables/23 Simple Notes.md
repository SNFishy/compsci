---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 23
page: "simple"
tags: ["oc/ch23", "oc/simple"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 23"]]})
```

> [!tabs]
> [[23 Source Notes|Source]] **Simple** [[23 Derivations|Proofs]] [[23 Flashcards|Flashcards]] [[23 Practice Questions|Questions]] [[23 Exam Paper|Paper]] [[23 Definitions|Defs]] [[23 Equations|Eqns]] [[22 Simple Notes|◀ 22]] [[24 Simple Notes|24 ▶]]

# 23 · Lists, amortisation and hash tables (simple)

> [!lede]
> Chapter 23 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 23, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 23})
```

> [!oneline] In one sentence
> Lists that grow by doubling and tables that jump straight to the right slot make everyday programs fast, as long as rare slow steps are shared out.

Think of moving house whenever you run out of room. If each new house has only one more shelf, you will be moving all the time. If each new house is twice as big, you move rarely, and the total effort is small compared with the time you spend living there. That is how a growing array works.

A hash table is like a cloakroom. A rule turns your name into a peg number, so the attendant goes straight to the peg and does not search every coat. Sometimes two people get the same peg. Then either both coats go on that peg, or the second goes on the next free one.

## Two kinds of list (23.1)
- An array jumps to any item at once, but inserting in the middle is slow.
- A [[23 Definitions#Linked list|linked list]] is quick to change at a known place, but slow to reach that place.
- Items next to each other in memory are quicker to read.

## Growing arrays (23.2, 23.3)
- A [[23 Definitions#Dynamic array|dynamic array]] doubles when it is full.
- [[23 Definitions#Amortised cost|Amortised cost]] shares the rare slow steps over the many fast ones.
- It is a guarantee about the total, not about luck.

## Hash tables (23.4, 23.5, 23.6)
- A [[23 Definitions#Hash function|hash function]] turns a key into a slot number.
- [[23 Definitions#Separate chaining|Chaining]] keeps a small list in each slot. [[23 Definitions#Open addressing|Open addressing]] tries other slots.
- Keep the [[23 Definitions#Load factor|load factor]] low and the table stays fast.

## Common mistakes
- Saying that amortised cost and average-case cost are the same.
- Emptying a slot in open addressing without leaving a tombstone.
- Expecting a hash table to keep its keys in sorted order.

## Links to related chapters
- [[12 Simple Notes|12 · Data structures]]: the A-level view of lists and hash tables.
- [[21 Simple Notes|21 · Counting and probability]]: the birthday problem and expected values.
- [[24 Simple Notes|24 · Balanced trees and heaps]]: what to use when order matters.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 23})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 23, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
