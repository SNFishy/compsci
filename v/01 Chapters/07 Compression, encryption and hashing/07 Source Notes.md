---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 7
page: "source"
tags: ["oc/ch07", "oc/source"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 7"]]})
```

> [!tabs]
> **Source** [[07 Simple Notes|Simple]] [[07 Derivations|Proofs]] [[07 Flashcards|Flashcards]] [[07 Practice Questions|Questions]] [[07 Exam Paper|Paper]] [[07 Definitions|Defs]] [[07 Equations|Eqns]] [[06 Source Notes|◀ 6]] [[08 Source Notes|8 ▶]]

# 7 · Compression, encryption and hashing

> [!lede]
> The full notes for chapter 7, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 7 · Source Notes
> Written for this site from the AQA and OCR A-level Computer Science specifications; read alongside *Security Engineering* (Anderson) and Isaac Computer Science, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 7, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 7})
```

## Contents
[[#7.1 Why compress?|7.1]] · [[#7.2 Run-length encoding|7.2]] · [[#7.3 Dictionary-based compression|7.3]] · [[#7.4 Encryption and the Caesar cipher|7.4]] · [[#7.5 The Vernam cipher|7.5]] · [[#7.6 Symmetric and asymmetric encryption|7.6]] · [[#7.7 Hashing|7.7]]

## 7.1 Why compress?

> [!sec]- Read 7.1
> **Compression** reduces the number of bits needed to store data. Smaller files take less storage, are sent faster and use less of a data allowance, which is why video streaming would be impossible without it.
>
> There are two kinds. **Lossless compression** allows the original data to be rebuilt exactly, by recording patterns more efficiently. **Lossy compression** permanently removes some of the data, usually detail that people are unlikely to notice. It gives much smaller files, but the original can never be recovered.
>
> | | Lossless | Lossy |
> |---|---|---|
> | Original can be rebuilt | yes, exactly | no |
> | Reduction in size | moderate | large |
> | Suitable for | text, program code, spreadsheets, medical scans | photos, music, video |
> | Examples | PNG, FLAC, ZIP | JPEG, MP3, most video formats |
>
> The choice depends on whether every bit matters. One wrong character can stop a program from working, so code must be compressed without loss. In a holiday photo, a tiny change in the shade of the sky goes unseen.
>
> MP3 uses what is known about hearing: very high frequencies and quiet sounds masked by louder ones are removed. JPEG removes fine colour detail, because the eye is less sensitive to it than to brightness. Saving a file repeatedly in a lossy format loses more each time.
>
> The **compression ratio** is the size of the original divided by the size of the compressed version, so a ratio of 5 means the file is now one fifth as large.


## 7.2 Run-length encoding

> [!sec]- Read 7.2
> A **run** is a sequence of identical values next to each other. **Run-length encoding** (RLE) replaces each run with one copy of the value and a count of how many times it is repeated. It is lossless.
>
> > [!example] Encoding a row of pixels
> > The row is `WWWWWWBBBWWWWW`, which is 14 characters.
> > The runs are 6 W, 3 B and 5 W.
> > The RLE version is `6W3B5W`.
> > With 1 byte for each count and 1 byte for each value, that is $3 \times 2 = 6$ bytes in place of 14.
>
> ```python
> def rle(text):
>     out, i = "", 0
>     while i < len(text):
>         j = i
>         while j < len(text) and text[j] == text[i]:
>             j += 1
>         out += str(j - i) + text[i]
>         i = j
>     return out
>
> print(rle("WWWWWWBBBWWWWW"))   # 6W3B5W
> print(rle("COMPUTER"))         # 1C1O1M1P1U1T1E1R
> ```
>
> The second result shows the weakness. Data without runs becomes larger, because a count of 1 is added to every value. RLE suits simple graphics with large areas of one colour, such as icons and cartoons, and is poor for ordinary text, photographs and music.
>
> The cost is worth working out exactly. If each run needs $c$ bits for the count and $d$ bits for the value, then $r$ runs take $r(c + d)$ bits, compared with $nd$ for $n$ separate values. A run longer than the largest count, for instance 300 with an 8-bit count whose limit is 255, must be split into two.


## 7.3 Dictionary-based compression

> [!sec]- Read 7.3
> **Dictionary-based compression** finds sequences that occur many times, stores each one once in a dictionary, and replaces each occurrence with a short reference to its entry. It is lossless, and works well for text because words and parts of words repeat. ZIP uses a method of this kind.
>
> > [!example] A small dictionary
> > Text: `the cat and the dog and the bird` has 32 characters, including 7 spaces, so it needs 32 bytes in 8-bit ASCII.
> > Dictionary: 1 the, 2 cat, 3 and, 4 dog, 5 bird.
> > The text becomes `1 2 3 1 4 3 1 5`: 8 references.
> > There are 5 entries, so 3 bits are enough for a reference and the message is $8 \times 3 = 24$ bits, or 3 bytes, if spaces between words are assumed.
> > The dictionary itself holds $3+3+3+3+4 = 16$ characters, so it adds at least 16 bytes. The total is about 19 bytes.
>
> The dictionary has to be stored or sent along with the data, or be rebuilt by the receiver from the data itself. For very short texts the dictionary can outweigh the saving. The longer the text and the more repetition it has, the better the method does.
>
> Huffman coding is another lossless method. It gives short bit patterns to common characters and longer ones to rare characters, and no code is the start of another, so the bits can be read without separators. It is a GCSE topic for some boards, and returns in chapter 30 as an example of a greedy algorithm.
>
> ```python
> text = "the cat and the dog and the bird"
> words = []
> refs = []
> for w in text.split():
>     if w not in words:
>         words.append(w)
>     refs.append(words.index(w) + 1)
> print(words)    # ['the', 'cat', 'and', 'dog', 'bird']
> print(refs)     # [1, 2, 3, 1, 4, 3, 1, 5]
> ```


## 7.4 Encryption and the Caesar cipher

> [!sec]- Read 7.4
> **Encryption** turns data into a form that cannot be understood without the key. The original message is the **plaintext**, and the scrambled version is the **ciphertext**. The method is called the cipher and the secret value used with it is the **key**. Encryption does not stop data from being intercepted; it stops an interceptor from understanding it.
>
> A **Caesar cipher** is a substitution cipher in which every letter is moved the same number of places along the alphabet. Counting A as 0 and Z as 25, encryption with key $k$ is $c = (p + k) \bmod 26$ and decryption is $p = (c - k) \bmod 26$.
>
> > [!example] Encrypting YES with key 3
> > Y is 24: $(24 + 3) \bmod 26 = 1$, which is B.
> > E is 4: $4 + 3 = 7$, which is H.
> > S is 18: $18 + 3 = 21$, which is V.
> > The ciphertext is BHV.
>
> ```python
> def caesar(text, key):
>     out = ""
>     for ch in text:
>         out += chr((ord(ch) - 65 + key) % 26 + 65)
>     return out
>
> print(caesar("YES", 3), caesar("BHV", -3))   # BHV YES
> ```
>
> It is very easy to break. There are only 25 useful keys, so an attacker can try them all, which is a **brute-force attack**. **Frequency analysis** is even quicker with longer texts: E is the most common letter in English, so the most common letter in the ciphertext probably stands for E, and that reveals the key at once. The weakness is that each letter is always replaced by the same letter.


## 7.5 The Vernam cipher

> [!sec]- Read 7.5
> The **Vernam cipher**, also called the one-time pad, combines each bit of the plaintext with a bit of the key using XOR. XOR is used because applying the same key twice gives back the original: $(p \oplus k) \oplus k = p$. Encryption and decryption are therefore the same operation. This cipher is on the AQA specification.
>
> > [!example] Encrypting one character
> > Plaintext `H` in 7-bit ASCII: `1001000`.
> > Key: `0110101`.
> > XOR column by column (1 where the bits differ): `1111101`.
> > To decrypt, XOR `1111101` with `0110101` to get `1001000` again.
>
> It offers **perfect security**, meaning that the ciphertext gives no information about the plaintext even to an attacker with unlimited computing power. That is only true under strict conditions:
> - the key must be truly random
> - the key must be at least as long as the plaintext
> - the key must be used once only, and then destroyed
> - the key must be shared securely and kept secret
>
> With such a key, every possible message of that length is equally likely, as for each one there is some key that would produce the ciphertext. So a brute-force attack finds every message and cannot tell which is right.
>
> All other ciphers have **computational security**: they can be broken in theory, but it would take far too long to be useful with present-day computers. The Vernam cipher is rarely used, because sending a random key as long as the message is as hard as sending the message itself.


## 7.6 Symmetric and asymmetric encryption

> [!sec]- Read 7.6
> In **symmetric encryption** the same key is used to encrypt and to decrypt. It is fast, so it is used for large amounts of data. AES is a widely used example. Its weakness is **key distribution**: the two sides need to share the key, and anyone who intercepts it can read everything.
>
> **Asymmetric encryption** uses a pair of related keys, a public key that anyone may know and a private key that is kept secret. What is encrypted with one key of the pair can be decrypted only with the other. To send Asha a secret, Ben encrypts it with Asha's public key, and only Asha's private key can decrypt it. No secret has to be sent first. The price is speed, since asymmetric methods are far slower.
>
> In practice the two are combined. An asymmetric method is used to agree a new symmetric **session key**, and the rest of the conversation is then encrypted with that. HTTPS works in this way.
>
> A **digital signature** shows who sent a message and that it has not been changed. The sender hashes the message and encrypts the hash with the sender's own private key. The receiver decrypts the signature with the sender's public key, hashes the received message, and compares the two results. If they match, the message is genuine.
>
> A **digital certificate** is issued by a trusted certificate authority and shows that a public key really belongs to the person or website named. Without it, an attacker could offer their own public key and pretend to be somebody else.


## 7.7 Hashing

> [!sec]- Read 7.7
> A **hash function** turns an input of any size into an output of fixed size, called the hash or digest. It is a **one-way function**: it is easy to compute but there is no practical way to work back from the hash to the input. That is the key difference from encryption, which is designed to be reversed by whoever holds the key.
>
> A good cryptographic hash function has these properties:
> - the same input always gives the same hash
> - a tiny change in the input gives a completely different hash
> - it is infeasible to find two inputs with the same hash (a **collision**)
>
> Hashing is used to store passwords. The system keeps only the hash, and at log-in it hashes what was typed and compares. If the file is stolen, the passwords are not directly revealed. A **salt**, which is a random value added to each password before hashing, means that two users with the same password have different hashes, and that tables of ready-made hashes are useless.
>
> Hashes also check that a download has not been altered, form part of digital signatures and decide where items go in a hash table (chapter 12).
>
> ```python
> import hashlib
> for word in ("cat", "cab"):
>     print(word, hashlib.sha256(word.encode()).hexdigest()[:12])
> # cat 77af778b51ab
> # cab 6548d955790a
>
> def simple_hash(text, size):
>     return sum(ord(c) for c in text) % size
>
> print(simple_hash("cat", 11), simple_hash("act", 11))   # 4 4
> ```
>
> The simple hash is fine for teaching but not for security: any word with the same letters gives the same value.

## Key Terms

[[07 Definitions#Lossless compression|lossless compression]], [[07 Definitions#Lossy compression|lossy compression]], [[07 Definitions#Run-length encoding|run-length encoding]], [[07 Definitions#Dictionary-based compression|dictionary-based compression]], [[07 Definitions#Plaintext|plaintext]], [[07 Definitions#Ciphertext|ciphertext]], [[07 Definitions#Caesar cipher|caesar cipher]], [[07 Definitions#Vernam cipher|vernam cipher]], [[07 Definitions#Symmetric encryption|symmetric encryption]], [[07 Definitions#Asymmetric encryption|asymmetric encryption]], [[07 Definitions#Digital signature|digital signature]], [[07 Definitions#Digital certificate|digital certificate]], [[07 Definitions#Hash function|hash function]], [[07 Definitions#Salt|salt]]

## Summary

Compression makes data smaller, encryption makes it unreadable without a key, and hashing turns it into a short fingerprint that cannot be reversed.

---
Worked problems are in [[07 Practice Questions]] and the chapter paper is [[07 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 7})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 7, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
