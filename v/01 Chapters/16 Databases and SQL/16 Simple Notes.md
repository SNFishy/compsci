---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 16
page: "simple"
tags: ["oc/ch16", "oc/simple"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 16"]]})
```

> [!tabs]
> [[16 Source Notes|Source]] **Simple** [[16 Derivations|Proofs]] [[16 Flashcards|Flashcards]] [[16 Practice Questions|Questions]] [[16 Exam Paper|Paper]] [[16 Definitions|Defs]] [[16 Equations|Eqns]] [[15 Simple Notes|◀ 15]] [[17 Simple Notes|17 ▶]]

# 16 · Databases and SQL (simple)

> [!lede]
> Chapter 16 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 16, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 16})
```

> [!oneline] In one sentence
> A database keeps data in linked tables so that each fact is stored once, and SQL lets you ask for exactly the rows you want.

Imagine a school that writes a student's full address on every page of every register. When the student moves house, someone has to change hundreds of pages and will miss a few. It is far better to write the address once on a single card with a student number, and to write only the number in the registers.

That is what a relational database does. The card is a row in one table, the student number is its key, and the registers point to it with the same number. SQL is the language you use to look things up and to combine the cards with the registers.

## Tables and keys (16.1)
- A [[16 Definitions#Primary key|primary key]] is different for every row.
- A [[16 Definitions#Foreign key|foreign key]] points to a row in another table.
- A many-to-many link needs an extra table in the middle.

## Normalisation (16.2)
- 1NF: one value in each cell and no repeating groups.
- 2NF: nothing depends on only part of the key.
- 3NF: nothing depends on something that is not the key.

## SQL (16.3, 16.4, 16.5)
- `SELECT` what, `FROM` where, `WHERE` which rows, `ORDER BY` in what order.
- To [[16 Definitions#Join|join]] two tables, match the foreign key with the primary key.
- `INSERT`, `UPDATE` and `DELETE` change the data. Always check the `WHERE` part.

## Many users at once (16.6)
- A [[16 Definitions#Transaction|transaction]] is all or nothing.
- [[16 Definitions#ACID|ACID]] stands for atomicity, consistency, isolation, durability.
- Locking a record stops two people overwriting each other, but it can cause [[16 Definitions#Deadlock|deadlock]].

## Common mistakes
- Forgetting the condition that joins two tables.
- Running `UPDATE` or `DELETE` with no `WHERE`, which affects every row.
- Checking for 3NF before the table is in 2NF.

## Links to related chapters
- [[15 Simple Notes|15 · Networks and the internet]]: web servers use databases to build pages.
- [[18 Simple Notes|18 · Law, ethics and society]]: the law on storing personal data.
- [[35 Simple Notes|35 · Concurrency and synchronisation]]: locks and deadlock in more depth.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 16})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 16, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
