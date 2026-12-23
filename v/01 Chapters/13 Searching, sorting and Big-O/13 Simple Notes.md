---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 13
page: "simple"
tags: ["oc/ch13", "oc/simple"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 13"]]})
```

> [!tabs]
> [[13 Source Notes|Source]] **Simple** [[13 Derivations|Proofs]] [[13 Flashcards|Flashcards]] [[13 Practice Questions|Questions]] [[13 Exam Paper|Paper]] [[13 Definitions|Defs]] [[13 Equations|Eqns]] [[12 Simple Notes|◀ 12]] [[14 Simple Notes|14 ▶]]

# 13 · Searching, sorting and Big-O (simple)

> [!lede]
> Chapter 13 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 13, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 13})
```

> [!oneline] In one sentence
> Searching finds an item, sorting puts items in order, and Big-O tells you how quickly the work grows as the data gets bigger.

Imagine looking for a name in a pile of loose cards. You have to check them one at a time. If the cards are in alphabetical order, you can open the pile in the middle, see which side the name must be on, and throw away the other half. After a few halvings you have found it.

Putting the cards in order takes effort, so it is only worth doing if you will search many times. Some sorting methods compare neighbours again and again, and they get painfully slow for big piles. Others split the pile into smaller piles first, and they cope much better.

## Searching (13.1, 13.2)
- [[13 Definitions#Linear search|Linear search]] checks every item in order and works on any list.
- [[13 Definitions#Binary search|Binary search]] needs a sorted list and halves it each time.
- A million items need up to 1,000,000 checks with linear search but only 20 with binary search.

## Simple sorts (13.3)
- [[13 Definitions#Bubble sort|Bubble sort]] swaps neighbours that are the wrong way round. Big values move to the end.
- [[13 Definitions#Insertion sort|Insertion sort]] works like sorting a hand of cards, one card at a time.
- Both are fine for short lists and slow for long ones.

## Fast sorts (13.4, 13.5)
- [[13 Definitions#Merge sort|Merge sort]] splits, sorts the halves and merges them. It is always quick but needs extra memory.
- [[13 Definitions#Quick sort|Quick sort]] splits around a [[13 Definitions#Pivot|pivot]]. It is usually very fast, but bad pivots make it slow.

## Big-O (13.6)
- [[13 Definitions#Big-O notation|Big-O]] ignores constants and small terms and keeps the biggest one.
- Order from slowest growing to fastest: $1$, $\log n$, $n$, $n \log n$, $n^2$, $2^n$, $n!$.
- A loop inside a loop usually means $O(n^2)$.

## Common mistakes
- Using binary search on a list that is not sorted.
- Thinking $O(n)$ is always faster than $O(n^2)$, even for tiny inputs.
- Forgetting that merge sort needs extra memory.

## Links to related chapters
- [[12 Simple Notes|12 · Data structures]]: arrays, lists and trees are what we search and sort.
- [[14 Simple Notes|14 · Trees, graphs and pathfinding]]: the same Big-O ideas are used to compare graph algorithms.
- [[22 Simple Notes|22 · Asymptotic analysis and recurrences]]: gives the exact definitions behind Big-O.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 13})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 13, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
