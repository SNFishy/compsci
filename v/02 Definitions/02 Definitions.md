---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 2
page: "defs"
tags: ["oc/ch02", "oc/definitions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 2"]]})
```

> [!tabs]
> [[02 Source Notes|Source]] [[02 Simple Notes|Simple]] [[02 Derivations|Proofs]] [[02 Flashcards|Flashcards]] [[02 Practice Questions|Questions]] [[02 Exam Paper|Paper]] **Defs** [[02 Equations|Eqns]] [[01 Definitions|◀ 1]] [[03 Definitions|3 ▶]]

# 2 · Definitions

> [!hero] Chapter 2: Functions, recursion and scope

> [!lede]
> Chapter 2: Functions, recursion and scope

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Subroutine
A named block of code that performs one task and can be called from elsewhere in a program.

### Function
A subroutine that returns a value to the place where it was called.

### Procedure
A subroutine that carries out a task without returning a value.

### Parameter
A variable in a subroutine's definition that receives a value when the subroutine is called.

### Argument
The actual value passed to a subroutine in a particular call.

### Scope
The part of a program in which a variable can be used.

### Local variable
A variable declared inside a subroutine that exists only while the subroutine is running.

### Global variable
A variable declared in the main program that can be accessed from anywhere in it.

### Passing by reference
Giving a subroutine the address of the argument, so that changes affect the original.

### Passing by value
Giving a subroutine a copy of the argument, so that the original is unchanged.

### Stack frame
The block of data pushed onto the call stack for one call, holding its return address, parameters and local variables.

### Recursion
A technique in which a subroutine calls itself to solve a smaller version of the same problem.

### Base case
An input to a recursive subroutine that is solved without a further recursive call.

### Higher-order function
A function that takes a function as an argument or returns a function as its result.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
