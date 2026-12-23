---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 45
page: "source"
tags: ["oc/ch45", "oc/source"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 45"]]})
```

> [!tabs]
> **Source** [[45 Simple Notes|Simple]] [[45 Derivations|Proofs]] [[45 Flashcards|Flashcards]] [[45 Practice Questions|Questions]] [[45 Exam Paper|Paper]] [[45 Definitions|Defs]] [[45 Equations|Eqns]] [[44 Source Notes|◀ 44]] [[46 Source Notes|46 ▶]]

# 45 · Cryptography and network security

> [!lede]
> The full notes for chapter 45, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 45 · Source Notes
> Written for this site from read alongside *Security Engineering* (Anderson) and *An Introduction to Computer Networks* (Dordal), with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 45, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 45})
```

## Contents
[[#45.1 Goals, attackers and Kerckhoffs's principle|45.1]] · [[#45.2 Symmetric encryption|45.2]] · [[#45.3 Diffie-Hellman key exchange|45.3]] · [[#45.4 RSA|45.4]] · [[#45.5 Hashes, MACs and signatures|45.5]] · [[#45.6 Certificates and TLS|45.6]] · [[#45.7 Common attacks and defences|45.7]]

## 45.1 Goals, attackers and Kerckhoffs's principle

> [!sec]- Read 45.1
> Security work starts by saying what must be protected and from whom. The usual goals are:
>
> - **Confidentiality**: only the intended people can read the data.
> - **Integrity**: changes to the data are detected.
> - **Authentication**: you know who you are dealing with, or who sent a message.
> - **Non-repudiation**: a sender cannot later deny having signed something.
>
> A **threat model** states what an attacker can do. On a network we normally assume the worst: a passive attacker reads every packet, and an active one can also change, drop, repeat and invent them.
>
> **Kerckhoffs's principle** says that a system should stay secure even if everything about it except the key is public. Secret designs leak and are rarely well tested, while a leaked key can be replaced. So use published algorithms that have survived years of attack, from a well-known library, and never invent your own.
>
> The strength of a scheme is given in bits: $n$-bit security means that the best known attack needs about $2^n$ operations. Trying all keys is called **brute force**, and on average it succeeds after half of the keys.
>
> > [!example] How long is long enough?
> > Suppose an attacker tests $10^{12}$ keys per second.
> > A 56-bit key: $2^{55}$ tries on average is $3.6 \times 10^{16}$, taking about 10 hours.
> > A 128-bit key: $2^{127}$ tries is $1.7 \times 10^{38}$, taking about $5 \times 10^{18}$ years.
>
> Each extra bit doubles the work. That is why key length matters far more than the speed of computers, provided the algorithm has no weakness.


## 45.2 Symmetric encryption

> [!sec]- Read 45.2
> In **symmetric encryption** the same secret key encrypts and decrypts. It is fast, so it is used for bulk data.
>
> The **one-time pad** XORs the message with a truly random key of the same length. It is perfectly secret, because for any ciphertext every message of that length is equally possible. It is also impractical: the key is as long as the message, must be shared in advance and must never be reused. If two messages share a pad, then $c_1 \oplus c_2 = m_1 \oplus m_2$, and the key has vanished from the equation.
>
> **AES** is the standard **block cipher**. It scrambles 128-bit blocks under a key of 128, 192 or 256 bits. A **mode of operation** extends it to longer messages. ECB encrypts each block separately, so equal blocks give equal ciphertext and patterns show through. It should not be used. Counter mode encrypts successive counter values to make a stream of pseudo-random bits, and XORs this with the message.
>
> ```python
> import hashlib
>
> def keystream(key, nonce, n):              # a teaching model, not a real cipher
>     out, i = b"", 0
>     while len(out) < n:
>         out += hashlib.sha256(key + nonce + i.to_bytes(8, "big")).digest()
>         i += 1
>     return out[:n]
>
> def crypt(key, nonce, data):
>     return bytes(a ^ b for a, b in zip(data, keystream(key, nonce, len(data))))
>
> c = crypt(b"k" * 16, b"n1", b"meet at noon")
> print(crypt(b"k" * 16, b"n1", c))   # b'meet at noon'
> ```
>
> The **nonce** is a number used once. Repeating one under the same key repeats the stream, which is the reused pad again. Encryption alone does not give integrity either: flipping a bit of the ciphertext in counter mode flips the same bit of the message. Modern systems therefore use **authenticated encryption** (AEAD), such as AES-GCM or ChaCha20-Poly1305, which rejects any message that has been altered.
>
> With $n$ people who each need a private key with every other, there are $n(n-1)/2$ keys to distribute. That problem led to public-key methods.


## 45.3 Diffie-Hellman key exchange

> [!sec]- Read 45.3
> In 1976 Diffie and Hellman published a way for two people to agree a secret over a public channel. It rests on **modular exponentiation**. Given a prime $p$ and a base $g$, it is easy to compute $g^a \bmod p$ by repeated squaring, but no efficient classical method is known for finding $a$ from the result when $p$ is large. That is the **discrete logarithm problem**.
>
> Alice picks a secret $a$ and sends $A = g^a \bmod p$. Bob picks a secret $b$ and sends $B = g^b \bmod p$. Alice computes $B^a$ and Bob computes $A^b$. Both equal $g^{ab} \bmod p$.
>
> > [!example] Small numbers
> > $p = 23$, $g = 5$, Alice's secret is 6 and Bob's is 15.
> > Alice sends $5^6 \bmod 23 = 8$. Bob sends $5^{15} \bmod 23 = 19$.
> > Alice computes $19^6 \bmod 23 = 2$. Bob computes $8^{15} \bmod 23 = 2$.
> > The shared secret is 2. An eavesdropper sees 23, 5, 8 and 19.
>
> ```python
> p, g, a, b = 23, 5, 6, 15
> A, B = pow(g, a, p), pow(g, b, p)
> print(A, B, pow(B, a, p), pow(A, b, p))   # 8 19 2 2
> ```
>
> Real systems use primes of at least 2048 bits, or the same idea on **elliptic curves**, where 256-bit numbers give about 128-bit security.
>
> By itself the exchange does not say who is at the other end. A **man in the middle** can run one exchange with Alice and another with Bob, and pass messages between them while reading everything. The public values must therefore be authenticated, usually with signatures. If fresh secrets are used for each session and then deleted, stealing a long-term key later does not reveal old traffic. This is **forward secrecy**.


## 45.4 RSA

> [!sec]- Read 45.4
> **Public-key encryption** uses a pair of keys. Anyone may use the public key to encrypt, but only the holder of the private key can decrypt. RSA builds this from the difficulty of factorising.
>
> 1. Choose two large primes $p$ and $q$, and let $n = pq$.
> 2. Compute $\varphi(n) = (p-1)(q-1)$.
> 3. Choose $e$ with no factor in common with $\varphi(n)$.
> 4. Find $d$ with $ed \equiv 1 \pmod{\varphi(n)}$, using the extended Euclidean algorithm.
>
> The public key is $(n, e)$ and the private key is $d$. Encryption is $c = m^e \bmod n$ and decryption is $m = c^d \bmod n$.
>
> > [!example] A toy key
> > $p = 11$, $q = 13$: $n = 143$ and $\varphi = 10 \times 12 = 120$.
> > $e = 7$ has no common factor with 120. $7 \times 103 = 721 = 6 \times 120 + 1$, so $d = 103$.
> > Encrypt $m = 9$: $9^7 \bmod 143 = 48$.
> > Decrypt: $48^{103} \bmod 143 = 9$.
>
> ```python
> p, q, e = 11, 13, 7
> n, phi = p * q, (p - 1) * (q - 1)
> d = pow(e, -1, phi)          # modular inverse
> c = pow(9, e, n)
> print(n, phi, d, c, pow(c, d, n))   # 143 120 103 48 9
> ```
>
> It works because of Euler's theorem: $m^{\varphi(n)} \equiv 1 \pmod n$ when $m$ and $n$ have no common factor. Anyone who can factorise $n$ can compute $\varphi(n)$ and then $d$, so $n$ must be large, at least 2048 bits today.
>
> This textbook version is not safe to use. It is deterministic, so an attacker can encrypt guesses and compare them. Real RSA adds random **padding** (OAEP for encryption, PSS for signatures). Public-key operations are slow, so they are used to agree or protect a symmetric key, which then encrypts the data. This is **hybrid encryption**.
>
> A large quantum computer could break RSA and Diffie-Hellman with Shor's algorithm. No such machine is known to exist, but standards for **post-quantum** methods were published in 2024 and are being introduced, often alongside elliptic curves.


## 45.5 Hashes, MACs and signatures

> [!sec]- Read 45.5
> A **cryptographic hash** such as SHA-256 maps any input to a fixed-size digest. It should have three properties:
>
> - **Preimage resistance**: given a digest, it is infeasible to find an input that gives it.
> - **Second preimage resistance**: given an input, it is infeasible to find a different one with the same digest.
> - **Collision resistance**: it is infeasible to find any two inputs with the same digest.
>
> Collisions must exist, since there are more inputs than digests. By the **birthday bound**, a collision in an $n$-bit hash is expected after about $2^{n/2}$ random tries, so SHA-256 gives 128-bit security against collisions. MD5 and SHA-1 have known collisions and must not be used where that matters.
>
> A plain hash does not prove who sent a message, because anyone can recompute it. A **message authentication code** (MAC) mixes in a shared secret key. HMAC builds one from a hash.
>
> ```python
> import hmac, hashlib
>
> key = b"shared secret"
> tag = hmac.new(key, b"pay 10 pounds", hashlib.sha256).digest()
>
> def verify(msg, tag):
>     good = hmac.new(key, msg, hashlib.sha256).digest()
>     return hmac.compare_digest(good, tag)      # takes the same time wherever they differ
>
> print(verify(b"pay 10 pounds", tag), verify(b"pay 90 pounds", tag))   # True False
> ```
>
> A **digital signature** uses the private key to sign the hash of a message, and anyone can check it with the public key. Only a signature gives non-repudiation. With a MAC, both sides hold the same key, so either could have made the tag.
>
> > [!example] Storing passwords
> > Do not store passwords, or fast hashes of them.
> > Store a random **salt** and the result of a slow password hash such as Argon2id, scrypt or bcrypt.
> > The salt makes equal passwords look different and defeats tables computed in advance.
> > The slowness makes each guess expensive if the database is stolen.


## 45.6 Certificates and TLS

> [!sec]- Read 45.6
> A public key is useful only if you know whose it is. A **certificate** binds a name, such as a web address, to a public key, and is signed by a **certificate authority** (CA). Browsers and operating systems ship with a list of trusted root CAs. A server normally sends its own certificate and an intermediate one, forming a **chain of trust** up to a root.
>
> **TLS** combines all the tools in this chapter to protect a connection. In outline, TLS 1.3 goes like this:
>
> 1. The client sends a list of supported algorithms, a random value and its Diffie-Hellman public value.
> 2. The server replies with its choice, its own random value and its Diffie-Hellman public value.
> 3. Both sides compute the shared secret and derive symmetric keys from it. Everything after this point is encrypted.
> 4. The server sends its certificate, a signature over the handshake so far, and a MAC of the handshake.
> 5. The client checks the certificate chain, the name, the dates and the signature, and sends its own MAC.
> 6. Application data flows, protected by authenticated encryption.
>
> > [!example] What each part contributes
> > Diffie-Hellman: a fresh secret, with forward secrecy.
> > The signature: proof that the server owns the private key matching the certificate, which defeats a man in the middle.
> > The MAC of the handshake: proof that nobody altered the earlier messages, for example to force a weaker algorithm.
> > The AEAD: confidentiality and integrity for the data.
>
> The full handshake takes one round trip before the client can send data, compared with two in TLS 1.2. TLS does not hide everything. An observer still sees the addresses, the timing and the amount of data, and often the name of the server. Nor does it say that the site is honest, only that the connection really is with the named site.


## 45.7 Common attacks and defences

> [!sec]- Read 45.7
> Most real break-ins do not defeat the mathematics. They go round it, through people, software faults and poor settings.
>
> | Attack | Idea | Main defences |
> |---|---|---|
> | Phishing | Trick a person into giving away a secret | Hardware keys or passkeys, training, warnings |
> | Man in the middle | Sit between two parties and relay | TLS with proper certificate checks |
> | Replay | Send a recorded valid message again | Nonces, counters, timestamps |
> | SYN flood | Fill a server's table of half-open connections | SYN cookies, rate limits, filtering |
> | SQL injection | Get input treated as part of a query | Parameterised queries |
> | Cross-site scripting | Get input run as script in another user's browser | Escape output, content security policy |
> | Buffer overflow | Write past the end of an array | Memory-safe languages, bounds checks |
> | Credential stuffing | Try leaked passwords on other sites | Multi-factor authentication, rate limits |
>
> Injection attacks share one cause: data from outside is mixed with code. The cure is to keep the two apart, so that input is only ever treated as a value.
>
> A **firewall** filters packets by address, port and connection state. An **intrusion detection system** looks for suspicious patterns. Both help, but neither is enough, because attackers may already be inside. **Defence in depth** means using several independent layers, so that one failure is not a disaster.
>
> > [!example] Applying the layers to a web shop
> > Network: only port 443 is open to the public.
> > Transport: TLS everywhere, including between internal services.
> > Application: parameterised queries, escaped output and least-privilege database accounts.
> > People: multi-factor login for staff.
> > After a failure: logs, prompt updates and tested backups.
>
> Testing real systems for weaknesses needs the owner's permission. Doing so without it is a crime in the UK under the Computer Misuse Act 1990.

## Key Terms

[[45 Definitions#Confidentiality|confidentiality]], [[45 Definitions#Integrity|integrity]], [[45 Definitions#Symmetric encryption|symmetric encryption]], [[45 Definitions#Nonce|nonce]], [[45 Definitions#Authenticated encryption|authenticated encryption]], [[45 Definitions#Diffie-Hellman|diffie-hellman]], [[45 Definitions#Public-key encryption|public-key encryption]], [[45 Definitions#Cryptographic hash|cryptographic hash]], [[45 Definitions#Message authentication code|message authentication code]], [[45 Definitions#Digital signature|digital signature]], [[45 Definitions#Salt|salt]], [[45 Definitions#Certificate|certificate]], [[45 Definitions#Forward secrecy|forward secrecy]], [[45 Definitions#Man in the middle|man in the middle]]

## Summary

Keys, hashes and signatures let strangers talk privately over a network that anyone can listen to or tamper with.

---
Worked problems are in [[45 Practice Questions]] and the chapter paper is [[45 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 45})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 45, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
