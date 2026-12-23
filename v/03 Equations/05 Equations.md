---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 5
page: "eqns"
tags: ["oc/ch05", "oc/equations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 5"]]})
```

> [!tabs]
> [[05 Source Notes|Source]] [[05 Simple Notes|Simple]] [[05 Derivations|Proofs]] [[05 Flashcards|Flashcards]] [[05 Practice Questions|Questions]] [[05 Exam Paper|Paper]] [[05 Definitions|Defs]] **Eqns** [[04 Equations|◀ 4]] [[06 Equations|6 ▶]]

# 5 · Equations

> [!hero] Chapter 5: Number systems and binary arithmetic

> [!lede]
> Chapter 5: Number systems and binary arithmetic

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Range of unsigned integers
$$ 0 \leq x \leq 2^{n} - 1 $$
where $n$ = number of bits, $x$ = value stored
Use to find the largest value for a register or a field of a given size.

### Range of two's complement integers
$$ -2^{n-1} \leq x \leq 2^{n-1} - 1 $$
where $n$ = number of bits, $x$ = value stored
Use to check whether a signed result has overflowed.

### Value of a floating point number
$$ N = m \times 2^{e} $$
where $N$ = value of the number, $m$ = mantissa read as a two's complement fraction, $e$ = exponent read as a two's complement integer
Use when converting between floating point and denary.

### Largest positive floating point number
$$ N_{\max} = \left(1 - 2^{-(p-1)}\right) \times 2^{\,2^{q-1} - 1} $$
where $p$ = bits in the mantissa, $q$ = bits in the exponent
Use for the range of a format. The smallest positive normalised number is $\tfrac12 \times 2^{-2^{q-1}}$.

### Absolute and relative error
$$ E_{\text{abs}} = \lvert x - x' \rvert \qquad E_{\text{rel}} = \frac{\lvert x - x' \rvert}{\lvert x \rvert} $$
where $x$ = true value, $x'$ = stored value
Use when judging how good an approximation is. Relative error allows a fair comparison between large and small numbers.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
