---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 30
page: "simple"
tags: ["oc/ch30", "oc/simple"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 30"]]})
```

> [!tabs]
> [[30 Source Notes|Source]] **Simple** [[30 Derivations|Proofs]] [[30 Flashcards|Flashcards]] [[30 Practice Questions|Questions]] [[30 Exam Paper|Paper]] [[30 Definitions|Defs]] [[30 Equations|Eqns]] [[29 Simple Notes|◀ 29]] [[31 Simple Notes|31 ▶]]

# 30 · Greedy algorithms (simple)

> [!lede]
> Chapter 30 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 30, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 30})
```

> [!oneline] In one sentence
> A greedy algorithm grabs the best-looking option at every step and never changes its mind, and the hard part is proving that this really gives the best result.

Suppose that you want to see as many films as possible at a festival. If you always go to the next film that ends soonest, you are free again as early as possible, and it turns out that you can never do better. That is a greedy plan that works.

Now suppose that you climb a hill in fog by always stepping upwards. You may end on a small hill and miss the mountain. That is a greedy plan that fails. The skill is telling the two apart.

## The idea (30.1)
- A [[30 Definitions#Greedy algorithm|greedy algorithm]] is fast, because it never reconsiders a choice.
- One [[30 Definitions#Counterexample|counterexample]] is enough to show that a rule is wrong.
- Largest coin first works for UK coins but not for every set of coins.

## Choosing time slots (30.2-30.3)
- For the most bookings, accept the one that finishes earliest.
- An [[30 Definitions#Exchange argument|exchange argument]] shows that any best plan can be changed into the greedy plan without losing anything.

## Huffman codes (30.4)
- Common letters get short codes and rare letters get long codes.
- Join the two rarest items again and again to build the tree.
- No code word is the start of another, so decoding is never ambiguous.

## Limits (30.5-30.6)
- Greedy is right for a knapsack when items can be cut, and wrong when they cannot.
- A greedy answer that is not perfect can still be provably close to the best.

## Common mistakes
- Testing a greedy rule on two examples and calling it proved.
- Sorting intervals by start time or by length when the aim is the largest number of bookings.
- Using value per kilogram for the 0/1 knapsack.

## Links to related chapters
- [[07 Simple Notes|7 · Compression, encryption and hashing]]: Huffman coding is a form of lossless compression.
- [[29 Simple Notes|29 · Graph algorithms]]: Kruskal, Prim and Dijkstra are greedy.
- [[31 Simple Notes|31 · Dynamic programming]]: what to use when no greedy rule is safe.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 30})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 30, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
