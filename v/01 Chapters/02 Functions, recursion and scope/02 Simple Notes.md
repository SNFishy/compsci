---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 2
page: "simple"
tags: ["oc/ch02", "oc/simple"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 2"]]})
```

> [!tabs]
> [[02 Source Notes|Source]] **Simple** [[02 Derivations|Proofs]] [[02 Flashcards|Flashcards]] [[02 Practice Questions|Questions]] [[02 Exam Paper|Paper]] [[02 Definitions|Defs]] [[02 Equations|Eqns]] [[01 Simple Notes|◀ 1]] [[03 Simple Notes|3 ▶]]

# 2 · Functions, recursion and scope (simple)

> [!lede]
> Chapter 2 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 2, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 2})
```

> [!oneline] In one sentence
> A function is a named mini-program you can use again and again, and recursion is when it solves a problem by calling itself on a smaller version.

A function is like a coffee machine. You put something in (arguments), it does its job out of sight, and it hands something back (the return value). You do not need to know what happens inside, and nothing inside the machine is mixed up with the rest of the kitchen. That privacy is what local variables give you.

Recursion is like standing in a queue and wanting to know your position. You ask the person in front, who asks the person in front of them, until the first person says "I am number 1" (the base case). Then each person adds one and passes the answer back.

## Subroutines (2.1)
- A [[02 Definitions#Function|function]] returns a value; a [[02 Definitions#Procedure|procedure]] just does a job.
- A [[02 Definitions#Parameter|parameter]] is the name in the definition; an [[02 Definitions#Argument|argument]] is the value you send.
- Write once, test once, use many times.

## Scope and parameters (2.2 and 2.3)
- A [[02 Definitions#Local variable|local variable]] exists only inside its subroutine.
- By value sends a copy; by reference sends the address, so the original can change.
- Prefer passing data in over using global variables.

## The call stack (2.4)
- Each call puts a [[02 Definitions#Stack frame|stack frame]] on the stack, holding its return address, parameters and local variables.
- The last subroutine called is the first to finish.
- Too many unfinished calls cause a stack overflow.

## Recursion (2.5 and 2.6)
- Every recursive function needs a [[02 Definitions#Base case|base case]] and a step that moves towards it.
- Trace down to the base case, then work back up.
- Recursion is often shorter to write, but uses more memory than a loop.

## Common mistakes
- Forgetting `return` in the recursive line, so the function gives `None`.
- Printing an answer inside a function when it should be returned.
- Leaving out the base case, or never getting nearer to it.

## Links to related chapters
- [[12 Simple Notes|12 · Data structures]]: how the stack behind function calls works.
- [[13 Simple Notes|13 · Searching, sorting and Big-O]]: merge sort and binary search use recursion.
- [[14 Simple Notes|14 · Trees, graphs and pathfinding]]: tree traversals are short recursive functions.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 2})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 2, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
