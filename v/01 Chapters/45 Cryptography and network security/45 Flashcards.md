---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 45
page: "flashcards"
tags: ["oc/ch45", "oc/flashcards"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 45"]]})
```

> [!tabs]
> [[45 Source Notes|Source]] [[45 Simple Notes|Simple]] [[45 Derivations|Proofs]] **Flashcards** [[45 Practice Questions|Questions]] [[45 Exam Paper|Paper]] [[45 Definitions|Defs]] [[45 Equations|Eqns]] [[44 Flashcards|◀ 44]] [[46 Flashcards|46 ▶]]

# 45 · Flashcards

> [!lede]
> 87 flashcards for chapter 45. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch45/definitions
Define: Confidentiality::Keeping data readable only by the intended people.
Define: Integrity::Making sure that any change to data is detected.
Define: Symmetric encryption::Encryption in which the same secret key is used to encrypt and decrypt.
Define: Nonce::A number used only once with a given key.
Define: Authenticated encryption::Encryption that also detects any change to the ciphertext.
Define: Diffie-Hellman::A method by which two parties agree a shared secret by exchanging public values.
Define: Public-key encryption::Encryption with a public key that can be undone only with the matching private key.
Define: Cryptographic hash::A function giving a fixed-size digest for which collisions and preimages are infeasible to find.
Define: Message authentication code::A tag computed from a message and a shared secret key that proves origin and integrity.
Define: Digital signature::A value made with a private key that anyone can check with the public key.
Define: Salt::A random value stored with a password hash so that equal passwords give different results.
Define: Certificate::A signed statement that binds a name to a public key.
Define: Forward secrecy::The property that stealing a long-term key does not reveal earlier sessions.
Define: Man in the middle::An attacker who sits between two parties and relays or alters their messages.

## Name the term
#flashcards/oc/ch45/terms
Which term means: Keeping data readable only by the intended people.::Confidentiality
Which term means: Making sure that any change to data is detected.::Integrity
Which term means: Encryption in which the same secret key is used to encrypt and decrypt.::Symmetric encryption
Which term means: A number used only once with a given key.::Nonce
Which term means: Encryption that also detects any change to the ciphertext.::Authenticated encryption
Which term means: A method by which two parties agree a shared secret by exchanging public values.::Diffie-Hellman
Which term means: Encryption with a public key that can be undone only with the matching private key.::Public-key encryption
Which term means: A function giving a fixed-size digest for which collisions and preimages are infeasible to find.::Cryptographic hash
Which term means: A tag computed from a message and a shared secret key that proves origin and integrity.::Message authentication code
Which term means: A value made with a private key that anyone can check with the public key.::Digital signature
Which term means: A random value stored with a password hash so that equal passwords give different results.::Salt
Which term means: A signed statement that binds a name to a public key.::Certificate
Which term means: The property that stealing a long-term key does not reveal earlier sessions.::Forward secrecy
Which term means: An attacker who sits between two parties and relays or alters their messages.::Man in the middle

## Equations
#flashcards/oc/ch45/equations
State the formula for: RSA::$c = m^e \bmod n, \qquad m = c^d \bmod n, \qquad ed \equiv 1 \pmod{\varphi(n)}$
In $c = m^e \bmod n, \qquad m = c^d \bmod n, \qquad ed \equiv 1 \pmod{\varphi(n)}$, what does each symbol mean?::$m$ = message, $c$ = ciphertext, $n$ = product of two primes, $e$ = public exponent, $d$ = private exponent
When do you use: RSA?::Use for small worked examples. Real RSA also needs random padding.
State the formula for: Euler's totient for two primes::$\varphi(pq) = (p-1)(q-1)$
In $\varphi(pq) = (p-1)(q-1)$, what does each symbol mean?::$p$, $q$ = different primes
When do you use: Euler's totient for two primes?::Use for finding $d$ when making an RSA key.
State the formula for: Diffie-Hellman::$K = B^a \bmod p = A^b \bmod p = g^{ab} \bmod p$
In $K = B^a \bmod p = A^b \bmod p = g^{ab} \bmod p$, what does each symbol mean?::$A$ = $g^a \bmod p$, $B$ = $g^b \bmod p$, $a$ = Alice's secret, $b$ = Bob's secret
When do you use: Diffie-Hellman?::Use for agreeing a shared secret over a public channel.
State the formula for: Number of pairwise keys::$N = \frac{n(n-1)}{2}$
In $N = \frac{n(n-1)}{2}$, what does each symbol mean?::$N$ = number of secret keys, $n$ = number of people
When do you use: Number of pairwise keys?::Use for showing why sharing symmetric keys by hand does not scale.
State the formula for: Birthday bound::$q \approx 2^{n/2}$
In $q \approx 2^{n/2}$, what does each symbol mean?::$q$ = tries before a collision is likely, $n$ = digest length in bits
When do you use: Birthday bound?::Use for choosing the length of a hash.

## Key facts
#flashcards/oc/ch45/facts
What does Kerckhoffs's principle say?::A system should be secure even if everything except the key is known.
What goes wrong if a one-time pad is used twice?::XORing the two ciphertexts cancels the key and leaves the XOR of the two messages.
What is wrong with ECB mode?::Equal plaintext blocks give equal ciphertext blocks, so patterns are visible.
Which hard problem protects Diffie-Hellman?::The discrete logarithm problem.
Which hard problem protects RSA?::Factorising the product of two large primes.
Which key encrypts a message to Bob?::Bob's public key.
Which key does Alice use to sign?::Her own private key.
How secure is SHA-256 against collisions?::About 128 bits, by the birthday bound.
What does a certificate authority do?::Signs certificates that bind names to public keys, after checking the applicant's control of the name.
Why does TLS use both public-key and symmetric methods?::Public-key methods set up and authenticate the keys. Symmetric methods are fast enough for the data.
What is the main defence against SQL injection?::Parameterised queries, which keep input separate from the query code.

## Explain why
#flashcards/oc/ch45/why
Why is public-key encryption not used for all the data?::It is far slower than symmetric encryption, so it is used only to set up a shared symmetric key.
Why does a plain hash sent with a message not give authentication?::An attacker who changes the message can simply compute a new hash, because no secret is involved.
Why does plain Diffie-Hellman need authentication?::Without it an attacker can sit in the middle and agree a separate secret with each side.
Why are password hashes made slow?::A normal login needs one hash, but an attacker with a stolen database must compute a hash for every guess, so slowness multiplies their cost.
Why does a MAC not give non-repudiation?::Both parties hold the same key, so the receiver could have made the tag as easily as the sender.

## True or false
#flashcards/oc/ch45/truefalse
True or false: A secret encryption algorithm is safer than a well-studied public one.::False. Public algorithms have been tested by many experts, and secrecy should rest only in the key.
True or false: A one-time pad used correctly cannot be broken by any amount of computing.::True. Every message of the same length is equally possible.
True or false: A digital signature is made with the receiver's public key.::False. It is made with the sender's private key and checked with the sender's public key.
True or false: No two inputs of SHA-256 have the same digest.::False. Collisions must exist, but none are known and finding one is believed to be infeasible.
True or false: TLS hides which IP address you are talking to.::False. The addresses in the packets are visible to the network.
True or false: A valid certificate proves that a site is trustworthy.::False. It proves only that you are connected to the named site.
True or false: Fresh Diffie-Hellman keys for each session give forward secrecy.::True. The session secrets are deleted, so stealing the long-term key later does not reveal them.

## Quick questions
#flashcards/oc/ch45/mcq
Alice wants to send Bob a message that only Bob can read. Which key does she use?::Bob's public key (Only Bob's private key can undo it.)
An RSA key uses p = 5 and q = 11. What are n and φ(n)?::55 and 40 (n = 5 × 11 and φ(n) = 4 × 10.)
Which property does encryption in plain counter mode NOT provide?::Integrity (Flipping a ciphertext bit flips the same plaintext bit without being noticed.)
How many symmetric keys do 20 people need if every pair shares its own?::190 (20 × 19 / 2.)
Why is a salt added to each password before hashing?::So that equal passwords give different hashes and precomputed tables fail (The salt is stored with the hash and is not secret.)
What does the server's signature in the TLS 1.3 handshake prove?::That the server holds the private key for the certificate (It ties the key exchange to the certificate's owner.)
A recorded, correctly encrypted payment message is sent a second time by an attacker. What stops it?::A nonce or counter that the receiver checks (The copy is valid cryptographically, so the receiver must recognise that it is old.)
A hash has 80-bit digests. About how many tries are needed to find a collision?::$2^{40}$ (The birthday bound is the square root of the number of digests.)

## Cause and effect
#flashcards/oc/ch45/cause
What does this lead to: A nonce is repeated with the same key in counter mode?::The two messages are encrypted with the same stream, and their XOR is revealed.
What does this lead to: The primes used in an RSA key are discovered?::Anyone can compute the private exponent and read or sign messages.
What does this lead to: Passwords are stored with a fast hash and no salt?::Common passwords can be found quickly with precomputed tables.
What does this lead to: A client skips the certificate check?::A man in the middle can pose as the server.
What does this lead to: A quantum computer that is large enough is built?::RSA and Diffie-Hellman could be broken by Shor's algorithm.
What does this lead to: One extra bit is added to a symmetric key?::A brute-force search takes twice as long.

## Common mistakes
#flashcards/oc/ch45/mistakes
What is wrong with: "To send a secret, encrypt it with your private key."::Use the receiver's public key. Anyone can undo something done with your private key.
What is wrong with: "Hashing is a kind of encryption."::A hash has no key and cannot be reversed. Encryption is meant to be reversed by the key holder.
What is wrong with: "Encryption guarantees that a message has not been changed."::Only authenticated encryption, a MAC or a signature does that.
What is wrong with: "A salt must be kept secret."::It is stored beside the hash. Its job is to be different for each user.
What is wrong with: "HTTPS means that a website is safe to trust."::It means that the connection to the named site is private and unaltered. The site itself could still be dishonest.

## Sequences
#flashcards/oc/ch45/order
Put in order: TLS 1.3 handshake in outline::The client sends its supported algorithms and a Diffie-Hellman value → The server sends its choice and its own Diffie-Hellman value → Both sides derive symmetric keys from the shared secret → The server sends its certificate and a signature over the handshake → The client checks the certificate and the signature → Application data is sent with authenticated encryption
Put in order: Making an RSA key pair::Choose two large random primes → Multiply them to get the modulus → Compute the totient from the two primes → Choose a public exponent with no factor in common with the totient → Find the private exponent as the inverse of the public one → Publish the modulus and public exponent, and keep the rest secret

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
