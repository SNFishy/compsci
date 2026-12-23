---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 7
page: "eqns"
tags: ["oc/ch07", "oc/equations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 7"]]})
```

> [!tabs]
> [[07 Source Notes|Source]] [[07 Simple Notes|Simple]] [[07 Derivations|Proofs]] [[07 Flashcards|Flashcards]] [[07 Practice Questions|Questions]] [[07 Exam Paper|Paper]] [[07 Definitions|Defs]] **Eqns** [[06 Equations|◀ 6]] [[08 Equations|8 ▶]]

# 7 · Equations

> [!hero] Chapter 7: Compression, encryption and hashing

> [!lede]
> Chapter 7: Compression, encryption and hashing

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Compression ratio
$$ R = \frac{S_{\text{original}}}{S_{\text{compressed}}} $$
where $R$ = compression ratio, $S_{\text{original}}$ = size before, $S_{\text{compressed}}$ = size after in the same units
Use for comparing methods. A value below 1 means that the file has become larger.

### Size after run-length encoding
$$ S = r(c + d) $$
where $S$ = size in bits, $r$ = number of runs, $c$ = bits for each count, $d$ = bits for each value
Use to decide whether RLE is worthwhile compared with $n \times d$ bits for $n$ values.

### Caesar cipher
$$ C = (P + k) \bmod 26 \qquad P = (C - k) \bmod 26 $$
where $P$ = position of the plaintext letter with A as 0, $C$ = position of the ciphertext letter, $k$ = key
Use for encrypting and decrypting by hand.

### XOR undoes itself
$$ (P \oplus K) \oplus K = P $$
where $P$ = plaintext bits, $K$ = key bits
Use when explaining why the Vernam cipher decrypts with the same operation.

### Keys needed for n people
$$ N_{\text{sym}} = \frac{n(n-1)}{2} \qquad N_{\text{asym}} = 2n $$
where $n$ = number of people who all need private links with each other, $N_{\text{sym}}$ = shared keys needed, $N_{\text{asym}}$ = public and private keys needed
Use for showing how key distribution grows.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
