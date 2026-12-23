---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "markscheme"
paper: "AP1-09"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "AP1-09"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/AP1-09 Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "AP1-09", "where": "ms", "marks": 100})
```

> [!ms] AP1-09 Mark Scheme · A-level Paper 1 · Programming, data structures and algorithms · Paper 9
> Maximum mark **100**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | The time is multiplied by $k^2$ with $k = 3$, which is 9. ✓ <br> Answer: $63$ ✓ | 2 | M1 A1 | Final answer $63$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | For an A object, g gives 3, so h gives $3 \times 2 = 6$. ✓ <br> B inherits h, but `self.g()` finds B's own g first, which gives 4. ✓ <br> Answer: $\texttt{6,\ 8}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{6,\ 8}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | p and q are separate objects. p has $86 + 12 = 98$. ✓ <br> q has $71 - 5 = 66$. ✓ <br> Answer: $\texttt{98,\ 66}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{98,\ 66}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | Items before it: $6 \times 15 + 11 = 101$. ✓ <br> Correct method shown ✓ <br> Answer: $6{,}604$ ✓ | 3 | M1 M1 A1 | Final answer $6{,}604$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | After enqueuing 2, the rear is at $(0 + 2) \bmod 7 = 2$. ✓ <br> After dequeuing 4, the front is at $(3 + 4) \bmod 7 = 0$. ✓ <br> Answer: $\texttt{0,\ 2}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{0,\ 2}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | S0 reads 1: write 0, move right, go to S0. ✓ <br> S0 reads 1: write 0, move right, go to S0. ✓ <br> S0 reads B: write 0, move right, go to Halt. ✓ <br> Answer: $\texttt{000010}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{000010}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | There are 4 choices for each of the 4 positions. ✓ <br> Answer: $256$ ✓ | 2 | M1 A1 | Final answer $256$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | Only the first true branch runs. ✓ <br> Answer: $7$ ✓ | 2 | M1 A1 | Final answer $7$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | `i` takes the values 5, 7, 9. ✓ <br> The amounts added are 11, 15, 19. ✓ <br> Answer: $45$ ✓ | 3 | M1 M1 A1 | Final answer $45$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | $226 \operatorname{MOD} 60 = 226 - 180 = 46$. ✓ <br> Answer: $\texttt{3,\ 46}$ ✓ | 2 | M1 A1 | Final answer $\texttt{3,\ 46}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | m adds up the rises between neighbouring items and c counts the rises. ✓ <br> Work along the list, updating m and c only when the condition is true. ✓ <br> Answer: $\texttt{25,\ 1}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{25,\ 1}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (b) | Each decision doubles the number of paths. ✓ <br> Answer: $8$ ✓ | 2 | M1 A1 | Final answer $8$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (c) | The output is 27, but the right total is 35. ✓ <br> Answer: $8$ ✓ | 2 | M1 A1 | Final answer $8$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 7
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 7 (a) | f(2) = 5. ✓ <br> f(5) = 17. ✓ <br> Answer: $23$ ✓ | 3 | M1 M1 A1 | Final answer $23$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (b) | The calls are g(6, 8), g(12, 4), g(24, 2), g(48, 1), g(96, 0). ✓ <br> The last call is the base case, and the results are then passed back up. ✓ <br> Answer: $48$ ✓ | 3 | M1 M1 A1 | Final answer $48$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (c) | $f(7) = 19$. ✓ <br> Answer: $367$ ✓ | 2 | M1 A1 | Final answer $367$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 8
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 8 (a) | lo = 0, hi = 3, mid = 1: compare with 56. ✓ <br> lo = 3, hi = 3, mid = 3: compare with 75. ✓ <br> Answer: $\texttt{76,\ 56,\ 57,\ 75}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{76,\ 56,\ 57,\ 75}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (b) | After inserting 55: 17, 19, 55, 60, 43, 11. ✓ <br> After inserting 60: 17, 19, 55, 60, 43, 11. ✓ <br> Answer: $\texttt{17,\ 19,\ 55,\ 60,\ 43,\ 11}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{17,\ 19,\ 55,\ 60,\ 43,\ 11}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (c) | Compare 16 and 48: take 16. ✓ <br> Compare 34 and 48: take 34. ✓ <br> Answer: $3$ ✓ | 3 | M1 M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 9
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 9 (a) | f(S) = 14, f(V) = 11, f(Q) = 12, f(U) = 21. ✓ <br> Answer: V ✓ | 2 | M1 A1 | Final answer $\text{V}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (b) | Left subtree: E, R, C. ✓ <br> Right subtree: D. ✓ <br> Answer: $\texttt{E,\ R,\ C,\ D,\ K}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{E,\ R,\ C,\ D,\ K}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (c) | The root is 28. ✓ <br> 28 has right child 54; 54 has left child 32 and right child 66; 66 has left child 62; 32 has left child 29 and right child 42; 62 has left child 60. ✓ <br> Post-order visits left, right, node. ✓ <br> Answer: $\texttt{29,\ 42,\ 32,\ 60,\ 62,\ 66,\ 54,\ 28}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{29,\ 42,\ 32,\ 60,\ 62,\ 66,\ 54,\ 28}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 10
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 10 (a) | `i` takes the values 3, 5, 7, 9, 11. ✓ <br> The amounts added are 7, 11, 15, 19, 23. ✓ <br> Answer: $75$ ✓ | 3 | M1 M1 A1 | Final answer $75$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 10 (b) | Only the first true branch runs. ✓ <br> Answer: $31$ ✓ | 2 | M1 A1 | Final answer $31$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 10 (c) | $67 \operatorname{MOD} 12 = 67 - 60 = 7$. ✓ <br> Answer: $\texttt{5,\ 7}$ ✓ | 2 | M1 A1 | Final answer $\texttt{5,\ 7}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 10 (d) | `y <= 7` is True. ✓ <br> Answer: $\texttt{False}$ ✓ | 2 | M1 A1 | Final answer $\texttt{False}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 11
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 11 (a) | f(2) = 13. ✓ <br> f(5) = 61. ✓ <br> Answer: $85$ ✓ | 3 | M1 M1 A1 | Final answer $85$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 11 (b) | $f(8) = 24$. ✓ <br> Answer: $578$ ✓ | 2 | M1 A1 | Final answer $578$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 11 (c) | The calls are g(12, 15), g(24, 7), g(48, 3), g(96, 1), g(192, 0). ✓ <br> The last call is the base case, and the results are then passed back up. ✓ <br> Answer: $180$ ✓ | 3 | M1 M1 A1 | Final answer $180$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 11 (d) | For n below 3 the value is 3. ✓ <br> t(3) = 3 + 3 + 3 = 9. ✓ <br> Correct method shown ✓ <br> Answer: $15$ ✓ | 4 | M1 M1 M1 A1 | Final answer $15$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 12
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 12 (a) | The superclass constructor sets `w` to $20 + 4 = 24$ and `n` to 1. ✓ <br> Then `n` becomes $1 + 2 = 3$. ✓ <br> Answer: $72$ ✓ | 3 | M1 M1 A1 | Final answer $72$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 12 (b) | $4 + 7 + 3 = 14$ option classes. ✓ <br> Answer: $15$ ✓ | 2 | M1 A1 | Final answer $15$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 12 (c) | Q overrides f, giving $6 \times 7 = 42$. ✓ <br> R has no f of its own, so it inherits P's version. ✓ <br> Answer: $\texttt{8,\ 8,\ 8,\ 42}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{8,\ 8,\ 8,\ 42}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 12 (d) | `q = p` copies the reference, so p and q are the same object. ✓ <br> Both calls change it: $36 + 27 - 13 = 50$. ✓ <br> Answer: $\texttt{50,\ 50}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{50,\ 50}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 12 (e) | $3 + 2 + 4 = 9$ option classes. ✓ <br> Answer: $10$ ✓ | 2 | M1 A1 | Final answer $10$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 13
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 13 (a) | The project is safety-critical, so risks must be identified and reduced ✓ <br> The spiral model suits it because each cycle includes risk analysis ✓ <br> Waterfall could also suit, as requirements are stable and full documentation is needed ✓ <br> Black-box testing should check every requirement, with boundary and erroneous data such as doses just over the limit ✓ <br> White-box testing should make sure that every branch of the code has been run ✓ <br> Acceptance testing by hospital staff is needed before use, while an ordinary public beta test would be unsafe ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
