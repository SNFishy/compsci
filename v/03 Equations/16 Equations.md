---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 16
page: "eqns"
tags: ["oc/ch16", "oc/equations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 16"]]})
```

> [!tabs]
> [[16 Source Notes|Source]] [[16 Simple Notes|Simple]] [[16 Derivations|Proofs]] [[16 Flashcards|Flashcards]] [[16 Practice Questions|Questions]] [[16 Exam Paper|Paper]] [[16 Definitions|Defs]] **Eqns** [[15 Equations|◀ 15]] [[17 Equations|17 ▶]]

# 16 · Equations

> [!hero] Chapter 16: Databases and SQL

> [!lede]
> Chapter 16: Databases and SQL

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Size of a Cartesian product
$$ \lvert A \times B \rvert = \lvert A \rvert \cdot \lvert B \rvert $$
where $\lvert A \rvert$ = number of rows in table A, $\lvert B \rvert$ = number of rows in table B
Use for the number of rows from two tables with no join condition.

### Functional dependency
$$ X \rightarrow Y $$
where $X$ = an attribute or set of attributes, $Y$ = an attribute with exactly one value for each value of X
Use when deciding which table an attribute belongs in.

### Third normal form
$$ \text{key} \rightarrow A \ \text{ and no } \ B \rightarrow A \ \text{ with } B \text{ non-key} $$
where $A$ = any non-key attribute, $B$ = any other non-key attribute
Use when checking that a table in 2NF has no transitive dependency.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
