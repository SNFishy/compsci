---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 45
page: "defs"
tags: ["oc/ch45", "oc/definitions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 45"]]})
```

> [!tabs]
> [[45 Source Notes|Source]] [[45 Simple Notes|Simple]] [[45 Derivations|Proofs]] [[45 Flashcards|Flashcards]] [[45 Practice Questions|Questions]] [[45 Exam Paper|Paper]] **Defs** [[45 Equations|Eqns]] [[44 Definitions|◀ 44]] [[46 Definitions|46 ▶]]

# 45 · Definitions

> [!hero] Chapter 45: Cryptography and network security

> [!lede]
> Chapter 45: Cryptography and network security

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Confidentiality
Keeping data readable only by the intended people.

### Integrity
Making sure that any change to data is detected.

### Symmetric encryption
Encryption in which the same secret key is used to encrypt and decrypt.

### Nonce
A number used only once with a given key.

### Authenticated encryption
Encryption that also detects any change to the ciphertext.

### Diffie-Hellman
A method by which two parties agree a shared secret by exchanging public values.

### Public-key encryption
Encryption with a public key that can be undone only with the matching private key.

### Cryptographic hash
A function giving a fixed-size digest for which collisions and preimages are infeasible to find.

### Message authentication code
A tag computed from a message and a shared secret key that proves origin and integrity.

### Digital signature
A value made with a private key that anyone can check with the public key.

### Salt
A random value stored with a password hash so that equal passwords give different results.

### Certificate
A signed statement that binds a name to a public key.

### Forward secrecy
The property that stealing a long-term key does not reveal earlier sessions.

### Man in the middle
An attacker who sits between two parties and relays or alters their messages.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
