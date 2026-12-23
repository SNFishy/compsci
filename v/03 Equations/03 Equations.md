---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 3
page: "eqns"
tags: ["oc/ch03", "oc/equations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 3"]]})
```

> [!tabs]
> [[03 Source Notes|Source]] [[03 Simple Notes|Simple]] [[03 Derivations|Proofs]] [[03 Flashcards|Flashcards]] [[03 Practice Questions|Questions]] [[03 Exam Paper|Paper]] [[03 Definitions|Defs]] **Eqns** [[02 Equations|◀ 2]] [[04 Equations|4 ▶]]

# 3 · Equations

> [!hero] Chapter 3: Object-oriented programming

> [!lede]
> Chapter 3: Object-oriented programming

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Members of a subclass
$$ M_{\text{sub}} = M_{\text{super}} \cup M_{\text{new}} $$
where $M_{\text{sub}}$ = names available in the subclass, $M_{\text{super}}$ = names inherited, $M_{\text{new}}$ = names defined in the subclass itself
Use for listing what an object can do. An overridden name appears once, with the subclass version.

### Attribute values stored
$$ V = n \times a $$
where $V$ = attribute values held in memory, $n$ = number of objects, $a$ = instance attributes per object
Use to see that objects have separate data while the method code is stored once.

### Inheritance against composition
$$ \text{inheritance: } p \times q \qquad \text{composition: } p + q $$
where $p$ = options for one feature, $q$ = options for a second independent feature
Use to explain why composition needs fewer classes when features combine freely.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
