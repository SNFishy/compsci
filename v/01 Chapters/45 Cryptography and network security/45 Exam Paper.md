---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 45
page: "paper"
paper: "CH45"
marks: 57
type: "paper"
markscheme: "45 Mark Scheme"
chapters: [45]
tags: ["oc/paper", "oc/ch45"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 45"]]})
```

> [!tabs]
> [[45 Source Notes|Source]] [[45 Simple Notes|Simple]] [[45 Derivations|Proofs]] [[45 Flashcards|Flashcards]] [[45 Practice Questions|Questions]] **Paper** [[45 Mark Scheme|Mark scheme]] [[45 Definitions|Defs]] [[45 Equations|Eqns]] [[44 Exam Paper|◀ 44]] [[46 Exam Paper|46 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/45 Cryptography and network security/45 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH45 · Chapter paper
> **Chapter 45: Cryptography and network security**
> Time allowed: **1 hour** · Total: **57 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[45 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/45 Cryptography and network security/45 Exam Paper.md", "code": "CH45", "mins": 60, "qs": [[1, 10], [2, 11], [3, 10], [4, 10], [5, 10], [6, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH45", "paper": "01 Chapters/45 Cryptography and network security/45 Exam Paper.md", "marks": 57, "mins": 60, "chapter": 45})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH45", "where": "paper", "marks": 57, "ms": "01 Chapters/45 Cryptography and network security/45 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/45 Cryptography and network security/45 Exam Paper.md", "ms": "01 Chapters/45 Cryptography and network security/45 Mark Scheme.md", "code": "CH45", "marks": 57})
```

<span class="xq">1</span> This question is about **security levels**.

<span class="xp">(a)</span> An ideal hash function has 96-bit digests. Finding a collision (any two inputs with the same digest) takes about $2^k$ tries. What is $k$? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> An RSA key has $n = 133$ and private exponent $d = 59$ (no padding). Decrypt the ciphertext $c = 4$. You may use a calculator or Python's `pow`. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> An RSA key uses the primes 5 and 23, and the public exponent $e = 13$. Find the private exponent $d$, the smallest positive number with $ed \equiv 1 \pmod{\varphi(n)}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> The ciphertext `01100001` was made with the one-time pad key `01000001`. What was the message? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **Diffie-Hellman**.

<span class="xp">(a)</span> In a Diffie-Hellman exchange $p = 19$ and $g = 3$. Alice's secret is 3. What public value does she send? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> An attacker tests $10^{8}$ keys per second. How many seconds, on average, does it take to find a 40-bit key by brute force? (On average, half of the keys are tried.) <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> The ciphertext `11101111` was made with the one-time pad key `01011111`. What was the message? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> 54 people each want a separate secret key with every other person, using symmetric encryption only. How many keys are needed in total? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> Encrypt the message $m = 204$ with the RSA public key $n = 299$, $e = 7$ (no padding). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **Diffie-Hellman**.

<span class="xp">(a)</span> In a Diffie-Hellman exchange $p = 17$ and $g = 7$. Alice's secret is 9, and she receives 6 from Bob. What is the shared secret? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> The ciphertext `00101111` was made with the one-time pad key `00101110`. What was the message? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> An RSA key has $n = 551$ and private exponent $d = 275$ (no padding). Decrypt the ciphertext $c = 108$. You may use a calculator or Python's `pow`. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> An attacker tests $10^{8}$ keys per second. How many seconds, on average, does it take to find a 44-bit key by brute force? (On average, half of the keys are tried.) <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **counting keys**.

<span class="xp">(a)</span> 8 people already share a separate symmetric key for every pair. 2 more people join. How many new keys are needed so that every pair still has its own key? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> An RSA key has $n = 253$ and private exponent $d = 13$ (no padding). Decrypt the ciphertext $c = 61$. You may use a calculator or Python's `pow`. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> The ciphertext `00010100` was made with the one-time pad key `11000011`. What was the message? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> An ideal hash function has 224-bit digests. Finding a preimage (an input with one given digest) takes about $2^k$ tries. What is $k$? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **counting keys**.

<span class="xp">(a)</span> 12 people each want a separate secret key with every other person, using symmetric encryption only. How many keys are needed in total? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> In a Diffie-Hellman exchange $p = 11$ and $g = 2$. Alice's secret is 6, and she receives 10 from Bob. What is the shared secret? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> An ideal hash function has 256-bit digests. Finding a preimage (an input with one given digest) takes about $2^k$ tries. What is $k$? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> An RSA key has $n = 221$ and private exponent $d = 55$ (no padding). Decrypt the ciphertext $c = 89$. You may use a calculator or Python's `pow`. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> Explain how TLS protects a customer who logs in to a bank over public Wi-Fi, and discuss what it does not protect against. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
