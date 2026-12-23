---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 45
page: "questions"
tags: ["oc/ch45", "oc/questions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 45"]]})
```

> [!tabs]
> [[45 Source Notes|Source]] [[45 Simple Notes|Simple]] [[45 Derivations|Proofs]] [[45 Flashcards|Flashcards]] **Questions** [[45 Exam Paper|Paper]] [[45 Definitions|Defs]] [[45 Equations|Eqns]] [[44 Practice Questions|◀ 44]] [[46 Practice Questions|46 ▶]]

# 45 · Practice Questions

> [!lede]
> 28 questions for chapter 45

> [!about]- How this page works
> 16 written questions (short answers, proofs, explain-why, true or false) and 12 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 45})
```

> [!list]- Show all 28 questions as one long list (for searching or printing)
> ### Question 45-1
> Compare symmetric and public-key encryption. [4]
>
> > [!mine]- Mark scheme
> > - symmetric encryption uses the same key for both directions ✓
> > - public-key encryption uses a public key to encrypt and a private key to decrypt ✓
> > - symmetric encryption is much faster ✓
> > - public-key encryption avoids having to share a secret in advance ✓
>
>
> ### Question 45-2
> Explain how a digital signature is created and checked. [3]
>
> > [!mine]- Mark scheme
> > - the sender hashes the message ✓
> > - the sender uses their private key on the hash to make the signature ✓
> > - the receiver hashes the message and uses the sender's public key to check that the signature matches ✓
>
>
> ### Question 45-3
> State three checks that a browser makes on a server's certificate. [3]
>
> > [!mine]- Mark scheme
> > - the name matches the site requested ✓
> > - the certificate is within its dates or has not been withdrawn ✓
> > - it is signed by a chain leading to a trusted authority ✓
>
>
> ### Question 45-4
> Describe how a stolen password database can be made less useful to an attacker. [3]
>
> > [!mine]- Mark scheme
> > - store a random salt with each password hash ✓
> > - use a deliberately slow password hash such as Argon2 or bcrypt ✓
> > - so each guess is expensive and must be made separately for every user ✓
>
>
> ### Question 45-5
> Why is public-key encryption not used for all the data? [3]
>
> > [!mine]- Model answer
> > It is far slower than symmetric encryption, so it is used only to set up a shared symmetric key.
>
>
> ### Question 45-6
> Why does a plain hash sent with a message not give authentication? [3]
>
> > [!mine]- Model answer
> > An attacker who changes the message can simply compute a new hash, because no secret is involved.
>
>
> ### Question 45-7
> Why does plain Diffie-Hellman need authentication? [3]
>
> > [!mine]- Model answer
> > Without it an attacker can sit in the middle and agree a separate secret with each side.
>
>
> ### Question 45-8
> Why are password hashes made slow? [2]
>
> > [!mine]- Model answer
> > A normal login needs one hash, but an attacker with a stolen database must compute a hash for every guess, so slowness multiplies their cost.
>
>
> ### Question 45-9
> Why does a MAC not give non-repudiation? [2]
>
> > [!mine]- Model answer
> > Both parties hold the same key, so the receiver could have made the tag as easily as the sender.
>
>
> ### Question 45-10
> True or false? A secret encryption algorithm is safer than a well-studied public one. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Public algorithms have been tested by many experts, and secrecy should rest only in the key.
>
>
> ### Question 45-11
> True or false? A one-time pad used correctly cannot be broken by any amount of computing. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Every message of the same length is equally possible.
>
>
> ### Question 45-12
> True or false? A digital signature is made with the receiver's public key. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It is made with the sender's private key and checked with the sender's public key.
>
>
> ### Question 45-13
> True or false? No two inputs of SHA-256 have the same digest. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Collisions must exist, but none are known and finding one is believed to be infeasible.
>
>
> ### Question 45-14
> True or false? TLS hides which IP address you are talking to. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** The addresses in the packets are visible to the network.
>
>
> ### Question 45-15
> True or false? A valid certificate proves that a site is trustworthy. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It proves only that you are connected to the named site.
>
>
> ### Question 45-16
> True or false? Fresh Diffie-Hellman keys for each session give forward secrecy. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** The session secrets are deleted, so stealing the long-term key later does not reveal them.
>
>
> ### Question 45-17
> An RSA key uses the primes 17 and 23. What is $\varphi(n)$? [2]
>
> > [!mine]- Worked answer
> > $\varphi(n) = (p-1)(q-1)$.
> > 16 × 22 = 352.
> > **Answer: $352$**
>
>
> ### Question 45-18
> An RSA key has $n = 119$ and private exponent $d = 77$ (no padding). Decrypt the ciphertext $c = 81$. You may use a calculator or Python's `pow`. [3]
>
> > [!mine]- Worked answer
> > $m = c^d \bmod n = 81^{77} \bmod 119$.
> > Square and multiply, reducing each time: 81, 16, 18, 64, 4, 16, 30.
> > m = 30.
> > **Answer: $30$**
>
>
> ### Question 45-19
> In a Diffie-Hellman exchange $p = 19$ and $g = 10$. Alice's secret is 3, and she receives 16 from Bob. What is the shared secret? [3]
>
> > [!mine]- Worked answer
> > $K = B^a \bmod p = 16^{3} \bmod 19$.
> > Square and multiply: 16, 11.
> > K = 11.
> > **Answer: $11$**
>
>
> ### Question 45-20
> The ciphertext `00000000` was made with the one-time pad key `10000110`. What was the message? [2]
>
> > [!mine]- Worked answer
> > XOR with the key again to undo the encryption.
> > `00000000` XOR `10000110` = `10000110`.
> > **Answer: $\texttt{10000110}$**
>
>
> ### Question 45-21
> 55 people already share a separate symmetric key for every pair. 5 more people join. How many new keys are needed so that every pair still has its own key? [3]
>
> > [!mine]- Worked answer
> > Each new person needs a key with each of the 55 others: 5 × 55 = 275.
> > The new people also need keys between themselves: 5 × 4 / 2 = 10.
> > Total: 285.
> > **Answer: $285$**
>
>
> ### Question 45-22
> An attacker tests $10^{6}$ keys per second. How many seconds, on average, does it take to find a 52-bit key by brute force? (On average, half of the keys are tried.) [2]
>
> > [!mine]- Worked answer
> > Average number of tries: $2^{51}$ = 2251799813685248.
> > Divide by $10^{6}$: 2251799813.7 s.
> > **Answer: $2251799813.7\text{ s}$**
>
>
> ### Question 45-23
> An RSA key uses the primes 5 and 13, and the public exponent $e = 7$. Find the private exponent $d$, the smallest positive number with $ed \equiv 1 \pmod{\varphi(n)}$. [3]
>
> > [!mine]- Worked answer
> > $\varphi(n)$ = 4 × 12 = 48.
> > Find d so that 7d leaves remainder 1 on division by 48.
> > 7 × 7 = 49 = 1 × 48 + 1, so d = 7.
> > **Answer: $7$**
>
>
> ### Question 45-24
> Encrypt the message $m = 227$ with the RSA public key $n = 253$, $e = 3$ (no padding). [3]
>
> > [!mine]- Worked answer
> > $c = m^e \bmod n = 227^{3} \bmod 253$.
> > Square and multiply, reducing each time: 227, 134.
> > c = 134.
> > **Answer: $134$**
>
>
> ### Question 45-25
> In a Diffie-Hellman exchange $p = 29$ and $g = 3$. Alice's secret is 18, and she receives 10 from Bob. What is the shared secret? [3]
>
> > [!mine]- Worked answer
> > $K = B^a \bmod p = 10^{18} \bmod 29$.
> > Square and multiply: 10, 13, 24, 18, 5.
> > K = 5.
> > **Answer: $5$**
>
>
> ### Question 45-26
> Two messages were wrongly encrypted with the same one-time pad key. The ciphertexts are `11000011` and `10110100`, and the first message is known to be `10010111`. Find the second message. [3]
>
> > [!mine]- Worked answer
> > XOR the ciphertexts. The key cancels: `01110111` is the XOR of the two messages.
> > XOR this with the first message: `01110111` XOR `10010111`.
> > Second message: `11100000`.
> > **Answer: $\texttt{11100000}$**
>
>
> ### Question 45-27
> 96 people already share a separate symmetric key for every pair. 10 more people join. How many new keys are needed so that every pair still has its own key? [3]
>
> > [!mine]- Worked answer
> > Each new person needs a key with each of the 96 others: 10 × 96 = 960.
> > The new people also need keys between themselves: 10 × 9 / 2 = 45.
> > Total: 1005.
> > **Answer: $1{,}005$**
>
>
> ### Question 45-28
> An ideal hash function has 32-bit digests. Finding a preimage (an input with one given digest) takes about $2^k$ tries. What is $k$? [2]
>
> > [!mine]- Worked answer
> > For collisions the birthday bound gives half the digest length. For a preimage, every try matches with probability $1/2^n$.
> > k = 32.
> > **Answer: $32$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
