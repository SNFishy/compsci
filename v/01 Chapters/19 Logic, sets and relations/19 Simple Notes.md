---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 19
page: "simple"
tags: ["oc/ch19", "oc/simple"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 19"]]})
```

> [!tabs]
> [[19 Source Notes|Source]] **Simple** [[19 Derivations|Proofs]] [[19 Flashcards|Flashcards]] [[19 Practice Questions|Questions]] [[19 Exam Paper|Paper]] [[19 Definitions|Defs]] [[19 Equations|Eqns]] [[18 Simple Notes|◀ 18]] [[20 Simple Notes|20 ▶]]

# 19 · Logic, sets and relations (simple)

> [!lede]
> Chapter 19 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 19, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 19})
```

> [!oneline] In one sentence
> Logic tells you exactly what a statement means, sets collect things, and relations describe how things are connected.

Imagine a club with rules. "If you are under 18, you must bring an adult." The rule is broken only by someone under 18 who comes alone. A 30-year-old on their own breaks nothing. That is how an "if ... then" statement works in logic.

Now sort the members into teams. Everyone is in exactly one team, and "is on the same team as" is a relation with neat properties. Many ideas in computing, from grouping equal items to ordering tasks, are just relations with particular properties.

## Statements (19.1, 19.2)
- An [[19 Definitions#Implication|implication]] is false only when the first part is true and the second is false.
- The [[19 Definitions#Contrapositive|contrapositive]] means the same as the original. The converse does not.
- "For all" is disproved by one [[19 Definitions#Counterexample|counterexample]].
- To negate, swap "for all" with "there exists" and negate what follows.

## Sets (19.3)
- Union is "or", intersection is "and", complement is "not".
- The [[19 Definitions#Power set|power set]] of a set with n members has $2^n$ members.

## Relations (19.4, 19.5)
- An [[19 Definitions#Equivalence relation|equivalence relation]] splits things into groups of "the same".
- A [[19 Definitions#Partial order|partial order]] puts things in order, but some pairs may not be comparable.
- The [[19 Definitions#Transitive closure|transitive closure]] tells you what can be reached in one or more steps.

## Functions (19.6)
- [[19 Definitions#Injective function|Injective]]: no two inputs share an output. Surjective: every output is used.
- A [[19 Definitions#Bijection|bijection]] is a perfect pairing, so it can be undone.

## Common mistakes
- Treating "if P then Q" as if it also said "if Q then P".
- Thinking antisymmetric means "not symmetric".
- Checking a few examples and calling it a proof.

## Links to related chapters
- [[09 Simple Notes|9 · Boolean algebra and Karnaugh maps]]: the same laws used on circuits.
- [[20 Simple Notes|20 · Proof and induction for algorithms]]: uses this language to prove things.
- [[29 Simple Notes|29 · Graph algorithms]]: topological sort and reachability on graphs.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 19})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 19, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
