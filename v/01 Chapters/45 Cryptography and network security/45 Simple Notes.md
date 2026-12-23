---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 45
page: "simple"
tags: ["oc/ch45", "oc/simple"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 45"]]})
```

> [!tabs]
> [[45 Source Notes|Source]] **Simple** [[45 Derivations|Proofs]] [[45 Flashcards|Flashcards]] [[45 Practice Questions|Questions]] [[45 Exam Paper|Paper]] [[45 Definitions|Defs]] [[45 Equations|Eqns]] [[44 Simple Notes|◀ 44]] [[46 Simple Notes|46 ▶]]

# 45 · Cryptography and network security (simple)

> [!lede]
> Chapter 45 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 45, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 45})
```

> [!oneline] In one sentence
> Cryptography lets two people who have never met share secrets in public, and prove who they are.

Imagine an open padlock that you hand out to everyone. Anyone can put a letter in a box and snap your padlock shut, but only you have the key to open it. That is public-key encryption. It is slow, so people use it once to agree on an ordinary shared key, and then use the shared key for everything else.

A signature works the other way round. Only you can make your seal, but everyone can check it. A certificate is a trusted person's note saying "this seal really belongs to that shop".

## The goals (45.1)
- Keep data private, notice changes, and know who you are talking to.
- Assume that the attacker knows the method but not the key.

## Shared-key methods (45.2)
- [[45 Definitions#Symmetric encryption|Symmetric encryption]] uses one key for both directions. It is fast.
- Never use a [[45 Definitions#Nonce|nonce]] twice with the same key.
- Use a mode that also detects changes.

## Public-key methods (45.3, 45.4)
- [[45 Definitions#Diffie-Hellman|Diffie-Hellman]] lets two people agree a secret in the open.
- RSA is based on the difficulty of splitting a big number into two primes.

## Proof and trust (45.5, 45.6)
- A hash is a short fingerprint of a file.
- A [[45 Definitions#Message authentication code|MAC]] proves that a message came from someone with the shared key.
- A [[45 Definitions#Digital signature|signature]] can be checked by anyone.
- TLS uses all of these to protect web pages.

## Staying safe (45.7)
- Most attacks trick people or use faulty software.
- Keep outside data separate from code.
- Use several layers of defence.

## Common mistakes
- Encrypting with the private key for secrecy. Use the receiver's public key.
- Thinking that encryption also stops changes. That needs a MAC or authenticated encryption.
- Storing passwords with a fast hash and no salt.

## Links to related chapters
- [[07 Simple Notes|7 · Compression, encryption and hashing]]: the A-level introduction.
- [[37 Simple Notes|37 · TCP and UDP]]: the connection that TLS protects.
- [[40 Simple Notes|40 · P, NP and NP-completeness]]: why some problems are believed to be hard.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 45})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 45, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
