---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 5
page: "simple"
tags: ["oc/ch05", "oc/simple"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 5"]]})
```

> [!tabs]
> [[05 Source Notes|Source]] **Simple** [[05 Derivations|Proofs]] [[05 Flashcards|Flashcards]] [[05 Practice Questions|Questions]] [[05 Exam Paper|Paper]] [[05 Definitions|Defs]] [[05 Equations|Eqns]] [[04 Simple Notes|◀ 4]] [[06 Simple Notes|6 ▶]]

# 5 · Number systems and binary arithmetic (simple)

> [!lede]
> Chapter 5 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 5, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 5})
```

> [!oneline] In one sentence
> Computers write every number with only 0s and 1s, in a space of fixed size, so numbers can be too big, too small or slightly rounded.

Think of the mileage counter on an old car with only five digits. After 99999 it goes back to 00000: that is overflow. Turn it backwards one mile from 00000 and it shows 99999, so you could agree that 99999 means "minus one". That is exactly the idea of two's complement.

Floating point is like writing a very large distance in standard form. Instead of all the zeros, you write a few important digits and a power that says how big it is. You can reach enormous numbers, but you only keep a few digits.

## Bases (5.1 and 5.2)
- Binary columns double: 1, 2, 4, 8, 16, 32, 64, 128.
- One hex digit is one [[05 Definitions#Nibble|nibble]].
- [[05 Definitions#Overflow|Overflow]] means the answer needs more bits than there are.

## Negative numbers (5.3)
- In [[05 Definitions#Two's complement|two's complement]] the first column is negative.
- To change sign: flip every bit, then add 1.
- To subtract, add the negative and ignore the final carry.

## Shifts and masks (5.4)
- One shift left doubles; one shift right halves.
- AND keeps, OR sets, XOR flips.

## Fractions (5.5 and 5.6)
- [[05 Definitions#Fixed point|Fixed point]]: the point never moves.
- [[05 Definitions#Floating point|Floating point]]: the [[05 Definitions#Exponent|exponent]] says how far to move it.
- Normalised numbers start `0.1` or `1.0`.

## Precision and range (5.7)
- A bigger [[05 Definitions#Mantissa|mantissa]] gives more precision.
- A bigger exponent gives more range.
- 0.1 cannot be stored exactly in binary.

## Common mistakes
- Forgetting to add 1 after flipping the bits.
- Reading the exponent as unsigned when it is in two's complement.
- Moving the mantissa left and increasing the exponent; it must go down.

## Links to related chapters
- [[06 Simple Notes|6 · Text, images and sound as data]]: how other kinds of data become binary.
- [[08 Simple Notes|8 · Logic gates and circuits]]: the adder circuit that does binary addition.
- [[10 Simple Notes|10 · The CPU and assembly language]]: shifts, masks and flags in real instructions.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 5})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 5, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
