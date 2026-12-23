---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 28
page: "simple"
tags: ["oc/ch28", "oc/simple"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 28"]]})
```

> [!tabs]
> [[28 Source Notes|Source]] **Simple** [[28 Derivations|Proofs]] [[28 Flashcards|Flashcards]] [[28 Practice Questions|Questions]] [[28 Exam Paper|Paper]] [[28 Definitions|Defs]] [[28 Equations|Eqns]] [[27 Simple Notes|◀ 27]] [[29 Simple Notes|29 ▶]]

# 28 · Building a CPU (simple)

> [!lede]
> Chapter 28 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 28, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 28})
```

> [!oneline] In one sentence
> A CPU is a loop that fetches a number, works out from its bits which switches to set, and lets the data flow through an adder and memory before the next clock tick.

Think of a railway yard. The tracks are the wires, the stations are the registers, the ALU and the memory, and the points are multiplexers. The control unit is the signaller. It reads the next order, sets all the points, and the train of data runs through. When the clock ticks, the next order is read.

The order itself is just a 32-bit number. Some of its bits say what to do, some say which registers to use, and some hold a small constant.

## Instructions as numbers (28.1-28.2)
- The [[28 Definitions#Instruction set architecture|instruction set architecture]] is the agreement between software and hardware.
- An instruction is cut into fields, such as the [[28 Definitions#Opcode|opcode]] and the register numbers.
- A small constant inside an instruction is called an [[28 Definitions#Immediate|immediate]].

## The datapath (28.3-28.4)
- The [[28 Definitions#Datapath|datapath]] is where data flows, and the control unit decides how it flows.
- Multiplexers pick between two sources, for example a register or a constant.
- Loads use every part of the datapath, so they are the slowest.

## How fast is it? (28.5-28.6)
- In a single-cycle design all instructions take as long as the slowest one.
- Running time is the number of instructions times cycles per instruction times the length of a cycle.
- A higher clock frequency does not help if the other two numbers get worse.

## Common mistakes
- Reading `sw x5, 8(x6)` as if x5 were the destination. It is the value that is stored.
- Forgetting to sign-extend a negative immediate.
- Averaging the CPI values without weighting them by how often each kind is executed.

## Links to related chapters
- [[10 Simple Notes|10 · The CPU and assembly language]]: the fetch-decode-execute cycle and assembly at A-level.
- [[27 Simple Notes|27 · Combinational and sequential logic]]: the multiplexers, adders and registers used here.
- [[42 Simple Notes|42 · Caches and pipelining]]: how real processors make this design much faster.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 28})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 28, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
