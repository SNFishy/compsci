---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 1
page: "simple"
tags: ["oc/ch01", "oc/simple"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 1"]]})
```

> [!tabs]
> [[01 Source Notes|Source]] **Simple** [[01 Derivations|Proofs]] [[01 Flashcards|Flashcards]] [[01 Practice Questions|Questions]] [[01 Exam Paper|Paper]] [[01 Definitions|Defs]] [[01 Equations|Eqns]] [[02 Simple Notes|2 ▶]]

# 1 · Programming fundamentals (simple)

> [!lede]
> Chapter 1 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 1, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 1})
```

> [!oneline] In one sentence
> A program keeps values in named boxes and follows instructions in order, choosing between paths and repeating steps when told to.

Think of following a recipe. You do the steps in order (sequence). Some steps have a choice, such as "if the sauce is too thick, add water" (selection). Others repeat, such as "stir until smooth" (iteration). Any program, however large, is made from those three ideas.

The ingredients are the data. Each box has a label (the variable name) and a kind of thing inside it (the data type). You cannot sensibly multiply a word by a sentence, so the computer needs to know whether a box holds a number, text or a yes/no value.

## Storing data (1.1)
- A [[01 Definitions#Variable|variable]] can change while the program runs; a [[01 Definitions#Constant|constant]] cannot.
- The main types are integer, real, Boolean, character and string.
- `input()` gives a string, so use [[01 Definitions#Casting|casting]] before doing sums with it.

## Working things out (1.2)
- `//` is DIV: how many whole times it goes in.
- `%` is MOD: what is left over.
- `and`, `or` and `not` combine true/false values.

## Choosing and repeating (1.3 and 1.4)
- [[01 Definitions#Selection|Selection]] picks one path; only the first true branch runs.
- Use `for` when you know how many repeats there are: [[01 Definitions#Definite iteration|definite iteration]].
- Use `while` when you do not: [[01 Definitions#Indefinite iteration|indefinite iteration]].

## Lists of things (1.5)
- Counting starts at 0, so the first item is `a[0]`.
- `s[2:5]` gives the characters at positions 2, 3 and 4.
- An [[01 Definitions#Array|array]] stores many items under one name.

## Files and errors (1.6)
- [[01 Definitions#Validation|Validation]] checks data is sensible, not that it is true.
- `try` and `except` stop a program crashing on bad input.

## Common mistakes
- Using `=` (assignment) where `==` (comparison) is needed.
- Expecting `range(1, 5)` to include 5.
- Forgetting to change the variable in a `while` condition, which gives an infinite loop.

## Links to related chapters
- [[02 Simple Notes|2 · Functions, recursion and scope]]: how to split a program into reusable parts.
- [[05 Simple Notes|5 · Number systems and binary arithmetic]]: how integers and reals are really stored.
- [[12 Simple Notes|12 · Data structures]]: what to use when a simple array is not enough.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 1})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 1, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
