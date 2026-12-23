---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 7
page: "defs"
tags: ["oc/ch07", "oc/definitions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 7"]]})
```

> [!tabs]
> [[07 Source Notes|Source]] [[07 Simple Notes|Simple]] [[07 Derivations|Proofs]] [[07 Flashcards|Flashcards]] [[07 Practice Questions|Questions]] [[07 Exam Paper|Paper]] **Defs** [[07 Equations|Eqns]] [[06 Definitions|◀ 6]] [[08 Definitions|8 ▶]]

# 7 · Definitions

> [!hero] Chapter 7: Compression, encryption and hashing

> [!lede]
> Chapter 7: Compression, encryption and hashing

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Lossless compression
Compression that allows the original data to be rebuilt exactly.

### Lossy compression
Compression that permanently removes some data to make the file smaller.

### Run-length encoding
A lossless method that replaces each run of identical values with one value and a count.

### Dictionary-based compression
A lossless method that replaces repeated sequences with references to entries in a dictionary.

### Plaintext
The original message before encryption.

### Ciphertext
The encrypted form of a message.

### Caesar cipher
A substitution cipher that moves every letter the same number of places along the alphabet.

### Vernam cipher
A cipher that combines the plaintext with a random key of at least the same length, used once, by XOR.

### Symmetric encryption
Encryption in which the same key is used to encrypt and to decrypt.

### Asymmetric encryption
Encryption that uses a pair of related keys, one public and one private.

### Digital signature
A hash of a message encrypted with the sender's private key, which shows who sent it and that it is unchanged.

### Digital certificate
A document from a certificate authority confirming that a public key belongs to a named owner.

### Hash function
A one-way function that turns an input of any size into an output of fixed size.

### Salt
A random value added to a password before hashing so that equal passwords have different hashes.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
