---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 10
page: "simple"
tags: ["oc/ch10", "oc/simple"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 10"]]})
```

> [!tabs]
> [[10 Source Notes|Source]] **Simple** [[10 Derivations|Proofs]] [[10 Flashcards|Flashcards]] [[10 Practice Questions|Questions]] [[10 Exam Paper|Paper]] [[10 Definitions|Defs]] [[10 Equations|Eqns]] [[09 Simple Notes|◀ 9]] [[11 Simple Notes|11 ▶]]

# 10 · The CPU and assembly language (simple)

> [!lede]
> Chapter 10 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 10, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 10})
```

> [!oneline] In one sentence
> The processor does one small thing at a time, always in the same way: get the next instruction, work out what it means, do it.

Imagine a cook who can remember only one line of the recipe at a time. They look at the line number on a sticky note (program counter), walk to the book and read that line (fetch), work out what it means (decode), and do it (execute). Before starting work on the line, they move the sticky note on by one.

A pipeline is like washing, drying and putting away dishes with three people. Each dish still takes three steps, but a finished dish goes into the cupboard at every step, because all three are busy.

## Parts of the CPU (10.1)
- The [[10 Definitions#Arithmetic logic unit|ALU]] calculates; the [[10 Definitions#Control unit|control unit]] gives orders.
- PC: where next. MAR: which address. MDR or MBR: what was fetched. CIR: the current instruction.
- Buses carry addresses, data and control signals.

## The cycle (10.2)
- Fetch: PC to MAR, memory to MDR, PC plus 1, MDR to CIR.
- Decode: split into [[10 Definitions#Opcode|opcode]] and [[10 Definitions#Operand|operand]].
- Execute: do it, possibly changing the PC.

## Assembly (10.3 to 10.5)
- LDA brings a value in, STA puts it back, ADD and SUB change the accumulator.
- A branch changes which instruction is next.
- `#5` means the number 5; `5` means the contents of location 5.

## Going faster (10.6 and 10.7)
- More clock speed, more cores, more cache.
- [[10 Definitions#Pipelining|Pipelining]] overlaps instructions, but a branch can empty the pipe.
- [[10 Definitions#Harvard architecture|Harvard]] keeps instructions and data apart; [[10 Definitions#Von Neumann architecture|von Neumann]] shares one memory.

## Common mistakes
- Saying that the PC holds the instruction. It holds the address of the next one.
- Mixing up the MAR (address) and the MDR (data).
- Claiming that two cores always make a program twice as fast.

## Links to related chapters
- [[08 Simple Notes|8 · Logic gates and circuits]]: what registers and the ALU are made of.
- [[11 Simple Notes|11 · Operating systems and translators]]: how programs become machine code and how interrupts are handled.
- [[42 Simple Notes|42 · Caches and pipelining]]: the same ideas in much more depth.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 10})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 10, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
