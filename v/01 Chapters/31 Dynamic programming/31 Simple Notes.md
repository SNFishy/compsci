---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 31
page: "simple"
tags: ["oc/ch31", "oc/simple"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 31"]]})
```

> [!tabs]
> [[31 Source Notes|Source]] **Simple** [[31 Derivations|Proofs]] [[31 Flashcards|Flashcards]] [[31 Practice Questions|Questions]] [[31 Exam Paper|Paper]] [[31 Definitions|Defs]] [[31 Equations|Eqns]] [[30 Simple Notes|◀ 30]] [[32 Simple Notes|32 ▶]]

# 31 · Dynamic programming (simple)

> [!lede]
> Chapter 31 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 31, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 31})
```

> [!oneline] In one sentence
> Dynamic programming means writing down the answers to small problems so that you never have to work them out twice.

Ask a friend "what is 1 + 1 + 1 + 1 + 1?" and they count to 5. Add "+ 1" and they say 6 at once. They did not count again, because they remembered the last answer. Dynamic programming gives a computer the same good habit.

The hard part is choosing which small problems to remember. A useful trick is to imagine that the solution is finished and ask what the very last step was. Each possible last step leaves a smaller problem of the same type.

## Storing answers (31.1-31.2)
- [[31 Definitions#Memoisation|Memoisation]] keeps the recursion and adds a notebook of answers.
- [[31 Definitions#Tabulation|Tabulation]] fills in a table from the smallest problems upwards.
- The running time is the number of different subproblems times the work for each.

## Comparing strings (31.3-31.4)
- The [[31 Definitions#Longest common subsequence|longest common subsequence]] is what two strings share, in order but with gaps allowed.
- [[31 Definitions#Edit distance|Edit distance]] counts the fewest changes from one word to another.
- Both fill a grid with one string along each side.

## Packing a bag (31.5)
- For every item, compare the best result without it and the best result with it.
- The table has one entry for each number of items and each capacity.

## Common shapes (31.6)
- Look at the first i items, at two prefixes, or at a stretch from i to j.
- Test your program against a slow but simple one on small inputs.

## Common mistakes
- Writing code before saying in words what a table entry means.
- Forgetting the row and column for the empty string.
- Visiting the capacities from low to high in the one-row 0/1 knapsack, which uses items more than once.

## Links to related chapters
- [[02 Simple Notes|2 · Functions, recursion and scope]]: every dynamic program starts as a recursive function.
- [[30 Simple Notes|30 · Greedy algorithms]]: a faster method when one choice is always safe.
- [[40 Simple Notes|40 · P, NP and NP-completeness]]: explains why the knapsack running time is not truly polynomial.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 31})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 31, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
