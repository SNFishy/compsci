---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 26
page: "simple"
tags: ["oc/ch26", "oc/simple"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 26"]]})
```

> [!tabs]
> [[26 Source Notes|Source]] **Simple** [[26 Derivations|Proofs]] [[26 Flashcards|Flashcards]] [[26 Practice Questions|Questions]] [[26 Exam Paper|Paper]] [[26 Definitions|Defs]] [[26 Equations|Eqns]] [[25 Simple Notes|◀ 25]] [[27 Simple Notes|27 ▶]]

# 26 · Memory, references and pointers (simple)

> [!lede]
> Chapter 26 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 26, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 26})
```

> [!oneline] In one sentence
> Memory is a very long row of numbered boxes, and a reference is a note with a box number written on it.

Think of a street where every house has a number. The value is the family inside, and a pointer is a piece of paper with the house number on it. If you copy the piece of paper for a friend, you do not copy the house. If your friend paints the front door, you see the new colour too, because there is only one house.

Python variables are pieces of paper like this. Most surprises with lists come from two names that hold the same address.

## Memory and pointers (26.1)
- Each byte has an [[26 Definitions#Address|address]], which is its position in memory.
- A [[26 Definitions#Pointer|pointer]] is a value that is an address.
- Following a pointer to its data is called dereferencing.

## Python names (26.2-26.3)
- `b = a` copies the reference, so both names lead to one object.
- `is` asks "the same object?", and `==` asks "equal contents?".
- A [[26 Definitions#Shallow copy|shallow copy]] shares the inner objects, and a [[26 Definitions#Deep copy|deep copy]] does not.

## Stack and heap (26.4)
- Each function call gets a [[26 Definitions#Stack frame|stack frame]] that vanishes when it returns.
- Objects that must live longer are on the [[26 Definitions#Heap (memory)|heap]].
- Python frees an object when nothing refers to it any more.

## Layout in memory (26.5-26.6)
- Item i of an array is at the start address plus i times the item size.
- Records may contain unused [[26 Definitions#Padding|padding]] bytes so that each field is aligned.
- [[26 Definitions#Endianness|Endianness]] says which byte of a number comes first.

## Common mistakes
- Thinking that `b = a` makes a second list.
- Building a grid with `[[0] * 3] * 3`, which repeats the same row three times.
- Using `is` to compare numbers or strings.

## Links to related chapters
- [[12 Simple Notes|12 · Data structures]]: linked lists and trees are built from references.
- [[34 Simple Notes|34 · Virtual memory]]: the addresses that a program sees are translated by the hardware.
- [[42 Simple Notes|42 · Caches and pipelining]]: explains why strides and locality matter.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 26})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 26, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
