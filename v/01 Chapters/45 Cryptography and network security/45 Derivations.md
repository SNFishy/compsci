---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 45
page: "derivations"
tags: ["oc/ch45", "oc/derivations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 45"]]})
```

> [!tabs]
> [[45 Source Notes|Source]] [[45 Simple Notes|Simple]] **Proofs** [[45 Flashcards|Flashcards]] [[45 Practice Questions|Questions]] [[45 Exam Paper|Paper]] [[45 Definitions|Defs]] [[45 Equations|Eqns]] [[44 Derivations|◀ 44]] [[46 Derivations|46 ▶]]

# 45 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 45, step by step. Practise putting the steps in order in [[Build the Proof]].

## Why RSA decryption works

> [!given] Start
> $n = pq$, $ed \equiv 1 \pmod{\varphi(n)}$, and $m$ has no factor in common with $n$.

1. By the choice of $d$, there is an integer $k$ with $ed = 1 + k\varphi(n)$.
2. Decryption computes $c^d = (m^e)^d = m^{ed} \pmod n$.
3. Substitute: $m^{ed} = m^{1 + k\varphi(n)} = m \cdot (m^{\varphi(n)})^k$.
4. Euler's theorem gives $m^{\varphi(n)} \equiv 1 \pmod n$.
5. So $c^d \equiv m \cdot 1^k = m \pmod n$.

> [!result] Result
> $c^d \bmod n = m$ (the result also holds when $m$ shares a factor with $n$, by working modulo $p$ and $q$ separately)

## Why both sides of Diffie-Hellman agree

> [!given] Start
> $A = g^a \bmod p$ and $B = g^b \bmod p$ are exchanged in public.

1. Alice computes $B^a \bmod p$.
2. Substitute $B$: $(g^b)^a = g^{ab} \pmod p$.
3. Bob computes $A^b = (g^a)^b = g^{ab} \pmod p$.
4. An eavesdropper knows $g$, $p$, $A$ and $B$, but multiplying $A$ and $B$ gives only $g^{a+b}$.

> [!result] Result
> both hold $g^{ab} \bmod p$, and no efficient classical way to find it from the public values is known

## The birthday bound

> [!given] Start
> $q$ random values are drawn from $N = 2^n$ equally likely digests.

1. The number of pairs is $q(q-1)/2 \approx q^2/2$.
2. Any one pair matches with probability $1/N$.
3. The expected number of matching pairs is about $q^2/(2N)$.
4. This reaches about one half when $q^2 = N$.
5. Take the square root: $q = \sqrt{N} = 2^{n/2}$.

> [!result] Result
> a collision becomes likely after about $2^{n/2}$ tries

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
