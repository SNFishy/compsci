---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 46
page: "defs"
tags: ["oc/ch46", "oc/definitions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 46"]]})
```

> [!tabs]
> [[46 Source Notes|Source]] [[46 Simple Notes|Simple]] [[46 Derivations|Proofs]] [[46 Flashcards|Flashcards]] [[46 Practice Questions|Questions]] [[46 Exam Paper|Paper]] **Defs** [[46 Equations|Eqns]] [[45 Definitions|◀ 45]]

# 46 · Definitions

> [!hero] Chapter 46: Distributed systems

> [!lede]
> Chapter 46: Distributed systems

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Distributed system
A set of computers that communicate by messages and act together as one service.

### Partial failure
A situation in which some parts of a system have failed while others still work.

### Idempotent operation
An operation that has the same effect when done several times as when done once.

### Happened-before
The ordering of events given by program order, message sending and transitivity.

### Lamport clock
A single counter per process that gives every event a number consistent with happened-before.

### Vector clock
A list of counters, one per process, that shows exactly whether one event happened before another.

### Quorum
A set of copies large enough that it must overlap with the other quorums used.

### Linearisability
The guarantee that every operation appears to take effect at one instant between its start and end.

### Eventual consistency
The guarantee that all copies become equal if updates stop for long enough.

### Partition
A network failure that splits the machines into groups that cannot communicate.

### CAP theorem
During a partition, a system cannot be both linearisable and available.

### Consensus
Agreement by several machines on one value although some may fail.

### Raft
A consensus algorithm that elects a leader and replicates its log to a majority.

### Two-phase commit
A protocol that commits a transaction on all participants or on none, by a vote and then a decision.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
