---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 12
page: "simple"
tags: ["oc/ch12", "oc/simple"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 12"]]})
```

> [!tabs]
> [[12 Source Notes|Source]] **Simple** [[12 Derivations|Proofs]] [[12 Flashcards|Flashcards]] [[12 Practice Questions|Questions]] [[12 Exam Paper|Paper]] [[12 Definitions|Defs]] [[12 Equations|Eqns]] [[11 Simple Notes|◀ 11]] [[13 Simple Notes|13 ▶]]

# 12 · Data structures (simple)

> [!lede]
> Chapter 12 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 12, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 12})
```

> [!oneline] In one sentence
> A data structure is a way of arranging data, and each arrangement makes some jobs easy and others hard.

Think of how you store things at home. A pile of plates is a stack: you take the one on top. A line at a bus stop is a queue: the first to arrive gets on first. A treasure hunt is a linked list: each clue tells you where the next one is. A cloakroom with numbered pegs is an array: you can go straight to peg 47.

A hash table is like a cloakroom where the peg number is worked out from your name. No one needs to search, because the same rule that put the coat there tells you where to look. Now and then two names give the same peg, and then you need a rule for sharing.

## The basics (12.1)
- An array gives instant access by index but has a fixed size.
- A [[12 Definitions#Record|record]] keeps different kinds of data about one thing together.
- [[12 Definitions#Static data structure|Static]] means a fixed size; [[12 Definitions#Dynamic data structure|dynamic]] means it can grow.

## Stacks and queues (12.2 and 12.3)
- [[12 Definitions#Stack|Stack]]: last in, first out. Push and pop at the top.
- [[12 Definitions#Queue|Queue]]: first in, first out. In at the rear, out at the front.
- A [[12 Definitions#Circular queue|circular queue]] uses MOD to go back to the start of the array.

## Linked lists (12.4)
- Each node has data and a [[12 Definitions#Pointer|pointer]] to the next.
- Inserting changes two pointers and moves nothing.
- You cannot jump to the middle.

## Hash tables and vectors (12.5 and 12.6)
- A [[12 Definitions#Hash table|hash table]] calculates the position from the key.
- A [[12 Definitions#Collision|collision]] is two keys at one position: probe along or make a chain.
- The [[12 Definitions#Dot product|dot product]] gives one number and is 0 for a right angle.

## Common mistakes
- Mixing up LIFO and FIFO.
- Forgetting to check for empty before a pop or a dequeue.
- Changing the old pointer first when inserting into a linked list.

## Links to related chapters
- [[13 Simple Notes|13 · Searching, sorting and Big-O]]: how to measure which structure is faster.
- [[14 Simple Notes|14 · Trees, graphs and pathfinding]]: structures that branch.
- [[23 Simple Notes|23 · Lists, amortisation and hash tables]]: the same structures studied in depth.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 12})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 12, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
