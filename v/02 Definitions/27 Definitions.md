---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 27
page: "defs"
tags: ["oc/ch27", "oc/definitions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 27"]]})
```

> [!tabs]
> [[27 Source Notes|Source]] [[27 Simple Notes|Simple]] [[27 Derivations|Proofs]] [[27 Flashcards|Flashcards]] [[27 Practice Questions|Questions]] [[27 Exam Paper|Paper]] **Defs** [[27 Equations|Eqns]] [[26 Definitions|◀ 26]] [[28 Definitions|28 ▶]]

# 27 · Definitions

> [!hero] Chapter 27: Combinational and sequential logic

> [!lede]
> Chapter 27: Combinational and sequential logic

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Combinational circuit
A circuit whose outputs depend only on its present inputs.

### Sequential circuit
A circuit with memory, whose outputs depend on present and past inputs.

### Multiplexer
A circuit that uses its select lines to connect one of several data inputs to its output.

### Decoder
A circuit that turns on exactly one of its 2^n outputs, chosen by an n-bit input.

### Full adder
A circuit that adds two bits and a carry in, giving a sum bit and a carry out.

### Ripple-carry adder
A row of full adders in which each carry out feeds the carry in of the next stage.

### Propagation delay
The longest time from a change of a circuit's inputs until its outputs have settled.

### Critical path
The slowest route through a circuit from an input to an output.

### D latch
A one-bit store whose output follows its data input while it is enabled and holds its value otherwise.

### D flip-flop
A one-bit store that copies its data input to its output only on a clock edge.

### Register
A row of flip-flops with a common clock that stores one word.

### Setup time
The time for which data must be stable before the clock edge.

### Hold time
The time for which data must stay stable after the clock edge.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
