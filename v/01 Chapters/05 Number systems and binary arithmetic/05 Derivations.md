---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 5
page: "derivations"
tags: ["oc/ch05", "oc/derivations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 5"]]})
```

> [!tabs]
> [[05 Source Notes|Source]] [[05 Simple Notes|Simple]] **Proofs** [[05 Flashcards|Flashcards]] [[05 Practice Questions|Questions]] [[05 Exam Paper|Paper]] [[05 Definitions|Defs]] [[05 Equations|Eqns]] [[04 Derivations|◀ 4]] [[06 Derivations|6 ▶]]

# 5 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 5, step by step. Practise putting the steps in order in [[Build the Proof]].

## Converting 13.25 to normalised floating point

> [!given] Start
> The format has an 8-bit mantissa and a 4-bit exponent, both in two's complement.

1. Whole part: $13 = 1101_2$. Fraction: $0.25 = .01_2$. So $13.25 = 1101.01_2$.
2. Add a leading 0 for the sign: $01101.01_2$.
3. Move the point left until it follows the sign bit: $0.110101$. It has moved 4 places.
4. Pad the mantissa to 8 bits: `0.1101010`.
5. The exponent is $+4$, which is `0100`.
6. Check: the first two bits are 0 and 1, so it is normalised, and $0.828125 \times 16 = 13.25$.

> [!result] Result
> Mantissa `01101010`, exponent `0100`.

## Why flipping the bits and adding 1 gives the negative

> [!given] Start
> $x$ is an $n$-bit pattern and $\bar{x}$ is $x$ with every bit flipped.

1. In every column exactly one of $x$ and $\bar{x}$ has a 1.
2. So $x + \bar{x}$ is a row of $n$ ones, which is $2^n - 1$ as an unsigned number.
3. Add 1 to both sides: $x + (\bar{x} + 1) = 2^n$.
4. In $n$ bits, $2^n$ is a 1 followed by $n$ zeros, and the 1 is lost, leaving 0.
5. So $\bar{x} + 1$ is the pattern that adds to $x$ to give 0, which is what $-x$ means.

> [!result] Result
> $-x = \bar{x} + 1$ in $n$-bit arithmetic.

## The range of a small floating point format

> [!given] Start
> The mantissa has 5 bits and the exponent has 3 bits, both in two's complement.

1. The largest mantissa is `0.1111`, which is $1 - \frac{1}{16} = 0.9375$.
2. The largest exponent is `011`, which is 3.
3. The largest number is $0.9375 \times 2^3 = 7.5$.
4. The smallest positive normalised mantissa is `0.1000`, which is $0.5$, and the lowest exponent is `100`, which is $-4$.
5. The smallest positive normalised number is $0.5 \times 2^{-4} = 0.03125$.

> [!result] Result
> Positive normalised values run from 0.03125 to 7.5.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
