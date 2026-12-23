---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 16
page: "defs"
tags: ["oc/ch16", "oc/definitions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 16"]]})
```

> [!tabs]
> [[16 Source Notes|Source]] [[16 Simple Notes|Simple]] [[16 Derivations|Proofs]] [[16 Flashcards|Flashcards]] [[16 Practice Questions|Questions]] [[16 Exam Paper|Paper]] **Defs** [[16 Equations|Eqns]] [[15 Definitions|◀ 15]] [[17 Definitions|17 ▶]]

# 16 · Definitions

> [!hero] Chapter 16: Databases and SQL

> [!lede]
> Chapter 16: Databases and SQL

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Relational database
A database that stores data in tables linked by matching key values.

### Primary key
An attribute, or set of attributes, that uniquely identifies each row of a table.

### Foreign key
An attribute in one table that is the primary key of another table and links the two.

### Composite key
A primary key made of two or more attributes together.

### Normalisation
Organising data into tables so that each fact is stored only once and dependencies are sensible.

### Third normal form
A design in 2NF where no non-key attribute depends on another non-key attribute.

### Referential integrity
The rule that every foreign key value must match an existing primary key value.

### Join
A query operation that combines rows from two tables where linking values match.

### Transaction
A group of operations that is carried out completely or not at all.

### ACID
Atomicity, consistency, isolation and durability: four properties that keep transactions reliable.

### Record locking
Preventing other users from changing a record while one user is working on it.

### Deadlock
A situation where two or more transactions each wait for something the other has locked, so none can continue.

### Index
An extra structure that lets a database find rows by an attribute quickly.

### SQL injection
An attack in which input is written so that the database runs it as part of a command.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
