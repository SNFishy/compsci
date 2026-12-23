---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 7
page: "simple"
tags: ["oc/ch07", "oc/simple"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 7"]]})
```

> [!tabs]
> [[07 Source Notes|Source]] **Simple** [[07 Derivations|Proofs]] [[07 Flashcards|Flashcards]] [[07 Practice Questions|Questions]] [[07 Exam Paper|Paper]] [[07 Definitions|Defs]] [[07 Equations|Eqns]] [[06 Simple Notes|◀ 6]] [[08 Simple Notes|8 ▶]]

# 7 · Compression, encryption and hashing (simple)

> [!lede]
> Chapter 7 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 7, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 7})
```

> [!oneline] In one sentence
> Compression is packing the suitcase tighter, encryption is locking it, and hashing is taking its fingerprint.

Suppose you want to post a jumper. Squashing the air out of it is lossless compression: it goes back to normal at the other end. Cutting off the sleeves is lossy: the parcel is much smaller, but you will never get the sleeves back.

Now for locks. With a symmetric cipher you and your friend have copies of one key, but you had to get the copy to them somehow. With an asymmetric cipher your friend leaves open padlocks everywhere for anyone to use, and keeps the only key at home. You snap a padlock shut on the box, and not even you can open it again.

## Making data smaller (7.1 to 7.3)
- [[07 Definitions#Lossless compression|Lossless]]: get back exactly what you had.
- [[07 Definitions#Lossy compression|Lossy]]: smaller, but detail is gone for good.
- [[07 Definitions#Run-length encoding|Run-length encoding]] is good when the same value repeats many times in a row.
- Dictionary methods are good when words or phrases repeat.

## Simple ciphers (7.4 and 7.5)
- A [[07 Definitions#Caesar cipher|Caesar cipher]] shifts every letter by the same amount and is easy to break.
- The [[07 Definitions#Vernam cipher|Vernam cipher]] XORs with a random key and cannot be broken if used correctly.
- The Vernam key must be random, as long as the message and used once.

## Modern encryption (7.6)
- [[07 Definitions#Symmetric encryption|Symmetric]]: one shared key, fast.
- [[07 Definitions#Asymmetric encryption|Asymmetric]]: a public key and a private key, slower.
- To send a secret, use the receiver's public key.

## Hashing (7.7)
- A [[07 Definitions#Hash function|hash function]] is one-way: you cannot get the input back.
- Passwords should be stored as salted hashes.

## Common mistakes
- Saying that RLE always makes a file smaller.
- Calling hashing a kind of encryption. A hash cannot be decrypted.
- Encrypting with the sender's public key. For secrecy, use the receiver's.

## Links to related chapters
- [[06 Simple Notes|6 · Text, images and sound as data]]: why the original files are so large.
- [[15 Simple Notes|15 · Networks and the internet]]: how encryption protects data on the move.
- [[45 Simple Notes|45 · Cryptography and network security]]: how real ciphers and protocols work.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 7})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 7, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
