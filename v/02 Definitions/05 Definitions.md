---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 5
page: "defs"
tags: ["oc/ch05", "oc/definitions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 5"]]})
```

> [!tabs]
> [[05 Source Notes|Source]] [[05 Simple Notes|Simple]] [[05 Derivations|Proofs]] [[05 Flashcards|Flashcards]] [[05 Practice Questions|Questions]] [[05 Exam Paper|Paper]] **Defs** [[05 Equations|Eqns]] [[04 Definitions|◀ 4]] [[06 Definitions|6 ▶]]

# 5 · Definitions

> [!hero] Chapter 5: Number systems and binary arithmetic

> [!lede]
> Chapter 5: Number systems and binary arithmetic

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Bit
A single binary digit, either 0 or 1.

### Nibble
A group of 4 bits, which matches one hexadecimal digit.

### Hexadecimal
The base 16 number system, which uses the digits 0 to 9 and A to F.

### Two's complement
A method of representing signed integers in which the most significant bit has a negative place value.

### Sign and magnitude
A method in which the first bit gives the sign and the other bits give the size of the number.

### Overflow
The error when a result is too large for the number of bits available.

### Underflow
The error when a number is too close to zero to be represented, so it is stored as zero.

### Fixed point
A representation in which the binary point stays at one agreed position.

### Floating point
A representation that stores a number as a mantissa and an exponent.

### Mantissa
The part of a floating point number that holds its significant digits.

### Exponent
The part of a floating point number that says how many places the binary point is moved.

### Normalised form
A floating point form in which the first two bits of the mantissa are different, giving the greatest precision.

### Mask
A bit pattern combined with a value by AND, OR or XOR to test or change chosen bits.

### Rounding error
The difference that arises when a number cannot be represented exactly and the nearest value is used.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
