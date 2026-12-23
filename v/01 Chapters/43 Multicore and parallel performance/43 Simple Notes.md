---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 43
page: "simple"
tags: ["oc/ch43", "oc/simple"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 43"]]})
```

> [!tabs]
> [[43 Source Notes|Source]] **Simple** [[43 Derivations|Proofs]] [[43 Flashcards|Flashcards]] [[43 Practice Questions|Questions]] [[43 Exam Paper|Paper]] [[43 Definitions|Defs]] [[43 Equations|Eqns]] [[42 Simple Notes|◀ 42]] [[44 Simple Notes|44 ▶]]

# 43 · Multicore and parallel performance (simple)

> [!lede]
> Chapter 43 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 43, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 43})
```

> [!oneline] In one sentence
> Many hands make light work, but only if the work can be shared and the hands do not get in each other's way.

Ten painters can paint ten rooms almost ten times as fast as one. But if someone must first spend an hour choosing the colour, no number of painters can make that hour shorter. That is Amdahl's law.

The painters also share one notebook of measurements, and each keeps a copy. When one changes a number, the others must cross theirs out and look again. Computers do the same with their caches, and all that crossing out takes time.

## Measuring the gain (43.1 to 43.3)
- [[43 Definitions#Speedup|Speedup]] is the old time divided by the new time.
- [[43 Definitions#Amdahl's law|Amdahl's law]]: the part that cannot be shared sets the limit.
- Gustafson's law: bigger machines usually get bigger problems, which share better.

## Keeping caches in agreement (43.4, 43.5)
- [[43 Definitions#MESI|MESI]] gives each cached block one of four states.
- Before one core writes, the other copies are cancelled.
- [[43 Definitions#False sharing|False sharing]] is when separate variables are stuck in the same block and slow each other down.

## Surprising orders (43.6)
- Processors may let a read overtake an earlier write.
- Use locks and atomic variables, and you will not notice.

## Python (43.7)
- In standard Python only one thread runs Python code at a time.
- Use threads for waiting and processes for calculating.

## Common mistakes
- Expecting 8 cores to give a speedup of 8.
- Thinking that the GIL makes `n += 1` safe.
- Mixing up coherence (one location) and consistency (the order across locations).

## Links to related chapters
- [[35 Simple Notes|35 · Concurrency and synchronisation]]: locks and race conditions.
- [[42 Simple Notes|42 · Caches and pipelining]]: the blocks that MESI keeps in step.
- [[46 Simple Notes|46 · Distributed systems]]: the same agreement problem across a network.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 43})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 43, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
