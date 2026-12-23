---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 27
page: "derivations"
tags: ["oc/ch27", "oc/derivations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 27"]]})
```

> [!tabs]
> [[27 Source Notes|Source]] [[27 Simple Notes|Simple]] **Proofs** [[27 Flashcards|Flashcards]] [[27 Practice Questions|Questions]] [[27 Exam Paper|Paper]] [[27 Definitions|Defs]] [[27 Equations|Eqns]] [[26 Derivations|◀ 26]] [[28 Derivations|28 ▶]]

# 27 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 27, step by step. Practise putting the steps in order in [[Build the Proof]].

## Delay of a ripple-carry adder

> [!given] Start
> full adders with $C_{out}=A\cdot B+C_{in}\cdot(A\oplus B)$, every gate with a delay of 1 unit, and all inputs ready at time 0

1. In stage 1 the XOR gate gives $A\oplus B$ at time 1.
2. The AND with the carry in is ready at time 2 and the OR at time 3, so the first carry out is ready at time 3.
3. In every later stage $A\oplus B$ is already waiting, so only the AND and the OR add to the delay.
4. Each later stage therefore adds 2 units.
5. After $n$ stages the last carry out is ready at $3 + 2(n-1)$.

> [!result] Result
> the final carry is ready at time $2n+1$, which is $\Theta(n)$

## One adder for addition and subtraction

> [!given] Start
> an adder that calculates $A + X + C_0$, and a control line $M$ (0 = add, 1 = subtract)

1. For addition we need $X=B$ and $C_0=0$.
2. For subtraction we need $X=\overline{B}$ and $C_0=1$, because $-B=\overline{B}+1$ in two's complement.
3. The XOR gate gives $B_i\oplus 0 = B_i$ and $B_i\oplus 1=\overline{B_i}$.
4. So let $X_i = B_i\oplus M$ for each bit.
5. In both cases $C_0 = M$, so connect $M$ to the first carry in as well.

> [!result] Result
> one XOR gate per bit and one control line turn an adder into an adder and subtractor

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
