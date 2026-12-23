---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 38
page: "markscheme"
paper: "CH38"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 38"]]})
```

> [!tabs]
> [[38 Source Notes|Source]] [[38 Simple Notes|Simple]] [[38 Derivations|Proofs]] [[38 Flashcards|Flashcards]] [[38 Practice Questions|Questions]] [[38 Exam Paper|Paper]] **Mark scheme** [[38 Definitions|Defs]] [[38 Equations|Eqns]] [[37 Exam Paper|◀ 37]] [[39 Exam Paper|39 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/38 Routing and the network layer/38 Exam Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH38", "where": "ms", "marks": 59})
```

> [!ms] CH38 Mark Scheme · Chapter 38: Routing and the network layer
> Maximum mark **59**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | The next network starts 4096 addresses later, and the broadcast address is one before that. ✓ <br> Answer: $\texttt{192.168.31.255}$ ✓ | 2 | M1 A1 | Final answer $\texttt{192.168.31.255}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | D is final at distance 2. ✓ <br> C is final at distance 12. ✓ <br> Answer: $12$ ✓ | 3 | M1 M1 A1 | Final answer $12$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | Data: 1620 - 20 = 1600 bytes. ✓ <br> Largest data per fragment: 1200 - 20 = 1180, rounded down to a multiple of 8, gives 1176 bytes. ✓ <br> Answer: $2$ ✓ | 3 | M1 M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (d) | Through C: 8 + 13 = 21. ✓ <br> Answer: $6$ ✓ | 2 | M1 A1 | Final answer $6$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | The next network starts 1024 addresses later, and the broadcast address is one before that. ✓ <br> Answer: $\texttt{172.23.51.255}$ ✓ | 2 | M1 A1 | Final answer $\texttt{172.23.51.255}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | 5 host bits give 30 hosts, which is enough. ✓ <br> Answer: $27$ ✓ | 2 | M1 A1 | Final answer $27$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | The longest matching prefix is /16. ✓ <br> Answer: D ✓ | 2 | M1 A1 | Final answer $\text{D}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (d) | Through D: 6 + 12 = 18. ✓ <br> Answer: $5$ ✓ | 2 | M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (e) | Largest data per fragment: 1000 - 20 = 980, rounded down to a multiple of 8, gives 976 bytes. ✓ <br> 5 fragments are needed, and the first 4 carry 3904 bytes. ✓ <br> Answer: $196$ ✓ | 3 | M1 M1 A1 | Final answer $196$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | Through C: 7 + 11 = 18. ✓ <br> Answer: $8$ ✓ | 2 | M1 A1 | Final answer $8$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | The longest matching prefix is /8. ✓ <br> Answer: F ✓ | 2 | M1 A1 | Final answer $\text{F}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | The multiple of 64 at or below 145 is 128, so the network is 10.182.128.0. ✓ <br> Answer: $\texttt{10.182.128.0}$ ✓ | 2 | M1 A1 | Final answer $\texttt{10.182.128.0}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (d) | Host bits: 32 - 26 = 6. ✓ <br> Answer: $62$ ✓ | 2 | M1 A1 | Final answer $62$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (e) | Largest data per fragment: 1400 - 20 = 1380, rounded down to a multiple of 8, gives 1376 bytes. ✓ <br> 2 fragments are needed, and the first 1 carry 1376 bytes. ✓ <br> Answer: $904$ ✓ | 3 | M1 M1 A1 | Final answer $904$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | The next network starts 8192 addresses later, and the broadcast address is one before that. ✓ <br> Answer: $\texttt{172.24.159.255}$ ✓ | 2 | M1 A1 | Final answer $\texttt{172.24.159.255}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | 7 host bits give 126 hosts, which is enough. ✓ <br> Answer: $25$ ✓ | 2 | M1 A1 | Final answer $25$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | The longest matching prefix is /24. ✓ <br> Answer: C ✓ | 2 | M1 A1 | Final answer $\text{C}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | C is final at distance 1. ✓ <br> D is final at distance 9. ✓ <br> Answer: $9$ ✓ | 3 | M1 M1 A1 | Final answer $9$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (e) | Through D: 4 + 7 = 11. ✓ <br> Answer: $11$ ✓ | 2 | M1 A1 | Final answer $11$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | C is final at distance 4. ✓ <br> E is final at distance 17. ✓ <br> Answer: $\texttt{A,\ C,\ B,\ D,\ E}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{A,\ C,\ B,\ D,\ E}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | Largest data per fragment: 800 - 20 = 780, rounded down to a multiple of 8, gives 776 bytes. ✓ <br> Each offset rises by 776 / 8 = 97. ✓ <br> Answer: $\texttt{0,\ 97,\ 194}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{0,\ 97,\ 194}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | The longest matching prefix is /16. ✓ <br> Answer: A ✓ | 2 | M1 A1 | Final answer $\text{A}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | Host bits: 32 - 22 = 10. ✓ <br> Answer: $1{,}022$ ✓ | 2 | M1 A1 | Final answer $1{,}022$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | inside an autonomous system one organisation controls all the routers ✓ <br> so it can share the full topology and optimise a single cost, as OSPF does ✓ <br> between autonomous systems there is no shared measure of cost and little trust ✓ <br> operators do not want to reveal their internal topology ✓ <br> policy such as payment and contracts matters more than path length ✓ <br> BGP scales by advertising aggregated prefixes with AS paths, which also prevents loops ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
