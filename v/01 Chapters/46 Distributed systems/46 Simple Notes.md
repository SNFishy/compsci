---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 46
page: "simple"
tags: ["oc/ch46", "oc/simple"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 46"]]})
```

> [!tabs]
> [[46 Source Notes|Source]] **Simple** [[46 Derivations|Proofs]] [[46 Flashcards|Flashcards]] [[46 Practice Questions|Questions]] [[46 Exam Paper|Paper]] [[46 Definitions|Defs]] [[46 Equations|Eqns]] [[45 Simple Notes|◀ 45]]

# 46 · Distributed systems (simple)

> [!lede]
> Chapter 46 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 46, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 46})
```

> [!oneline] In one sentence
> A distributed system is a group of friends planning a party by post: letters are slow, some get lost, and somebody may have gone on holiday without saying so.

Imagine five friends who can only send letters. They need to choose a date. If one does not answer, nobody can tell whether they are ill, slow, or whether the letter was lost. If they wait for everyone, one missing friend blocks the plan. If a majority is enough, they can go ahead, and any two majorities have a friend in common who remembers what was decided.

Order is a problem too. Their watches disagree. But if Sam's letter answers Kim's letter, then Kim's came first. Logical clocks are built on that simple idea.

## Why it is hard (46.1)
- One machine can fail while the others carry on.
- Silence may mean crashed, slow or lost.
- Make requests safe to repeat, because they will be repeated.

## Which came first? (46.2, 46.3)
- [[46 Definitions#Lamport clock|Lamport clocks]] number events so that a cause has a smaller number than its effect.
- [[46 Definitions#Vector clock|Vector clocks]] can also tell when neither event caused the other.

## Keeping copies (46.4, 46.5)
- With a [[46 Definitions#Quorum|quorum]], every read meets at least one copy that has the newest write.
- When the network splits, you must give up either fresh answers or some answers.

## Agreeing (46.6, 46.7)
- [[46 Definitions#Raft|Raft]] elects a leader and copies a log to a majority.
- Two-phase commit needs everybody to say yes, and it can get stuck.

## Common mistakes
- Thinking that a smaller Lamport number proves that an event came first.
- Saying that CAP lets you drop partitions. You cannot choose to have no network faults.
- Adding a sixth server to a group of five and expecting to survive one more crash.

## Links to related chapters
- [[35 Simple Notes|35 · Concurrency and synchronisation]]: the same ordering problems inside one machine.
- [[43 Simple Notes|43 · Multicore and parallel performance]]: caches also need to agree about shared data.
- [[16 Simple Notes|16 · Databases and SQL]]: transactions, which 2PC extends to many machines.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 46})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 46, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
