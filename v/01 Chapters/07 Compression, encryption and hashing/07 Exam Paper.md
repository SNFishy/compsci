---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 7
page: "paper"
paper: "CH07"
marks: 54
type: "paper"
markscheme: "07 Mark Scheme"
chapters: [7]
tags: ["oc/paper", "oc/ch07"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 7"]]})
```

> [!tabs]
> [[07 Source Notes|Source]] [[07 Simple Notes|Simple]] [[07 Derivations|Proofs]] [[07 Flashcards|Flashcards]] [[07 Practice Questions|Questions]] **Paper** [[07 Mark Scheme|Mark scheme]] [[07 Definitions|Defs]] [[07 Equations|Eqns]] [[06 Exam Paper|◀ 6]] [[08 Exam Paper|8 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/07 Compression, encryption and hashing/07 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH07 · Chapter paper
> **Chapter 7: Compression, encryption and hashing**
> Time allowed: **1 hour** · Total: **54 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[07 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/07 Compression, encryption and hashing/07 Exam Paper.md", "code": "CH07", "mins": 60, "qs": [[1, 10], [2, 10], [3, 10], [4, 9], [5, 9], [6, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH07", "paper": "01 Chapters/07 Compression, encryption and hashing/07 Exam Paper.md", "marks": 54, "mins": 60, "chapter": 7})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH07", "where": "paper", "marks": 54, "ms": "01 Chapters/07 Compression, encryption and hashing/07 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/07 Compression, encryption and hashing/07 Exam Paper.md", "ms": "01 Chapters/07 Compression, encryption and hashing/07 Mark Scheme.md", "code": "CH07", "marks": 54})
```

<span class="xq">1</span> This question is about **size after compression**.

<span class="xp">(a)</span> A row of 120 pixels with 2 bits per pixel contains 6 runs. Run-length encoding stores each run as a 6-bit count and a 2-bit colour. How many bits does the encoded row need? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A plaintext `1010011` was encrypted with the Vernam cipher to give `0011101`. Find the 7 bits of the key. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A simple hash function adds up the positions of the letters in the alphabet (A = 1, B = 2, up to Z = 26) and takes the total MOD 17. Find the hash of `WIZA`. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> `YKZA` was made with a Caesar cipher that shifts each letter 22 places forward. Decrypt it. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> Compress `AACCCCCCBBAAAAACCCCCCC` with run-length encoding. Write each run as its count followed by its letter, including counts of 1. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **number of keys**.

<span class="xp">(a)</span> 18 people want to exchange messages in private, with a separate symmetric key for every pair. How many keys are needed altogether? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Run-length encoding writes each run as a count followed by a letter. Decode `5R6B5R5B`. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A hash starts at 0. For each letter in turn (A = 1, B = 2, up to Z = 26) it becomes (hash × 5 + letter) MOD 13. Find the hash of `BYT`. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A file of 580 MB is compressed to 29 MB. Find the compression ratio (original size divided by compressed size). <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> Encrypt `STACK` with a Caesar cipher that shifts each letter 8 places forward. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **size after compression**.

<span class="xp">(a)</span> A row of 120 pixels with 4 bits per pixel contains 6 runs. Run-length encoding stores each run as a 4-bit count and a 4-bit colour. How many bits are saved by encoding the row? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A hash starts at 0. For each letter in turn (A = 1, B = 2, up to Z = 26) it becomes (hash × 5 + letter) MOD 11. Find the hash of `ZEB`. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Run-length encoding writes each run as a count followed by a letter. Decode `6R7G6R7B6R3B`. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A file of 130 MB is compressed to 26 MB. By what percentage has its size been reduced? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **size after compression**.

<span class="xp">(a)</span> A row of 64 pixels with 3 bits per pixel contains 7 runs. Run-length encoding stores each run as a 5-bit count and a 3-bit colour. How many bits are saved by encoding the row? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> 19 people use asymmetric encryption, each with their own public and private key. How many keys are there altogether? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Run-length encoding writes each run as a count followed by a letter. Decode `4B2W5B3W`. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A simple hash function adds up the positions of the letters in the alphabet (A = 1, B = 2, up to Z = 26) and takes the total MOD 23. Find the hash of `PROX`. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> A file of 128 MB is compressed to 32 MB. Find the compression ratio (original size divided by compressed size). <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **compression ratio**.

<span class="xp">(a)</span> A file of 200 MB is compressed to 20 MB. By what percentage has its size been reduced? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Run-length encoding writes each run as a count followed by a letter. Decode `7W4B5W4B`. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> 32 people use asymmetric encryption, each with their own public and private key. How many keys are there altogether? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A row of 80 pixels with 3 bits per pixel contains 10 runs. Run-length encoding stores each run as a 5-bit count and a 3-bit colour. How many bits does the encoded row need? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> `GSHI` was made with a Caesar cipher that shifts each letter 4 places forward. Decrypt it. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> An online shop needs to protect its customers' passwords, card payments and messages. Discuss how hashing and the two kinds of encryption should be used. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
