---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "markscheme"
paper: "AP1-08"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "AP1-08"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/AP1-08 Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "AP1-08", "where": "ms", "marks": 100})
```

> [!ms] AP1-08 Mark Scheme · A-level Paper 1 · Programming, data structures and algorithms · Paper 8
> Maximum mark **100**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | The time is multiplied by $k$ with $k = 4$, which is 4. ✓ <br> Answer: $56$ ✓ | 2 | M1 A1 | Final answer $56$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | Smaller items: 5. ✓ <br> Larger items: 84, 24, 56, 41, 77, 85, 44. ✓ <br> Answer: $\texttt{5,\ 16,\ 84,\ 24,\ 56,\ 41,\ 77,\ 85,\ 44}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{5,\ 16,\ 84,\ 24,\ 56,\ 41,\ 77,\ 85,\ 44}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | The output is 102, but the right total is 117. ✓ <br> Answer: $15$ ✓ | 2 | M1 A1 | Final answer $15$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | The values just outside, 3 and 35, should be rejected. ✓ <br> Answer: $\texttt{3,\ 4,\ 34,\ 35}$ ✓ | 2 | M1 A1 | Final answer $\texttt{3,\ 4,\ 34,\ 35}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | There are $2^{9} = 512$ paths. ✓ <br> Answer: $2{,}048$ ✓ | 2 | M1 A1 | Final answer $2{,}048$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | The matrix has 22 × 22 = 484 entries. ✓ <br> Each edge gives two 1s, so there are 436 ones. ✓ <br> Answer: $48$ ✓ | 3 | M1 M1 A1 | Final answer $48$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | Visit B. ✓ <br> Visit E. ✓ <br> Answer: $\texttt{D,\ A,\ B,\ F,\ C,\ E}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{D,\ A,\ B,\ F,\ C,\ E}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | Left subtree: N, D, H. ✓ <br> Right subtree: E, G, L. ✓ <br> Answer: $\texttt{J,\ N,\ D,\ H,\ E,\ G,\ L}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{J,\ N,\ D,\ H,\ E,\ G,\ L}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | Each swap of neighbours fixes exactly one pair that is in the wrong order, so count those pairs. ✓ <br> Smaller items to the right of each item: 39 has 5, 22 has 3, 11 has 2, 25 has 2, 8 has 1, 6 has 0. ✓ <br> Answer: $13$ ✓ | 3 | M1 M1 A1 | Final answer $13$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | After inserting 24: 24, 34, 63, 1, 57, 56. ✓ <br> After inserting 1: 1, 24, 34, 63, 57, 56. ✓ <br> Answer: $\texttt{1,\ 24,\ 34,\ 63,\ 57,\ 56}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{1,\ 24,\ 34,\ 63,\ 57,\ 56}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | lo = 0, hi = 5, mid = 2: compare with 36. ✓ <br> lo = 5, hi = 5, mid = 5: compare with 50. ✓ <br> Answer: $\texttt{54,\ 36,\ 47,\ 50}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{54,\ 36,\ 47,\ 50}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | $f(3) = 21$. ✓ <br> Answer: $444$ ✓ | 2 | M1 A1 | Final answer $444$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | f(2) = 22. ✓ <br> f(4) = 202. ✓ <br> Answer: $607$ ✓ | 3 | M1 M1 A1 | Final answer $607$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | The calls stop when the argument is 1 or less. ✓ <br> Answer: $4$ ✓ | 2 | M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | map gives [65, 5, 25, 10, 70]. ✓ <br> filter keeps the even values: [10, 70]. ✓ <br> Answer: $80$ ✓ | 3 | M1 M1 A1 | Final answer $80$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | 83 is more than 49: go right. ✓ <br> 83 is less than 93: go left. ✓ <br> Answer: $\texttt{48,\ 49,\ 68,\ 93,\ 83}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{48,\ 49,\ 68,\ 93,\ 83}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (b) | Left subtree: P, C, S. ✓ <br> Right subtree: A, E, T. ✓ <br> Answer: $\texttt{P,\ C,\ S,\ A,\ E,\ T,\ J}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{P,\ C,\ S,\ A,\ E,\ T,\ J}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (c) | Visit D (3): E = 5. ✓ <br> Visit B (6): no change. ✓ <br> Visit C (7): no change. ✓ <br> Answer: $5$ ✓ | 4 | M1 M1 M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 7
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 7 (a) | The new node takes over that pointer, so its Next is 4. ✓ <br> Then index 2 points to the new node at 5. ✓ <br> Answer: $\texttt{4,\ 5}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{4,\ 5}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (b) | After enqueuing 1, the rear is at $(0 + 1) \bmod 7 = 1$. ✓ <br> After dequeuing 3, the front is at $(3 + 3) \bmod 7 = 6$. ✓ <br> Answer: $\texttt{6,\ 1}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{6,\ 1}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (c) | Multiply matching components: $2 \times 2 = 4$, $-1 \times 6 = -6$. ✓ <br> Answer: $-2$ ✓ | 2 | M1 A1 | Final answer $-2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (d) | At `*`: pop 4 and 6, and push 24. ✓ <br> At `+`: pop 1 and 23, and push 24. ✓ <br> Answer: $24$ ✓ | 3 | M1 M1 A1 | Final answer $24$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 8
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 8 (a) | `q = p` copies the reference, so p and q are the same object. ✓ <br> Both calls change it: $74 + 14 - 11 = 77$. ✓ <br> Answer: $\texttt{77,\ 77}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{77,\ 77}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (b) | Q overrides f, giving $3 \times 4 = 12$. ✓ <br> R has no f of its own, so it inherits P's version. ✓ <br> Answer: $\texttt{12,\ 12,\ 12,\ 12}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{12,\ 12,\ 12,\ 12}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (c) | The superclass constructor sets `w` to $13 + 5 = 18$ and `n` to 1. ✓ <br> Then `n` becomes $1 + 3 = 4$. ✓ <br> Answer: $72$ ✓ | 3 | M1 M1 A1 | Final answer $72$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (d) | $2 + 5 + 4 = 11$ option classes. ✓ <br> Answer: $12$ ✓ | 2 | M1 A1 | Final answer $12$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 9
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 9 (a) | `i` takes the values 5, 7, 9, 11, 13. ✓ <br> The amounts added are 5, 3, 1, -1, -3. ✓ <br> Answer: $5$ ✓ | 3 | M1 M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (b) | `w[2:5]` is `OCE`. ✓ <br> Answer: $\texttt{OCE}$ ✓ | 2 | M1 A1 | Final answer $\texttt{OCE}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (c) | $440 \operatorname{MOD} 60 = 440 - 420 = 20$. ✓ <br> Answer: $\texttt{7,\ 20}$ ✓ | 2 | M1 A1 | Final answer $\texttt{7,\ 20}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (d) | Only the first true branch runs. ✓ <br> Answer: $3$ ✓ | 2 | M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (e) | The inner loop makes 6, 6, 6, 6, 6, 6, 6, 6, 6 passes for i = 0 to 8. ✓ <br> Answer: $54$ ✓ | 2 | M1 A1 | Final answer $54$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 10
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 10 (a) | S0 reads 0: output 0, go to S1. ✓ <br> S1 reads 0: output 0, go to S0. ✓ <br> Answer: $\texttt{00010}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{00010}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 10 (b) | S0 reads 0: go to S1. ✓ <br> S2 reads 1: go to S0. ✓ <br> Answer: $\texttt{S0}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{S0}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 10 (c) | There are 4 choices for each of the 5 positions. ✓ <br> Answer: $1{,}024$ ✓ | 2 | M1 A1 | Final answer $1{,}024$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 10 (d) | S0 reads 1: write 0, move right, go to S0. ✓ <br> S0 reads B: write 1, move right, go to Halt. ✓ <br> Correct method shown ✓ <br> Answer: $\texttt{0001}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{0001}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 11
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 11 (a) | Each patient's details suit a record, because the fields have different types ✓ <br> A hash table keyed by patient number allows fast look-up ✓ <br> Collisions must be handled, for example by chaining ✓ <br> A simple queue would see patients in order of arrival, which is not safe for urgent cases ✓ <br> A priority queue lets the most urgent patients be seen first, and keeps arrival order for equal priority ✓ <br> The structures should be dynamic because the number of patients is not known in advance ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
