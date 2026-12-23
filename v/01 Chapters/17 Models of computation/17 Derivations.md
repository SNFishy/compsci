---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 17
page: "derivations"
tags: ["oc/ch17", "oc/derivations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 17"]]})
```

> [!tabs]
> [[17 Source Notes|Source]] [[17 Simple Notes|Simple]] **Proofs** [[17 Flashcards|Flashcards]] [[17 Practice Questions|Questions]] [[17 Exam Paper|Paper]] [[17 Definitions|Defs]] [[17 Equations|Eqns]] [[16 Derivations|◀ 16]] [[18 Derivations|18 ▶]]

# 17 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 17, step by step. Practise putting the steps in order in [[Build the Proof]].

## Proving the halting problem is undecidable

> [!given] Start
> assume a program H takes any program P and any input D, and always answers correctly whether P stops on D

1. Build a new program T that takes a program P as its input.
2. T uses H to ask whether P stops when given its own code as input.
3. If H answers yes, T loops for ever. If H answers no, T stops.
4. Now run T on its own code. If H says T stops, T loops, so H is wrong.
5. If H says T loops, T stops, so H is wrong again.
6. H gives a wrong answer in every case, which contradicts the assumption.

> [!result] Result
> H cannot exist, so the halting problem is undecidable

## Building a machine that accepts multiples of 3 in binary

> [!given] Start
> read a binary number from left to right and accept it if its value is a multiple of 3

1. The useful fact to remember is the remainder after dividing by 3, so use states R0, R1 and R2.
2. Reading another bit $b$ changes the value from $v$ to $2v + b$.
3. From R0: bit 0 gives remainder 0 and bit 1 gives remainder 1.
4. From R1: bit 0 gives 2 and bit 1 gives $3$, which has remainder 0.
5. From R2: bit 0 gives $4$, remainder 1, and bit 1 gives $5$, remainder 2.
6. R0 is the start state and the only accepting state.

> [!result] Result
> a machine with 3 states. For example 110 (6) goes R1, R0, R0 and is accepted.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
