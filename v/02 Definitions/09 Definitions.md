---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 9
page: "defs"
tags: ["oc/ch09", "oc/definitions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 9"]]})
```

> [!tabs]
> [[09 Source Notes|Source]] [[09 Simple Notes|Simple]] [[09 Derivations|Proofs]] [[09 Flashcards|Flashcards]] [[09 Practice Questions|Questions]] [[09 Exam Paper|Paper]] **Defs** [[09 Equations|Eqns]] [[08 Definitions|◀ 8]] [[10 Definitions|10 ▶]]

# 9 · Definitions

> [!hero] Chapter 9: Boolean algebra and Karnaugh maps

> [!lede]
> Chapter 9: Boolean algebra and Karnaugh maps

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Boolean variable
A variable that can take only the values 0 (false) and 1 (true).

### Boolean identity
An equation between Boolean expressions that is true for every value of the variables.

### De Morgan's laws
The rules that NOT of an OR is the AND of the NOTs, and NOT of an AND is the OR of the NOTs.

### Absorption law
The identity in which a term absorbs any longer term containing it, so A + AB = A.

### Distributive law
The identity that lets a factor be multiplied into a bracket, so A(B + C) = AB + AC.

### Complement law
The identity that a variable OR its inverse is 1, and a variable AND its inverse is 0.

### Principle of duality
Swapping AND with OR and 0 with 1 in a true identity gives another true identity.

### Karnaugh map
A truth table arranged as a grid so that neighbouring cells differ in one variable only.

### Gray code
An ordering of bit patterns in which neighbours differ in exactly one bit.

### Don't care condition
An input combination that never occurs, so its output may be treated as 0 or 1.

### Equivalent expressions
Expressions that give the same output for every combination of inputs.

### Tautology
An expression whose value is always 1.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
