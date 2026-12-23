---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 7
page: "flashcards"
tags: ["oc/ch07", "oc/flashcards"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 7"]]})
```

> [!tabs]
> [[07 Source Notes|Source]] [[07 Simple Notes|Simple]] [[07 Derivations|Proofs]] **Flashcards** [[07 Practice Questions|Questions]] [[07 Exam Paper|Paper]] [[07 Definitions|Defs]] [[07 Equations|Eqns]] [[06 Flashcards|◀ 6]] [[08 Flashcards|8 ▶]]

# 7 · Flashcards

> [!lede]
> 87 flashcards for chapter 7. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch07/definitions
Define: Lossless compression::Compression that allows the original data to be rebuilt exactly.
Define: Lossy compression::Compression that permanently removes some data to make the file smaller.
Define: Run-length encoding::A lossless method that replaces each run of identical values with one value and a count.
Define: Dictionary-based compression::A lossless method that replaces repeated sequences with references to entries in a dictionary.
Define: Plaintext::The original message before encryption.
Define: Ciphertext::The encrypted form of a message.
Define: Caesar cipher::A substitution cipher that moves every letter the same number of places along the alphabet.
Define: Vernam cipher::A cipher that combines the plaintext with a random key of at least the same length, used once, by XOR.
Define: Symmetric encryption::Encryption in which the same key is used to encrypt and to decrypt.
Define: Asymmetric encryption::Encryption that uses a pair of related keys, one public and one private.
Define: Digital signature::A hash of a message encrypted with the sender's private key, which shows who sent it and that it is unchanged.
Define: Digital certificate::A document from a certificate authority confirming that a public key belongs to a named owner.
Define: Hash function::A one-way function that turns an input of any size into an output of fixed size.
Define: Salt::A random value added to a password before hashing so that equal passwords have different hashes.

## Name the term
#flashcards/oc/ch07/terms
Which term means: Compression that allows the original data to be rebuilt exactly.::Lossless compression
Which term means: Compression that permanently removes some data to make the file smaller.::Lossy compression
Which term means: A lossless method that replaces each run of identical values with one value and a count.::Run-length encoding
Which term means: A lossless method that replaces repeated sequences with references to entries in a dictionary.::Dictionary-based compression
Which term means: The original message before encryption.::Plaintext
Which term means: The encrypted form of a message.::Ciphertext
Which term means: A substitution cipher that moves every letter the same number of places along the alphabet.::Caesar cipher
Which term means: A cipher that combines the plaintext with a random key of at least the same length, used once, by XOR.::Vernam cipher
Which term means: Encryption in which the same key is used to encrypt and to decrypt.::Symmetric encryption
Which term means: Encryption that uses a pair of related keys, one public and one private.::Asymmetric encryption
Which term means: A hash of a message encrypted with the sender's private key, which shows who sent it and that it is unchanged.::Digital signature
Which term means: A document from a certificate authority confirming that a public key belongs to a named owner.::Digital certificate
Which term means: A one-way function that turns an input of any size into an output of fixed size.::Hash function
Which term means: A random value added to a password before hashing so that equal passwords have different hashes.::Salt

## Equations
#flashcards/oc/ch07/equations
State the formula for: Compression ratio::$R = \frac{S_{\text{original}}}{S_{\text{compressed}}}$
In $R = \frac{S_{\text{original}}}{S_{\text{compressed}}}$, what does each symbol mean?::$R$ = compression ratio, $S_{\text{original}}$ = size before, $S_{\text{compressed}}$ = size after in the same units
When do you use: Compression ratio?::Use for comparing methods. A value below 1 means that the file has become larger.
State the formula for: Size after run-length encoding::$S = r(c + d)$
In $S = r(c + d)$, what does each symbol mean?::$S$ = size in bits, $r$ = number of runs, $c$ = bits for each count, $d$ = bits for each value
When do you use: Size after run-length encoding?::Use to decide whether RLE is worthwhile compared with $n \times d$ bits for $n$ values.
State the formula for: Caesar cipher::$C = (P + k) \bmod 26 \qquad P = (C - k) \bmod 26$
In $C = (P + k) \bmod 26 \qquad P = (C - k) \bmod 26$, what does each symbol mean?::$P$ = position of the plaintext letter with A as 0, $C$ = position of the ciphertext letter, $k$ = key
When do you use: Caesar cipher?::Use for encrypting and decrypting by hand.
State the formula for: XOR undoes itself::$(P \oplus K) \oplus K = P$
In $(P \oplus K) \oplus K = P$, what does each symbol mean?::$P$ = plaintext bits, $K$ = key bits
When do you use: XOR undoes itself?::Use when explaining why the Vernam cipher decrypts with the same operation.
State the formula for: Keys needed for n people::$N_{\text{sym}} = \frac{n(n-1)}{2} \qquad N_{\text{asym}} = 2n$
In $N_{\text{sym}} = \frac{n(n-1)}{2} \qquad N_{\text{asym}} = 2n$, what does each symbol mean?::$n$ = number of people who all need private links with each other, $N_{\text{sym}}$ = shared keys needed, $N_{\text{asym}}$ = public and private keys needed
When do you use: Keys needed for n people?::Use for showing how key distribution grows.

## Key facts
#flashcards/oc/ch07/facts
What does `AAAABBC` become with RLE in the form count then letter?::`4A2B1C`.
Which type of compression must be used for program code?::Lossless.
What are the two standard ways of breaking a Caesar cipher?::Brute force (try all 25 shifts) and frequency analysis.
Which logical operation does the Vernam cipher use?::XOR.
What conditions must a one-time pad key meet?::Truly random, at least as long as the message, used only once and kept secret.
Whose public key do you use to send a secret message?::The receiver's.
Whose private key makes a digital signature?::The sender's.
What is the key distribution problem?::Symmetric encryption needs the key to be shared first, and it could be intercepted.
What is the purpose of a digital certificate?::To confirm that a public key belongs to the person or site named.
Why add a salt to a password before hashing it?::So that equal passwords get different hashes and ready-made tables of hashes are useless.
What is the difference between hashing and encryption?::Encryption can be reversed with the key; hashing cannot be reversed.

## Explain why
#flashcards/oc/ch07/why
Why is lossy compression not used for a spreadsheet?::Every value matters, and lossy compression would permanently remove or change data.
Why can RLE make a file bigger?::If there are few runs, a count is stored with almost every value, which adds data and saves nothing.
Why is the Vernam cipher said to be perfectly secure?::With a random key as long as the message and used once, every possible plaintext is equally likely, so the ciphertext reveals nothing.
Why are symmetric and asymmetric encryption used together?::Asymmetric encryption shares the session key safely, and the faster symmetric encryption then protects the data.
Why are passwords stored as hashes?::A hash is one-way, so someone who steals the file cannot directly read the passwords.

## True or false
#flashcards/oc/ch07/truefalse
True or false: Lossless compression removes detail that people cannot notice.::False. That describes lossy compression. Lossless keeps everything.
True or false: A Caesar cipher with key 13 is decrypted by applying key 13 again.::True. $13 + 13 = 26$, which brings every letter back to where it started.
True or false: Encryption prevents a message from being intercepted.::False. It can still be intercepted, but not understood without the key.
True or false: Asymmetric encryption is generally slower than symmetric encryption.::True. This is why it is used mainly to share keys and make signatures.
True or false: A one-time pad stays secure if the key is reused for several messages.::False. Reusing it lets an attacker combine the ciphertexts and learn about the messages.
True or false: Changing one letter of a message changes its cryptographic hash completely.::True. This makes tampering easy to detect.
True or false: Dictionary compression needs the dictionary in order to decompress the data.::True. The references mean nothing without it, so it is stored, sent or rebuilt.

## Quick questions
#flashcards/oc/ch07/mcq
What is `5X2Y3X` when decoded from run-length encoding?::XXXXXYYXXX (5 X, then 2 Y, then 3 X. The order of the runs is kept.)
A Caesar cipher with key 5 encrypts W to which letter?::B (W is 22, and $(22 + 5) \bmod 26 = 1$, which is B.)
What is `1100 XOR 1010`?::0110 (XOR gives 1 where the bits differ, in the two middle columns.)
Asha signs a message to Ben. Which key does Ben use to check the signature?::Asha's public key (The signature was made with Asha's private key, so only Asha's public key will decrypt it.)
A 12 MB file is compressed to 3 MB. What is the compression ratio?::4 ($12 \div 3 = 4$, so the file is a quarter of its original size.)
Which image would RLE compress best?::A black and white line drawing (Large areas of a single colour give long runs.)
Six people each need a separate shared key with every other person. How many symmetric keys are needed?::15 ($\frac{6 \times 5}{2} = 15$.)
Which statement about a hash function is true?::The output has a fixed size whatever the size of the input (Collisions must exist because there are more inputs than outputs, but a good function makes them infeasible to find.)

## Cause and effect
#flashcards/oc/ch07/cause
What does this lead to: A photograph is saved as a JPEG many times over?::More detail is lost each time it is compressed again.
What does this lead to: A one-time pad key is used twice?::An attacker can compare the two ciphertexts, and perfect security is lost.
What does this lead to: A shared symmetric key is intercepted?::The attacker can read and forge all messages that use it.
What does this lead to: One character of a signed message is changed on the way?::The hashes do not match, so the change is detected.
What does this lead to: Two users choose the same password but have different salts?::Their stored hashes are different.
What does this lead to: A file has almost no repeated runs?::Run-length encoding makes it larger.

## Common mistakes
#flashcards/oc/ch07/mistakes
What is wrong with: "A hash can be decrypted with the right key."::Hashing is one-way and has no key for reversing it.
What is wrong with: "To send Asha a secret, encrypt it with your own private key."::Anyone could decrypt that with your public key. Use Asha's public key.
What is wrong with: "Lossy compression can be reversed with the right software."::The removed data is gone and cannot be recovered.
What is wrong with: "Encryption makes files smaller."::Its aim is secrecy. The ciphertext is about the same size as the plaintext.
What is wrong with: "`WWWB` in RLE is `3WB`."::Each run needs a count, so it is `3W1B`.

## Sequences
#flashcards/oc/ch07/order
Put in order: Setting up an encrypted web connection (simplified)::The browser asks the server for a secure connection → The server sends its digital certificate containing its public key → The browser checks the certificate with a trusted authority's key → The two sides use asymmetric methods to agree a session key → The page is sent using fast symmetric encryption with the session key
Put in order: Checking a password at log-in::The user types a password → The system finds the stored salt for that user → The salt and the typed password are hashed together → The result is compared with the stored hash → Access is allowed if the two match

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
