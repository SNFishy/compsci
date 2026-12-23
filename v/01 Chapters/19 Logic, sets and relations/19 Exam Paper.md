---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 19
page: "paper"
paper: "CH19"
marks: 58
type: "paper"
markscheme: "19 Mark Scheme"
chapters: [19]
tags: ["oc/paper", "oc/ch19"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 19"]]})
```

> [!tabs]
> [[19 Source Notes|Source]] [[19 Simple Notes|Simple]] [[19 Derivations|Proofs]] [[19 Flashcards|Flashcards]] [[19 Practice Questions|Questions]] **Paper** [[19 Mark Scheme|Mark scheme]] [[19 Definitions|Defs]] [[19 Equations|Eqns]] [[18 Exam Paper|◀ 18]] [[20 Exam Paper|20 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/19 Logic, sets and relations/19 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH19 · Chapter paper
> **Chapter 19: Logic, sets and relations**
> Time allowed: **1 hour** · Total: **58 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[19 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/19 Logic, sets and relations/19 Exam Paper.md", "code": "CH19", "mins": 60, "qs": [[1, 10], [2, 10], [3, 11], [4, 11], [5, 11], [6, 5]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH19", "paper": "01 Chapters/19 Logic, sets and relations/19 Exam Paper.md", "marks": 58, "mins": 60, "chapter": 19})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH19", "where": "paper", "marks": 58, "ms": "01 Chapters/19 Logic, sets and relations/19 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/19 Logic, sets and relations/19 Exam Paper.md", "ms": "01 Chapters/19 Logic, sets and relations/19 Mark Scheme.md", "code": "CH19", "marks": 58})
```

<span class="xq">1</span> This question is about **propositional logic**.

<span class="xp">(a)</span> The truth table of $R \rightarrow (\neg (P \land Q))$ has 8 rows. In how many of them is the formula true? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> On the set of integers from 0 to 23, let a R b when a - b is a multiple of 6. List the equivalence class of 11 in ascending order. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> R is the relation {(1, 4), (3, 1), (3, 4), (4, 1)} on the integers from 1 to 4. How many pairs are in its transitive closure? Count pairs such as (1, 1) if they are in it. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> $\lvert A \rvert = 9$ and $\lvert B \rvert = 7$. How many elements does $A \times B$ have? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **relations**.

<span class="xp">(a)</span> On the set of integers from 0 to 22, let a R b when a - b is a multiple of 5. List the equivalence class of 1 in ascending order. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> The truth table of $(P \lor Q) \leftrightarrow R$ has 8 rows. In how many of them is the formula true? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A set has 9 elements. How many subsets does it have, including the empty set and the set itself? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> R is the relation {(1, 2), (2, 3), (2, 4), (3, 2)} on the integers from 1 to 4. How many pairs are in its transitive closure? Count pairs such as (1, 1) if they are in it. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **propositional logic**.

<span class="xp">(a)</span> The truth table of $(\neg P \lor Q) \lor \neg R$ has 8 rows. In how many of them is the formula true? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> On the set of integers from 0 to 34, let a R b when a - b is a multiple of 7. List the equivalence class of 8 in ascending order. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> $A = \{3, 5, 9, 11\}$, $B = \{2, 5, 9, 10, 12\}$ and $C = \{1, 2, 4, 5, 11\}$. List the members of $A \setminus (B \cap C)$ in ascending order. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> R is the relation {(1, 2), (4, 5), (5, 1), (5, 3)} on the integers from 1 to 5. How many pairs are in its transitive closure? Count pairs such as (1, 1) if they are in it. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **propositional logic**.

<span class="xp">(a)</span> The truth table of $(\neg (P \land Q)) \rightarrow R$ has 8 rows. In how many of them is the formula true? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A set has 8 elements. How many subsets does it have, including the empty set and the set itself? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> On the set of integers from 0 to 89, let a R b when a - b is a multiple of 6. How many equivalence classes does R have? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> R is the relation {(1, 4), (2, 1), (4, 2)} on the integers from 1 to 4. How many pairs are in its transitive closure? Count pairs such as (1, 1) if they are in it. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> $A = \{3, 6, 8, 12\}$, $B = \{1, 3, 5, 6, 8, 10\}$ and $C = \{2, 4, 7, 8, 10, 11\}$. List the members of $(A \setminus B) \cup (B \setminus A)$ in ascending order. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **propositional logic**.

<span class="xp">(a)</span> The truth table of $(P \rightarrow Q) \land R$ has 8 rows. In how many of them is the formula true? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> On the set of integers from 0 to 28, let a R b when a - b is a multiple of 3. How many equivalence classes does R have? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> $A = \{2, 6, 8, 12\}$, $B = \{2, 3, 5, 9, 10, 11\}$ and $C = \{2, 4, 5, 6, 9, 12\}$. List the members of $(A \cap B) \cup C$ in ascending order. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A set has 4 elements. How many subsets does it have, including the empty set and the set itself? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> R is the relation {(1, 2), (3, 4), (4, 1)} on the integers from 1 to 4. How many pairs are in its transitive closure? Count pairs such as (1, 1) if they are in it. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> Explain, with examples from computing, how relations and their properties are useful to a programmer. <span class="xm">[5]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
