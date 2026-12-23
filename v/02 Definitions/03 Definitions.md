---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 3
page: "defs"
tags: ["oc/ch03", "oc/definitions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 3"]]})
```

> [!tabs]
> [[03 Source Notes|Source]] [[03 Simple Notes|Simple]] [[03 Derivations|Proofs]] [[03 Flashcards|Flashcards]] [[03 Practice Questions|Questions]] [[03 Exam Paper|Paper]] **Defs** [[03 Equations|Eqns]] [[02 Definitions|◀ 2]] [[04 Definitions|4 ▶]]

# 3 · Definitions

> [!hero] Chapter 3: Object-oriented programming

> [!lede]
> Chapter 3: Object-oriented programming

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Class
A blueprint that defines the attributes and methods shared by all objects of that type.

### Object
An instance of a class, with its own values for the attributes.

### Attribute
A variable that belongs to an object and stores part of its state.

### Method
A subroutine that belongs to a class and acts on its objects.

### Constructor
The method that runs when an object is created and sets its initial attribute values.

### Instantiation
The process of creating an object from a class.

### Encapsulation
Keeping attributes and methods together in a class and controlling outside access to the data.

### Inheritance
A relationship in which a subclass takes on the attributes and methods of a superclass.

### Overriding
Giving a subclass its own version of a method that it would otherwise inherit.

### Polymorphism
The ability of objects of different classes to respond to the same method call in their own way.

### Aggregation
A weak "has a" relationship in which the contained objects can exist without the container.

### Composition
A strong "has a" relationship in which the contained objects are destroyed with the container.

### Abstract method
A method declared without a body, which concrete subclasses must supply.

### Static method
A method that belongs to the class itself and can be called without creating an object.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
