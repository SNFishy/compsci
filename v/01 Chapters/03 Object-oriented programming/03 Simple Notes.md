---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 3
page: "simple"
tags: ["oc/ch03", "oc/simple"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 3"]]})
```

> [!tabs]
> [[03 Source Notes|Source]] **Simple** [[03 Derivations|Proofs]] [[03 Flashcards|Flashcards]] [[03 Practice Questions|Questions]] [[03 Exam Paper|Paper]] [[03 Definitions|Defs]] [[03 Equations|Eqns]] [[02 Simple Notes|◀ 2]] [[04 Simple Notes|4 ▶]]

# 3 · Object-oriented programming (simple)

> [!lede]
> Chapter 3 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 3, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 3})
```

> [!oneline] In one sentence
> A class is a blueprint, an object is a thing built from it, and each object looks after its own data.

Think of a cookie cutter. The cutter is the class: it fixes the shape. Each cookie is an object. They all have the same shape, but one can have red icing and another blue. Changing the icing on one cookie does nothing to the others.

A television is a good picture of encapsulation. You press buttons on the remote (public methods) and never touch the circuits inside (private data). The maker could replace every circuit next year, and as long as the buttons do the same things you would not need to learn anything new.

## Classes and objects (3.1)
- A [[03 Definitions#Class|class]] describes; an [[03 Definitions#Object|object]] exists.
- The [[03 Definitions#Constructor|constructor]] sets up a new object.
- `self` means "the object this method was called on".

## Keeping data safe (3.2)
- [[03 Definitions#Encapsulation|Encapsulation]] keeps data private and gives controlled access through methods.
- A setter can refuse bad values.
- In diagrams, + is public, - is private and # is protected.

## Sharing code (3.3 and 3.4)
- [[03 Definitions#Inheritance|Inheritance]] is an "is a" link: a dog is an animal.
- [[03 Definitions#Overriding|Overriding]] replaces a method that was inherited.
- [[03 Definitions#Polymorphism|Polymorphism]] lets the same call do the right thing for each kind of object.

## Building from parts (3.6 and 3.7)
- [[03 Definitions#Aggregation|Aggregation]]: the parts can live without the whole.
- [[03 Definitions#Composition|Composition]]: the parts are destroyed with the whole.
- Often it is better to give an object a part than to add another subclass.

## Common mistakes
- Mixing up class and object: the class is the plan, not the thing.
- Saying encapsulation is only "making things private". It also means keeping data and methods together.
- Using inheritance where the relationship is "has a".

## Links to related chapters
- [[02 Simple Notes|2 · Functions, recursion and scope]]: methods are functions that belong to a class.
- [[12 Simple Notes|12 · Data structures]]: stacks, queues and linked lists are often written as classes.
- [[04 Simple Notes|4 · Testing and software development]]: class diagrams are part of the design stage.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 3})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 3, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
