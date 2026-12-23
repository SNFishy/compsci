---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 23
page: "paper"
paper: "CH23"
marks: 61
type: "paper"
markscheme: "23 Mark Scheme"
chapters: [23]
tags: ["oc/paper", "oc/ch23"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 23"]]})
```

> [!tabs]
> [[23 Source Notes|Source]] [[23 Simple Notes|Simple]] [[23 Derivations|Proofs]] [[23 Flashcards|Flashcards]] [[23 Practice Questions|Questions]] **Paper** [[23 Mark Scheme|Mark scheme]] [[23 Definitions|Defs]] [[23 Equations|Eqns]] [[22 Exam Paper|◀ 22]] [[24 Exam Paper|24 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/23 Lists, amortisation and hash tables/23 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH23 · Chapter paper
> **Chapter 23: Lists, amortisation and hash tables**
> Time allowed: **1 hour** · Total: **61 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[23 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/23 Lists, amortisation and hash tables/23 Exam Paper.md", "code": "CH23", "mins": 60, "qs": [[1, 11], [2, 11], [3, 11], [4, 11], [5, 11], [6, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH23", "paper": "01 Chapters/23 Lists, amortisation and hash tables/23 Exam Paper.md", "marks": 61, "mins": 60, "chapter": 23})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH23", "where": "paper", "marks": 61, "ms": "01 Chapters/23 Lists, amortisation and hash tables/23 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/23 Lists, amortisation and hash tables/23 Exam Paper.md", "ms": "01 Chapters/23 Lists, amortisation and hash tables/23 Mark Scheme.md", "code": "CH23", "marks": 61})
```

<span class="xq">1</span> This question is about **hash functions**.

<span class="xp">(a)</span> A string hash starts with h = 0. For each character in turn it sets h = (h × 31 + v) mod 11, where v is 1 for a, 2 for b, and so on. What is the hash of "accb"? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A hash table with chaining has 7 slots and uses h(k) = k mod 7. The keys 52, 38, 75, 73, 80, 51, 11, 65, 33, 82 are inserted. How many keys are in the longest chain? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> An array starts empty with 20 slots. When an append finds it full, it is copied into a new array with 20 more slots. How many item copies are made in total during 143 appends? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A dynamic array starts empty with capacity 1. When an append finds it full, its capacity is multiplied by 3 and every item is copied. How many item copies are made in total during 210 appends? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **load factor**.

<span class="xp">(a)</span> A hash table with open addressing has 1000 slots and holds 800 keys. Use the uniform hashing bound $1/(1-\alpha)$ to find the greatest expected number of probes in an unsuccessful search, to 3 significant figures. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A dynamic array starts empty with capacity 2. When an append finds it full, its capacity is multiplied by 2 and every item is copied. How many item copies are made in total during 240 appends? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A string hash starts with h = 0. For each character in turn it sets h = (h × 31 + v) mod 13, where v is 1 for a, 2 for b, and so on. What is the hash of "cefg"? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> An array starts empty with 50 slots. When an append finds it full, it is copied into a new array with 50 more slots. How many item copies are made in total during 211 appends? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **dynamic arrays**.

<span class="xp">(a)</span> A dynamic array starts empty with capacity 4. When an append finds it full, its capacity is multiplied by 3 and every item is copied. How many item copies are made in total during 217 appends? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> An array starts empty with 5 slots. When an append finds it full, it is copied into a new array with 5 more slots. How many item copies are made in total during 75 appends? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A string hash starts with h = 0. For each character in turn it sets h = (h × 7 + v) mod 101, where v is 1 for a, 2 for b, and so on. What is the hash of "eahe"? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A binary counter holds 153, which is 10011001 in binary. How many bits change when 1 is added? Count a new leading 1 as a change. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **amortised analysis**.

<span class="xp">(a)</span> A binary counter starts at 0 and 1 is added 26 times. How many bit changes are there in total? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A hash table with linear probing has 1024 slots and holds 614 keys. Knuth's estimate for an unsuccessful search is $\frac{1}{2}\left(1 + \frac{1}{(1-\alpha)^2}\right)$ probes. Work it out to 3 significant figures. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A dynamic array starts empty with capacity 4. When an append finds it full, its capacity is multiplied by 2 and every item is copied. How many item copies are made in total during 170 appends? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A string hash starts with h = 0. For each character in turn it sets h = (h × 10 + v) mod 13, where v is 1 for a, 2 for b, and so on. What is the hash of "ahdb"? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **dynamic arrays**.

<span class="xp">(a)</span> An array starts empty with 20 slots. When an append finds it full, it is copied into a new array with 20 more slots. How many item copies are made in total during 147 appends? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A hash table with chaining has 8 slots and uses h(k) = k mod 8. The keys 27, 74, 69, 25, 23, 56, 49, 98, 105, 115, 92 are inserted. How many pairs of keys collide (have the same slot)? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A hash table has 7 slots numbered from 0, uses h(k) = k mod 7 and handles collisions with linear probing (the next slot, wrapping round). The keys 55, 70, 33, 35, 85 are inserted in that order into an empty table. In which slot is 85 stored? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A hash table with linear probing has 256 slots and holds 230 keys. Knuth's estimate for an unsuccessful search is $\frac{1}{2}\left(1 + \frac{1}{(1-\alpha)^2}\right)$ probes. Work it out to 3 significant figures. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A web service stores millions of session records and looks them up by a text identifier. Evaluate the use of a hash table for this job. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
