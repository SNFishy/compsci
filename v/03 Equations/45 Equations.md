---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 45
page: "eqns"
tags: ["oc/ch45", "oc/equations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 45"]]})
```

> [!tabs]
> [[45 Source Notes|Source]] [[45 Simple Notes|Simple]] [[45 Derivations|Proofs]] [[45 Flashcards|Flashcards]] [[45 Practice Questions|Questions]] [[45 Exam Paper|Paper]] [[45 Definitions|Defs]] **Eqns** [[44 Equations|◀ 44]] [[46 Equations|46 ▶]]

# 45 · Equations

> [!hero] Chapter 45: Cryptography and network security

> [!lede]
> Chapter 45: Cryptography and network security

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### RSA
$$ c = m^e \bmod n, \qquad m = c^d \bmod n, \qquad ed \equiv 1 \pmod{\varphi(n)} $$
where $m$ = message, $c$ = ciphertext, $n$ = product of two primes, $e$ = public exponent, $d$ = private exponent
Use for small worked examples. Real RSA also needs random padding.

### Euler's totient for two primes
$$ \varphi(pq) = (p-1)(q-1) $$
where $p$, $q$ = different primes
Use for finding $d$ when making an RSA key.

### Diffie-Hellman
$$ K = B^a \bmod p = A^b \bmod p = g^{ab} \bmod p $$
where $A$ = $g^a \bmod p$, $B$ = $g^b \bmod p$, $a$ = Alice's secret, $b$ = Bob's secret
Use for agreeing a shared secret over a public channel.

### Number of pairwise keys
$$ N = \frac{n(n-1)}{2} $$
where $N$ = number of secret keys, $n$ = number of people
Use for showing why sharing symmetric keys by hand does not scale.

### Birthday bound
$$ q \approx 2^{n/2} $$
where $q$ = tries before a collision is likely, $n$ = digest length in bits
Use for choosing the length of a hash.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
