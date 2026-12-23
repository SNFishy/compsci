---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 37
page: "markscheme"
paper: "CH37"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 37"]]})
```

> [!tabs]
> [[37 Source Notes|Source]] [[37 Simple Notes|Simple]] [[37 Derivations|Proofs]] [[37 Flashcards|Flashcards]] [[37 Practice Questions|Questions]] [[37 Exam Paper|Paper]] **Mark scheme** [[37 Definitions|Defs]] [[37 Equations|Eqns]] [[36 Exam Paper|◀ 36]] [[38 Exam Paper|38 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/37 TCP and UDP/37 Exam Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH37", "where": "ms", "marks": 60})
```

> [!ms] CH37 Mark Scheme · Chapter 37: TCP and UDP
> Maximum mark **60**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | Up to the loss: 1, 2, 4, 8, 9, 10. ✓ <br> The new `ssthresh` is 10 / 2 = 5, and `cwnd` becomes 1. ✓ <br> After the loss: 1, 2, 4, 5. ✓ <br> Answer: $\texttt{1,\ 2,\ 4,\ 8,\ 9,\ 10,\ 1,\ 2,\ 4,\ 5}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{1,\ 2,\ 4,\ 8,\ 9,\ 10,\ 1,\ 2,\ 4,\ 5}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | Bits in flight: 1000 × 1000000 × 0.2 = 200000000 bits. ✓ <br> Answer: $25{,}000{,}000$ ✓ | 2 | M1 A1 | Final answer $25{,}000{,}000$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | Window in bits: 32000 × 8 = 256000. ✓ <br> Per round trip: 256000 / 0.16 s = 1.6 Mbit/s. ✓ <br> Answer: $1.6\text{ Mbit/s}$ ✓ | 3 | M1 M1 A1 | Final answer $1.6\text{ Mbit/s}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (d) | Data bytes: 1200 + 400 + 500 = 2100. ✓ <br> Answer: $8{,}440$ ✓ | 2 | M1 A1 | Final answer $8{,}440$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | Bits in flight: 1000 × 1000000 × 0.2 = 200000000 bits. ✓ <br> Answer: $25{,}000{,}000$ ✓ | 2 | M1 A1 | Final answer $25{,}000{,}000$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | Sending time: 12000 / 2000000 s = 6 ms. ✓ <br> U = 10 × 6 / (10 + 6). ✓ <br> Answer: $100$ ✓ | 3 | M1 M1 A1 | Final answer $100$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | Window in bits: 500000 × 8 = 4000000. ✓ <br> Per round trip: 4000000 / 0.05 s = 80 Mbit/s. ✓ <br> Answer: $50\text{ Mbit/s}$ ✓ | 3 | M1 M1 A1 | Final answer $50\text{ Mbit/s}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (d) | RTTVAR = 0.75 × 10 + 0.25 × 64 = 23.5 ms. ✓ <br> SRTT = 0.875 × 160 + 0.125 × 96 = 152 ms. ✓ <br> Answer: $246\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $246\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | RTTVAR = 0.75 × 8 + 0.25 × 100 = 31 ms. ✓ <br> SRTT = 0.875 × 160 + 0.125 × 60 = 147.5 ms. ✓ <br> Answer: $271.5\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $271.5\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | The FIN uses one more number. ✓ <br> Answer: $10{,}639$ ✓ | 2 | M1 A1 | Final answer $10{,}639$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | Up to the loss: 1, 2, 4, 8, 9, 10. ✓ <br> The new `ssthresh` is 10 / 2 = 5, and `cwnd` becomes 5. ✓ <br> After the loss: 5, 6, 7, 8. ✓ <br> Answer: $\texttt{1,\ 2,\ 4,\ 8,\ 9,\ 10,\ 5,\ 6,\ 7,\ 8}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{1,\ 2,\ 4,\ 8,\ 9,\ 10,\ 5,\ 6,\ 7,\ 8}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (d) | Bits in flight: 20 × 1000000 × 0.06 = 1200000 bits. ✓ <br> Answer: $150{,}000$ ✓ | 2 | M1 A1 | Final answer $150{,}000$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | Bits in flight: 1000 × 1000000 × 0.04 = 40000000 bits. ✓ <br> Answer: $5{,}000{,}000$ ✓ | 2 | M1 A1 | Final answer $5{,}000{,}000$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | RTTVAR = 0.75 × 4 + 0.25 × 40 = 13 ms. ✓ <br> SRTT = 0.875 × 100 + 0.125 × 60 = 95 ms. ✓ <br> Answer: $147\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $147\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | Up to the loss: 1, 2, 4, 5, 6. ✓ <br> The new `ssthresh` is 6 / 2 = 3, and `cwnd` becomes 1. ✓ <br> After the loss: 1, 2, 3, 4. ✓ <br> Answer: $\texttt{1,\ 2,\ 4,\ 5,\ 6,\ 1,\ 2,\ 3,\ 4}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{1,\ 2,\ 4,\ 5,\ 6,\ 1,\ 2,\ 3,\ 4}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | Data bytes: 1300 + 100 + 300 = 1700. ✓ <br> Answer: $8{,}150$ ✓ | 2 | M1 A1 | Final answer $8{,}150$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | Up to the loss, each ACK rises by 1000. ✓ <br> After the loss the receiver still wants byte 7901, so it repeats that number. ✓ <br> Answer: $\texttt{6901,\ 7901,\ 7901,\ 7901,\ 7901,\ 7901}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{6901,\ 7901,\ 7901,\ 7901,\ 7901,\ 7901}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | Up to the loss: 1, 2, 4, 8, 9, 10. ✓ <br> The new `ssthresh` is 10 / 2 = 5, and `cwnd` becomes 1. ✓ <br> After the loss: 1, 2, 4, 5. ✓ <br> Answer: $\texttt{1,\ 2,\ 4,\ 8,\ 9,\ 10,\ 1,\ 2,\ 4,\ 5}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{1,\ 2,\ 4,\ 8,\ 9,\ 10,\ 1,\ 2,\ 4,\ 5}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | RTTVAR = 0.75 × 8 + 0.25 × 72 = 24 ms. ✓ <br> SRTT = 0.875 × 80 + 0.125 × 152 = 89 ms. ✓ <br> Answer: $185\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $185\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | the bandwidth-delay product is 1 Gbit/s × 0.25 s = 250 Mbit, about 31 MB ✓ <br> if the receive window or socket buffer is much smaller than this, throughput is limited to window divided by RTT ✓ <br> so window scaling must be enabled and the buffers enlarged ✓ <br> random loss causes the congestion window to be halved ✓ <br> adding one segment per RTT takes a very long time to recover when the RTT is 250 ms ✓ <br> remedies include a faster-recovering algorithm such as CUBIC, several parallel connections, or a server closer to the users ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
