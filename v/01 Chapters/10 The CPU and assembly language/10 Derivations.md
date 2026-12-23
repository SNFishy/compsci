---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 10
page: "derivations"
tags: ["oc/ch10", "oc/derivations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 10"]]})
```

> [!tabs]
> [[10 Source Notes|Source]] [[10 Simple Notes|Simple]] **Proofs** [[10 Flashcards|Flashcards]] [[10 Practice Questions|Questions]] [[10 Exam Paper|Paper]] [[10 Definitions|Defs]] [[10 Equations|Eqns]] [[09 Derivations|◀ 9]] [[11 Derivations|11 ▶]]

# 10 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 10, step by step. Practise putting the steps in order in [[Build the Proof]].

## Tracing a multiplication in LMC assembly

> [!given] Start
> `a` holds 4, `b` holds 3 and `total` holds 0. The loop does: `LDA b`, `BRZ end`, `SUB one`, `STA b`, `LDA total`, `ADD a`, `STA total`, `BRA loop`.

1. Pass 1: b is 3, so no branch. b becomes 2 and total becomes $0 + 4 = 4$.
2. Pass 2: b is 2. b becomes 1 and total becomes $4 + 4 = 8$.
3. Pass 3: b is 1. b becomes 0 and total becomes $8 + 4 = 12$.
4. Pass 4: `LDA b` loads 0, so `BRZ` jumps to `end`.
5. The body ran b times and added a each time.

> [!result] Result
> `total` holds $4 \times 3 = 12$.

## Speed-up from a pipeline

> [!given] Start
> $n$ instructions pass through $s$ stages of one cycle each, with no stalls.

1. Without a pipeline each instruction takes $s$ cycles, so the total is $ns$.
2. With a pipeline the first instruction finishes after $s$ cycles.
3. One more finishes on each cycle after that, so the total is $s + (n - 1)$.
4. The speed-up is $\frac{ns}{s + n - 1}$.
5. For $s = 4$ and $n = 100$ this is $\frac{400}{103} = 3.88$.

> [!result] Result
> As $n$ grows the speed-up gets closer to $s$, but never reaches it.

## Choosing an instruction format

> [!given] Start
> Instructions are 16 bits long, there are 45 different operations, and the rest of the bits hold a direct address.

1. $2^5 = 32$ is too few for 45 operations, and $2^6 = 64$ is enough.
2. So the opcode needs 6 bits.
3. The operand has $16 - 6 = 10$ bits.
4. It can address $2^{10} = 1024$ locations, numbered 0 to 1023.

> [!result] Result
> 6-bit opcode, 10-bit operand, and 1024 locations with direct addressing.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
