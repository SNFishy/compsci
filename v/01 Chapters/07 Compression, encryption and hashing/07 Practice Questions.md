---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 7
page: "questions"
tags: ["oc/ch07", "oc/questions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 7"]]})
```

> [!tabs]
> [[07 Source Notes|Source]] [[07 Simple Notes|Simple]] [[07 Derivations|Proofs]] [[07 Flashcards|Flashcards]] **Questions** [[07 Exam Paper|Paper]] [[07 Definitions|Defs]] [[07 Equations|Eqns]] [[06 Practice Questions|◀ 6]] [[08 Practice Questions|8 ▶]]

# 7 · Practice Questions

> [!lede]
> 30 questions for chapter 7

> [!about]- How this page works
> 16 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 7})
```

> [!list]- Show all 30 questions as one long list (for searching or printing)
> ### Question 7-1
> Compare lossy and lossless compression. [4]
>
> > [!mine]- Mark scheme
> > - Lossless allows the original to be rebuilt exactly ✓
> > - Lossy permanently removes some data ✓
> > - Lossy usually gives smaller files ✓
> > - Lossless suits text and code while lossy suits photos, sound and video ✓
>
>
> ### Question 7-2
> Describe how a digital signature is made and checked. [4]
>
> > [!mine]- Mark scheme
> > - The sender hashes the message ✓
> > - The hash is encrypted with the sender's private key ✓
> > - The receiver decrypts the signature using the sender's public key ✓
> > - The receiver hashes the message and compares the two hashes ✓
>
>
> ### Question 7-3
> Explain why the Caesar cipher is not secure. [3]
>
> > [!mine]- Mark scheme
> > - There are only 25 possible shifts ✓
> > - so they can all be tried quickly by brute force ✓
> > - Letter frequencies are kept, so frequency analysis reveals the shift ✓
>
>
> ### Question 7-4
> State the conditions needed for the Vernam cipher to be perfectly secure. [3]
>
> > [!mine]- Mark scheme
> > - The key must be truly random ✓
> > - The key must be at least as long as the plaintext ✓
> > - The key must be used only once and kept secret ✓
>
>
> ### Question 7-5
> Why is lossy compression not used for a spreadsheet? [2]
>
> > [!mine]- Model answer
> > Every value matters, and lossy compression would permanently remove or change data.
>
>
> ### Question 7-6
> Why can RLE make a file bigger? [2]
>
> > [!mine]- Model answer
> > If there are few runs, a count is stored with almost every value, which adds data and saves nothing.
>
>
> ### Question 7-7
> Why is the Vernam cipher said to be perfectly secure? [3]
>
> > [!mine]- Model answer
> > With a random key as long as the message and used once, every possible plaintext is equally likely, so the ciphertext reveals nothing.
>
>
> ### Question 7-8
> Why are symmetric and asymmetric encryption used together? [2]
>
> > [!mine]- Model answer
> > Asymmetric encryption shares the session key safely, and the faster symmetric encryption then protects the data.
>
>
> ### Question 7-9
> Why are passwords stored as hashes? [2]
>
> > [!mine]- Model answer
> > A hash is one-way, so someone who steals the file cannot directly read the passwords.
>
>
> ### Question 7-10
> True or false? Lossless compression removes detail that people cannot notice. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** That describes lossy compression. Lossless keeps everything.
>
>
> ### Question 7-11
> True or false? A Caesar cipher with key 13 is decrypted by applying key 13 again. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** $13 + 13 = 26$, which brings every letter back to where it started.
>
>
> ### Question 7-12
> True or false? Encryption prevents a message from being intercepted. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It can still be intercepted, but not understood without the key.
>
>
> ### Question 7-13
> True or false? Asymmetric encryption is generally slower than symmetric encryption. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** This is why it is used mainly to share keys and make signatures.
>
>
> ### Question 7-14
> True or false? A one-time pad stays secure if the key is reused for several messages. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Reusing it lets an attacker combine the ciphertexts and learn about the messages.
>
>
> ### Question 7-15
> True or false? Changing one letter of a message changes its cryptographic hash completely. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** This makes tampering easy to detect.
>
>
> ### Question 7-16
> True or false? Dictionary compression needs the dictionary in order to decompress the data. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** The references mean nothing without it, so it is stored, sent or rebuilt.
>
>
> ### Question 7-17
> Compress `BBBBBCCCCCCACCBBBBAAAAA` with run-length encoding. Write each run as its count followed by its letter, including counts of 1. [2]
>
> > [!mine]- Worked answer
> > The runs are 5 B, 6 C, 1 A, 2 C, 4 B, 5 A.
> > The encoded form is 5B6C1A2C4B5A.
> > **Answer: $\texttt{5B6C1A2C4B5A}$**
>
>
> ### Question 7-18
> A row of 64 pixels with 4 bits per pixel contains 13 runs. Run-length encoding stores each run as a 4-bit count and a 4-bit colour. How many bits does the encoded row need? [2]
>
> > [!mine]- Worked answer
> > Each run needs $4 + 4 = 8$ bits.
> > $13 \times 8 = 104$ bits (the original needs 256).
> > **Answer: $104$**
>
>
> ### Question 7-19
> A file of 32 MB is compressed to 4 MB. Find the compression ratio (original size divided by compressed size). [1]
>
> > [!mine]- Worked answer
> > $32 \div 4$.
> > The ratio is 8.
> > **Answer: $8$**
>
>
> ### Question 7-20
> `ZBHFR` was made with a Caesar cipher that shifts each letter 13 places forward. Decrypt it. [2]
>
> > [!mine]- Worked answer
> > Move each letter back 13 places: subtract 13 and take MOD 26.
> > Z to M, B to O, H to U, F to S, R to E.
> > The plaintext is MOUSE.
> > **Answer: $\texttt{MOUSE}$**
>
>
> ### Question 7-21
> A plaintext `1011000` was encrypted with the Vernam cipher to give `1010010`. Find the 7 bits of the key. [2]
>
> > [!mine]- Worked answer
> > Since plaintext XOR key gives the ciphertext, plaintext XOR ciphertext gives the key.
> > 1011000 XOR 1010010 is 0001010.
> > **Answer: $\texttt{0001010}$**
>
>
> ### Question 7-22
> 9 people want to exchange messages in private, with a separate symmetric key for every pair. How many keys are needed altogether? [2]
>
> > [!mine]- Worked answer
> > Each of the 9 people pairs with 8 others, and each pair is counted twice.
> > $9 \times 8 \div 2 = 36$ keys.
> > **Answer: $36$**
>
>
> ### Question 7-23
> A simple hash function adds up the positions of the letters in the alphabet (A = 1, B = 2, up to Z = 26) and takes the total MOD 17. Find the hash of `WIZA`. [2]
>
> > [!mine]- Worked answer
> > The positions are 23, 9, 26, 1.
> > They add up to 59.
> > $59 \operatorname{MOD} 17 = 8$.
> > **Answer: $8$**
>
>
> ### Question 7-24
> Compress `GGGGGRRRRRRGGB` with run-length encoding. Write each run as its count followed by its letter, including counts of 1. [2]
>
> > [!mine]- Worked answer
> > The runs are 5 G, 6 R, 2 G, 1 B.
> > The encoded form is 5G6R2G1B.
> > **Answer: $\texttt{5G6R2G1B}$**
>
>
> ### Question 7-25
> A row of 80 pixels with 4 bits per pixel contains 5 runs. Run-length encoding stores each run as a 4-bit count and a 4-bit colour. How many bits does the encoded row need? [2]
>
> > [!mine]- Worked answer
> > Each run needs $4 + 4 = 8$ bits.
> > $5 \times 8 = 40$ bits (the original needs 320).
> > **Answer: $40$**
>
>
> ### Question 7-26
> A file of 440 MB is compressed to 22 MB. By what percentage has its size been reduced? [2]
>
> > [!mine]- Worked answer
> > Saved: $440 - 22 = 418$ MB.
> > $418 \div 440 \times 100 = 95$%.
> > **Answer: $95$**
>
>
> ### Question 7-27
> Encrypt `DATA` with a Caesar cipher that shifts each letter 20 places forward. [2]
>
> > [!mine]- Worked answer
> > Count A as 0 and Z as 25, add the key and take MOD 26.
> > D to X, A to U, T to N, A to U.
> > The ciphertext is XUNU.
> > **Answer: $\texttt{XUNU}$**
>
>
> ### Question 7-28
> The letter `T` is `1010100` in 7-bit ASCII. Encrypt it with the Vernam cipher using the key `0101001`. Give 7 bits. [2]
>
> > [!mine]- Worked answer
> > XOR each pair of bits: 1 where they differ and 0 where they match.
> > 1010100 XOR 0101001 is 1111101.
> > **Answer: $\texttt{1111101}$**
>
>
> ### Question 7-29
> 10 people use asymmetric encryption, each with their own public and private key. How many keys are there altogether? [1]
>
> > [!mine]- Worked answer
> > Each person has 2 keys.
> > $2 \times 10 = 20$ keys.
> > **Answer: $20$**
>
>
> ### Question 7-30
> A simple hash function adds up the positions of the letters in the alphabet (A = 1, B = 2, up to Z = 26) and takes the total MOD 11. Find the hash of `QUEU`. [2]
>
> > [!mine]- Worked answer
> > The positions are 17, 21, 5, 21.
> > They add up to 64.
> > $64 \operatorname{MOD} 11 = 9$.
> > **Answer: $9$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
