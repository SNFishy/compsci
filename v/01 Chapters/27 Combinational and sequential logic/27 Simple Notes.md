---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 27
page: "simple"
tags: ["oc/ch27", "oc/simple"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 27"]]})
```

> [!tabs]
> [[27 Source Notes|Source]] **Simple** [[27 Derivations|Proofs]] [[27 Flashcards|Flashcards]] [[27 Practice Questions|Questions]] [[27 Exam Paper|Paper]] [[27 Definitions|Defs]] [[27 Equations|Eqns]] [[26 Simple Notes|◀ 26]] [[28 Simple Notes|28 ▶]]

# 27 · Combinational and sequential logic (simple)

> [!lede]
> Chapter 27 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 27, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 27})
```

> [!oneline] In one sentence
> Some circuits only calculate, some circuits remember, and a clock tells the remembering parts exactly when to take in a new value.

A combinational circuit is like a vending machine price chart: the same buttons always give the same answer. A sequential circuit is like a combination lock, which has to remember the digits you have already entered.

In a computer the two are joined. The memory parts hold still while the calculating parts work out the next values. Then the clock ticks, everybody steps forward at once, and the calculation starts again. It is like a dance class that moves only on the beat.

## Choosing and selecting (27.1)
- A [[27 Definitions#Multiplexer|multiplexer]] is a switch that connects one of several inputs to the output.
- A [[27 Definitions#Decoder|decoder]] turns a binary number into one single active line.
- Any truth table can be stored in the data inputs of a multiplexer.

## Adding (27.2-27.3)
- A [[27 Definitions#Full adder|full adder]] adds one column, including the carry in.
- A [[27 Definitions#Ripple-carry adder|ripple-carry adder]] is slow because the last column waits for all the others.
- Lookahead logic predicts the carries and is much faster, but needs more gates.

## Remembering (27.4-27.5)
- Feedback lets a pair of gates hold a bit.
- A [[27 Definitions#D latch|latch]] is open for the whole time that it is enabled.
- A [[27 Definitions#D flip-flop|flip-flop]] takes one snapshot on the clock edge, and a [[27 Definitions#Register|register]] is a row of them.

## Timing (27.6)
- The clock must wait for the slowest path through the logic.
- Data must be steady just before the edge (setup) and just after it (hold).

## Common mistakes
- Using the word latch for a flip-flop. A latch is level-sensitive and a flip-flop is edge-triggered.
- Forgetting the extra 1 when an adder is used for subtraction.
- Adding only the logic delay when finding the clock period, without clock-to-Q and setup times.

## Links to related chapters
- [[08 Simple Notes|8 · Logic gates and circuits]]: the gates, half adder and full adder at A-level.
- [[28 Simple Notes|28 · Building a CPU]]: joins these blocks to make a processor.
- [[42 Simple Notes|42 · Caches and pipelining]]: extra registers in the datapath allow a faster clock.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 27})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 27, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
