---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 12
page: "paper"
paper: "CH12"
marks: 60
type: "paper"
markscheme: "12 Mark Scheme"
chapters: [12]
tags: ["oc/paper", "oc/ch12"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 12"]]})
```

> [!tabs]
> [[12 Source Notes|Source]] [[12 Simple Notes|Simple]] [[12 Derivations|Proofs]] [[12 Flashcards|Flashcards]] [[12 Practice Questions|Questions]] **Paper** [[12 Mark Scheme|Mark scheme]] [[12 Definitions|Defs]] [[12 Equations|Eqns]] [[11 Exam Paper|◀ 11]] [[13 Exam Paper|13 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/12 Data structures/12 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH12 · Chapter paper
> **Chapter 12: Data structures**
> Time allowed: **1 hour** · Total: **60 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[12 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/12 Data structures/12 Exam Paper.md", "code": "CH12", "mins": 60, "qs": [[1, 11], [2, 11], [3, 11], [4, 10], [5, 11], [6, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH12", "paper": "01 Chapters/12 Data structures/12 Exam Paper.md", "marks": 60, "mins": 60, "chapter": 12})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH12", "where": "paper", "marks": 60, "ms": "01 Chapters/12 Data structures/12 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/12 Data structures/12 Exam Paper.md", "ms": "01 Chapters/12 Data structures/12 Mark Scheme.md", "code": "CH12", "marks": 60})
```

<span class="xq">1</span> This question is about **vectors**.

<span class="xp">(a)</span> Find the dot product of $u = [1, -4, 1]$ and $v = [0, -2, 3]$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A hash table has positions 0 to 9. The hash function is key MOD 10, and collisions use linear probing (try the next position, going back to 0 after 9). The keys 22, 95, 85, 70, 96 are inserted in that order into an empty table. List the position of each key, in the same order, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A circular queue is held in an array with positions 0 to 7. The front item is at position 0 and the queue holds 3 items. Then 4 items are enqueued and 3 items are dequeued. Give the position of the front item and the position of the rear item afterwards, in that order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Convert `9 - (4 + 2) * 3` to reverse Polish notation. Operators of equal priority are done from left to right. Keep the numbers in the same order and put spaces between the symbols. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **reverse Polish notation**.

<span class="xp">(a)</span> Convert `2 * 9 - 9` to reverse Polish notation. Operators of equal priority are done from left to right. Keep the numbers in the same order and put spaces between the symbols. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A 2D array has 7 rows and 11 columns, with items of 8 bytes each, stored row by row from address 2900. Rows and columns are numbered from 0. What is the address of the item in row 4, column 9? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A circular queue is held in an array with positions 0 to 7. The front item is at position 1 and the queue holds 3 items. Then 5 items are enqueued and 1 item is dequeued. Give the position of the front item and the position of the rear item afterwards, in that order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A linked list is held in this table, with the start pointer equal to 3.

| Index | Data | Next |
|---|---|---|
| 0 | Fox | null |
| 1 | Bee | 4 |
| 2 | Cat | 1 |
| 3 | Elk | 2 |
| 4 | Hen | 0 |

List the data in the order of the linked list, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **vectors**.

<span class="xp">(a)</span> Find the dot product of $u = [9, 4]$ and $v = [-3, 2]$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Evaluate the reverse Polish expression `4 8 6 7 + - +`. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A circular queue is held in an array with positions 0 to 5. The front item is at position 0 and the queue holds 3 items. Then 3 items are enqueued and 5 items are dequeued. Give the position of the front item and the position of the rear item afterwards, in that order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A linked list is held in this table, with the start pointer equal to 3.

| Index | Data | Next |
|---|---|---|
| 0 | Dog | 1 |
| 1 | Cat | 4 |
| 2 | Fox | 0 |
| 3 | Pig | 2 |
| 4 | Gnu | null |

A new item is placed at index 5 and must come straight after Dog. Give the new Next value of index 5 and then the new Next value of index 0, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **linked lists**.

<span class="xp">(a)</span> A linked list is held in this table, with the start pointer equal to 3.

| Index | Data | Next |
|---|---|---|
| 0 | Cat | 4 |
| 1 | Pig | 0 |
| 2 | Rat | 1 |
| 3 | Dog | 2 |
| 4 | Jay | null |

A new item is placed at index 5 and must come straight after Cat. Give the new Next value of index 5 and then the new Next value of index 0, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Find the dot product of $u = [9, -2]$ and $v = [6, 0]$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> An array has items of 4 bytes each and starts at address 1700. The first item has index 0. What is the address of index 15? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A circular queue is held in an array with positions 0 to 5. The front item is at position 4 and the queue holds 2 items. Then 2 items are enqueued and 2 items are dequeued. Give the position of the front item and the position of the rear item afterwards, in that order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **reverse Polish notation**.

<span class="xp">(a)</span> Convert `9 * (9 + 4) + 1` to reverse Polish notation. Operators of equal priority are done from left to right. Keep the numbers in the same order and put spaces between the symbols. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A linked list is held in this table, with the start pointer equal to 4.

| Index | Data | Next |
|---|---|---|
| 0 | Elk | 3 |
| 1 | Fox | 2 |
| 2 | Rat | null |
| 3 | Gnu | 1 |
| 4 | Ant | 0 |

List the data in the order of the linked list, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Find the dot product of $u = [8, -3, 4]$ and $v = [2, 8, 0]$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> These operations are carried out on an empty stack: `push(33), push(39), push(24), push(44), push(12), pop(), pop(), pop()`. List the values popped, in order, separated by commas. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> These operations are carried out on an empty stack: `push(19), pop(), push(21), push(31), push(13), push(47), push(6), pop()`. List the values popped, in order, separated by commas. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A hospital stores details of patients waiting in an emergency department. Discuss which data structures would be suitable for the patients' details and for the order in which they are seen. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
