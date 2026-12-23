---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 26
page: "paper"
paper: "CH26"
marks: 61
type: "paper"
markscheme: "26 Mark Scheme"
chapters: [26]
tags: ["oc/paper", "oc/ch26"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 26"]]})
```

> [!tabs]
> [[26 Source Notes|Source]] [[26 Simple Notes|Simple]] [[26 Derivations|Proofs]] [[26 Flashcards|Flashcards]] [[26 Practice Questions|Questions]] **Paper** [[26 Mark Scheme|Mark scheme]] [[26 Definitions|Defs]] [[26 Equations|Eqns]] [[25 Exam Paper|◀ 25]] [[27 Exam Paper|27 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/26 Memory, references and pointers/26 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH26 · Chapter paper
> **Chapter 26: Memory, references and pointers**
> Time allowed: **1 hour** · Total: **61 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[26 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/26 Memory, references and pointers/26 Exam Paper.md", "code": "CH26", "mins": 60, "qs": [[1, 13], [2, 10], [3, 11], [4, 10], [5, 11], [6, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH26", "paper": "01 Chapters/26 Memory, references and pointers/26 Exam Paper.md", "marks": 61, "mins": 60, "chapter": 26})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH26", "where": "paper", "marks": 61, "ms": "01 Chapters/26 Memory, references and pointers/26 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/26 Memory, references and pointers/26 Exam Paper.md", "ms": "01 Chapters/26 Memory, references and pointers/26 Mark Scheme.md", "code": "CH26", "marks": 61})
```

<span class="xq">1</span> This question is about **array addresses**.

<span class="xp">(a)</span> A 2D array with 4 rows and 8 columns of 2-byte items is stored in column-major order from address 4096. What is the address of the item in row 2, column 6? (Indices start at 0.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> The 32-bit value 0x86DD97EB is stored from address 0x570 on a big-endian machine. Which byte (two hex digits) is at address 0x572? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> An array of 4-byte items starts at address 6864. Which index has the item at address 6996? (Indices start at 0.) <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Part of a memory is shown as address: contents. 8: 60, 12: 8, 24: 48, 48: 179, 60: 24. A program starts with the pointer 12 and loads a value from that address. It uses each loaded value as the next address. What value is loaded by load number 4? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> A record has fields of 4, 8, 4 bytes in this order. Each field starts at a multiple of its own size, and the total size is rounded up to a multiple of the largest field. What is the size of the record in bytes? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **array addresses**.

<span class="xp">(a)</span> A 2D array with 6 rows and 4 columns of 4-byte items is stored in column-major order from address 5288. What is the address of the item in row 4, column 2? (Indices start at 0.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Part of a memory is shown as address: contents. 12: 44, 16: 12, 20: 170, 32: 20, 44: 32. A program starts with the pointer 16 and loads a value from that address. It uses each loaded value as the next address. What value is loaded by load number 3? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> 
```python
x = [3, 14]
y = [x, x]
y[0][1] = 12
print(y)
```
What does this program print? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> An array of 1-byte items starts at address 3640. What is the address of the item with index 38? (Indices start at 0.) <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **endianness**.

<span class="xp">(a)</span> Four bytes in memory, from the lowest address up, are F2 BD AC 58. What 32-bit value do they form on a big-endian machine? Give 8 hex digits. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Part of a memory is shown as address: contents. 8: 20, 20: 48, 44: 927, 48: 44, 52: 8. A program starts with the pointer 52 and loads a value from that address. It uses each loaded value as the next address. What value is loaded by load number 2? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> An array of 4-byte items starts at address 1960. What is the address of the item with index 35? (Indices start at 0.) <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> 
```python
x = [15, 4]
y = x
y.append(11)
x = [7]
print(x, y)
```
What does this program print? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> Part of a memory is shown as address: contents. 16: 632, 20: 28, 28: 32, 32: 16, 60: 20. A program starts with the pointer 60 and loads a value from that address. It uses each loaded value as the next address. What value is loaded by load number 2? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **pointers in memory**.

<span class="xp">(a)</span> Part of a memory is shown as address: contents. 8: 48, 24: 8, 44: 24, 48: 537, 56: 44. A program starts with the pointer 56 and loads a value from that address. It uses each loaded value as the next address. What value is loaded by load number 2? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> An array of 4-byte items starts at address 4920. What is the address of the item with index 48? (Indices start at 0.) <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A 2D array with 7 rows and 11 columns of 2-byte items is stored in row-major order from address 8704. What is the address of the item in row 6, column 1? (Indices start at 0.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> 
```python
def f(p):
    p += [17]
    p = [15]

x = [2, 9]
f(x)
print(x)
```
What does this program print? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **array addresses**.

<span class="xp">(a)</span> A 2D array with 11 rows and 4 columns of 2-byte items is stored in column-major order from address 1872. What is the address of the item in row 3, column 1? (Indices start at 0.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> An array of 8-byte items starts at address 1984. Which index has the item at address 2160? (Indices start at 0.) <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A record has fields of 1, 4, 2 bytes in this order. Each field starts at a multiple of its own size, and the total size is rounded up to a multiple of the largest field. How many bytes of padding does the record contain? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Part of a memory is shown as address: contents. 28: 60, 40: 567, 52: 40, 56: 52, 60: 56. A program starts with the pointer 28 and loads a value from that address. It uses each loaded value as the next address. What value is loaded by load number 2? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> Explain how CPython manages the memory of objects, and evaluate this against freeing memory by hand. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
