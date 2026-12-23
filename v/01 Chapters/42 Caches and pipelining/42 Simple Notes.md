---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 42
page: "simple"
tags: ["oc/ch42", "oc/simple"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 42"]]})
```

> [!tabs]
> [[42 Source Notes|Source]] **Simple** [[42 Derivations|Proofs]] [[42 Flashcards|Flashcards]] [[42 Practice Questions|Questions]] [[42 Exam Paper|Paper]] [[42 Definitions|Defs]] [[42 Equations|Eqns]] [[41 Simple Notes|◀ 41]] [[43 Simple Notes|43 ▶]]

# 42 · Caches and pipelining (simple)

> [!lede]
> Chapter 42 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 42, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 42})
```

> [!oneline] In one sentence
> Caches keep likely data close by, and pipelines start the next instruction before the last one has finished.

You cook with a few ingredients on the worktop, more in the fridge, and everything else in a shop across town. You fetch things you will soon need and keep them near. That is a cache. If you need an onion, you buy a whole bag, because you will probably need another. That is a cache block.

A pipeline is like doing laundry. While one load dries, the next one is washing. Each load takes just as long as before, but more loads are finished per hour. Trouble comes when one step needs the result of another that is not ready.

## Why caches work (42.1, 42.3)
- Programs reuse data and move through it in order. This is [[42 Definitions#Temporal locality|locality]].
- A hit is fast and a miss is slow, so a small rise in the hit rate helps a lot.
- [[42 Definitions#AMAT|AMAT]] is the hit time plus the miss rate times the miss penalty.

## Where data goes (42.2, 42.4)
- The address is cut into tag, index and offset.
- The index picks the set, and the tag checks that it is the right block.
- [[42 Definitions#Write-back|Write-back]] saves up changes. Write-through sends each one at once.

## Working like an assembly line (42.5)
- Five stages can each work on a different instruction.
- The slowest stage sets the speed of the clock.

## When the line gets stuck (42.6, 42.7)
- A [[42 Definitions#Data hazard|data hazard]] means that a value is needed before it is ready.
- [[42 Definitions#Forwarding|Forwarding]] passes the value straight on.
- Processors guess which way branches go, and undo the work if they were wrong.

## Common mistakes
- Swapping the order of tag, index and offset. The offset is the lowest bits.
- Saying that a pipeline makes each instruction faster. It raises the number finished per second.
- Forgetting to divide by the associativity when counting sets.

## Links to related chapters
- [[28 Simple Notes|28 · Building a CPU]]: the datapath that is being pipelined.
- [[34 Simple Notes|34 · Virtual memory]]: the TLB is a cache of page table entries.
- [[43 Simple Notes|43 · Multicore and parallel performance]]: what happens when several caches hold the same block.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 42})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 42, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
