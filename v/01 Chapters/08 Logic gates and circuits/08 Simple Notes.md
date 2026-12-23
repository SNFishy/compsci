---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 8
page: "simple"
tags: ["oc/ch08", "oc/simple"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 8"]]})
```

> [!tabs]
> [[08 Source Notes|Source]] **Simple** [[08 Derivations|Proofs]] [[08 Flashcards|Flashcards]] [[08 Practice Questions|Questions]] [[08 Exam Paper|Paper]] [[08 Definitions|Defs]] [[08 Equations|Eqns]] [[07 Simple Notes|◀ 7]] [[09 Simple Notes|9 ▶]]

# 8 · Logic gates and circuits (simple)

> [!lede]
> Chapter 8 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 8, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 8})
```

> [!oneline] In one sentence
> Logic gates are tiny decision makers, and with enough of them wired together you can add numbers and store them.

Picture a safe with two keyholes that needs both keys to open: that is AND. A doorbell with a button at the front door and another at the back rings if either is pressed: that is OR. A landing light with a switch at the top and bottom of the stairs is XOR: it is on when the two switches are in different positions.

One gate does very little, just as one brick does very little. But bricks make walls, and walls make houses. Two gates make a half adder, two half adders and one more gate make a full adder, and a row of those adds whole numbers.

## The gates (8.1)
- AND: both. OR: at least one. XOR: exactly one.
- NAND and NOR are AND and OR with the output flipped.
- A [[08 Definitions#Truth table|truth table]] lists every input combination.

## Circuits (8.2 and 8.3)
- Label the output of each gate as you go along.
- For each row that gives 1, write an AND term; then OR the terms together.
- Fewer gates are cheaper, cooler and often faster.

## Adders (8.5 and 8.6)
- [[08 Definitions#Half adder|Half adder]]: XOR gives the sum, AND gives the carry.
- [[08 Definitions#Full adder|Full adder]]: two half adders and an OR.
- In a row of full adders, the carry passes from right to left.

## Memory (8.7)
- A [[08 Definitions#D-type flip-flop|D-type flip-flop]] copies D to Q on the clock's rising edge.
- Between edges it holds its value.

## Common mistakes
- Mixing up OR and XOR: they differ only when both inputs are 1.
- Leaving rows out of the truth table; three inputs need 8 rows.
- Thinking that a half adder can take a carry in.

## Links to related chapters
- [[05 Simple Notes|5 · Number systems and binary arithmetic]]: the additions these circuits carry out.
- [[09 Simple Notes|9 · Boolean algebra and Karnaugh maps]]: how to simplify a circuit before building it.
- [[27 Simple Notes|27 · Combinational and sequential logic]]: larger circuits and how to design them.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 8})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 8, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
