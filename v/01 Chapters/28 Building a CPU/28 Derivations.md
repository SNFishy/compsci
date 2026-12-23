---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 28
page: "derivations"
tags: ["oc/ch28", "oc/derivations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 28"]]})
```

> [!tabs]
> [[28 Source Notes|Source]] [[28 Simple Notes|Simple]] **Proofs** [[28 Flashcards|Flashcards]] [[28 Practice Questions|Questions]] [[28 Exam Paper|Paper]] [[28 Definitions|Defs]] [[28 Equations|Eqns]] [[27 Derivations|◀ 27]] [[29 Derivations|29 ▶]]

# 28 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 28, step by step. Practise putting the steps in order in [[Build the Proof]].

## Encoding `sub x3, x1, x2` in hexadecimal

> [!given] Start
> the R format is funct7, rs2, rs1, funct3, rd, opcode, with funct7 = 0100000, funct3 = 000 and opcode = 0110011 for `sub`

1. rs2 is register 2, which is 00010, and rs1 is register 1, which is 00001.
2. rd is register 3, which is 00011.
3. Write the fields in order: 0100000 00010 00001 000 00011 0110011.
4. Group the 32 bits in fours: 0100 0000 0010 0000 1000 0001 1011 0011.
5. Convert each group: 4, 0, 2, 0, 8, 1, B, 3.

> [!result] Result
> the instruction is 0x402081B3

## Deriving Amdahl's law

> [!given] Start
> old execution time $T$, of which a fraction $p$ is made $s$ times faster

1. The part that is not improved still takes $(1-p)T$.
2. The improved part took $pT$ and now takes $pT/s$.
3. The new time is $T' = (1-p)T + pT/s$.
4. Speedup is the old time over the new time, so $S = T/T'$.
5. Cancel $T$ to get $S = 1/((1-p)+p/s)$.

> [!result] Result
> $S = \dfrac{1}{(1-p)+p/s}$, which can never exceed $1/(1-p)$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
