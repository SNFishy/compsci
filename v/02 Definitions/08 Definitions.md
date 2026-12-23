---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 8
page: "defs"
tags: ["oc/ch08", "oc/definitions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 8"]]})
```

> [!tabs]
> [[08 Source Notes|Source]] [[08 Simple Notes|Simple]] [[08 Derivations|Proofs]] [[08 Flashcards|Flashcards]] [[08 Practice Questions|Questions]] [[08 Exam Paper|Paper]] **Defs** [[08 Equations|Eqns]] [[07 Definitions|◀ 7]] [[09 Definitions|9 ▶]]

# 8 · Definitions

> [!hero] Chapter 8: Logic gates and circuits

> [!lede]
> Chapter 8: Logic gates and circuits

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Logic gate
A circuit that takes one or more binary inputs and gives a single binary output.

### Truth table
A table listing the output of a circuit or expression for every combination of inputs.

### NAND gate
A gate whose output is 0 only when both of its inputs are 1.

### NOR gate
A gate whose output is 1 only when both of its inputs are 0.

### XOR gate
A gate whose output is 1 when its two inputs are different.

### Universal gate
A gate, such as NAND or NOR, from which every other gate can be built.

### Sum of products
An expression made by joining AND terms with OR, one term for each row that gives 1.

### Half adder
A circuit that adds two bits and gives a sum and a carry.

### Full adder
A circuit that adds two bits and a carry in, giving a sum and a carry out.

### Ripple-carry adder
A row of full adders in which each carry out feeds the carry in of the next.

### Propagation delay
The time between a gate's input changing and its output settling.

### D-type flip-flop
A memory unit that copies its data input to its output at each clock edge and holds it until the next.

### Combinational circuit
A circuit whose output depends only on its present inputs.

### Sequential circuit
A circuit with memory, whose output depends on past inputs as well as present ones.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
