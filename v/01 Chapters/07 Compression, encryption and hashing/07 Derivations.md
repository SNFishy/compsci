---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 7
page: "derivations"
tags: ["oc/ch07", "oc/derivations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 7"]]})
```

> [!tabs]
> [[07 Source Notes|Source]] [[07 Simple Notes|Simple]] **Proofs** [[07 Flashcards|Flashcards]] [[07 Practice Questions|Questions]] [[07 Exam Paper|Paper]] [[07 Definitions|Defs]] [[07 Equations|Eqns]] [[06 Derivations|◀ 6]] [[08 Derivations|8 ▶]]

# 7 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 7, step by step. Practise putting the steps in order in [[Build the Proof]].

## Deciding whether run-length encoding helps

> [!given] Start
> A row of 40 pixels has 6 runs. Each pixel uses 8 bits and each count uses 8 bits.

1. Uncompressed size: $40 \times 8 = 320$ bits.
2. Each run needs a count and a value: $8 + 8 = 16$ bits.
3. Compressed size: $6 \times 16 = 96$ bits.
4. Ratio: $320 \div 96 = 3.33$, so RLE helps here.
5. Breaking even needs $16r = 320$, so $r = 20$.

> [!result] Result
> RLE makes this row smaller only if it has fewer than 20 runs, which means an average run longer than 2 pixels.

## Breaking a Caesar cipher by frequency

> [!given] Start
> A long English message has been encrypted, and the most common letter in the ciphertext is J.

1. In English text the most common letter is usually E.
2. Assume that E was encrypted to J.
3. With A as 0, E is 4 and J is 9, so the key is $9 - 4 = 5$.
4. Decrypt with $P = (C - 5) \bmod 26$, for example M is 12, which gives 7, or H.
5. If the result is not sensible English, try the next most likely letter, such as T or A.

> [!result] Result
> The key is probably 5, found without trying every shift.

## Why everybody can use one public key

> [!given] Start
> 50 customers each need to send private messages to one shop.

1. With symmetric encryption the shop needs a separate secret key for each customer: 50 keys.
2. Each of those keys has to be delivered in secret before any message can be sent.
3. With asymmetric encryption the shop makes one pair of keys and publishes the public one.
4. All 50 customers encrypt with the same public key.
5. Only the shop's private key decrypts the messages, so customers cannot read each other's.

> [!result] Result
> One key pair takes the place of 50 secretly shared keys.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
