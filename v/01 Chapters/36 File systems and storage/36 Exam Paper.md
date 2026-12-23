---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 36
page: "paper"
paper: "CH36"
marks: 60
type: "paper"
markscheme: "36 Mark Scheme"
chapters: [36]
tags: ["oc/paper", "oc/ch36"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 36"]]})
```

> [!tabs]
> [[36 Source Notes|Source]] [[36 Simple Notes|Simple]] [[36 Derivations|Proofs]] [[36 Flashcards|Flashcards]] [[36 Practice Questions|Questions]] **Paper** [[36 Mark Scheme|Mark scheme]] [[36 Definitions|Defs]] [[36 Equations|Eqns]] [[35 Exam Paper|◀ 35]] [[37 Exam Paper|37 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/36 File systems and storage/36 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH36 · Chapter paper
> **Chapter 36: File systems and storage**
> Time allowed: **1 hour** · Total: **60 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[36 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/36 File systems and storage/36 Exam Paper.md", "code": "CH36", "mins": 60, "qs": [[1, 11], [2, 11], [3, 10], [4, 11], [5, 11], [6, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH36", "paper": "01 Chapters/36 File systems and storage/36 Exam Paper.md", "marks": 60, "mins": 60, "chapter": 36})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH36", "where": "paper", "marks": 60, "ms": "01 Chapters/36 File systems and storage/36 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/36 File systems and storage/36 Exam Paper.md", "ms": "01 Chapters/36 File systems and storage/36 Mark Scheme.md", "code": "CH36", "marks": 60})
```

<span class="xq">1</span> This question is about **disk scheduling**.

<span class="xp">(a)</span> The disk head is at track 67. Requests arrive in this order: 106, 108, 133, 151, 38, 16. They are served with shortest seek time first (SSTF). List the tracks in the order they are served. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Part of a file allocation table is `{2: 6, 6: -1, 10: 2, 13: 19, 16: 10, 17: 16, 19: 22, 22: -1}`, where each entry gives the next cluster and -1 marks the end of a file. A file starts at cluster 17. List its clusters in order. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> In a RAID 5 stripe the old parity is `11101110`. A data block changes from `10101111` to `00000011`. What is the new parity? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A hard disk spins at 12000 RPM with an average seek time of 3 ms and a transfer rate of 200 MB/s. Find the average time in ms to read one random block of 1000 kB. (1 kB = 1000 bytes, 1 MB = 1000000 bytes.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> Garbage collection on an SSD always reclaims blocks in which 50% of the pages are still live. Using $W = 1/(1-u)$, find the write amplification. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **inode lookups**.

<span class="xp">(a)</span> Blocks are 4096 bytes, pointers are 4 bytes, and an inode has 10 direct pointers, then one single and one double indirect pointer. The inode is already in memory and nothing else is cached. How many disk blocks must be read to fetch the byte at offset 2224736024 of the file (count the data block)? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A computer writes 500 GB to an SSD. Garbage collection copies a further 50 GB inside the drive. What is the write amplification? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> An inode has 12 direct pointers, one single indirect pointer. Blocks are 1024 bytes and each pointer is 4 bytes. How many data blocks can the largest file have? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A hard disk spins at 10000 RPM with an average seek time of 5 ms and a transfer rate of 250 MB/s. Find the average time in ms to read one random block of 8 kB. (1 kB = 1000 bytes, 1 MB = 1000000 bytes.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **disk scheduling**.

<span class="xp">(a)</span> The disk head is at track 111. Requests arrive in this order: 172, 106, 52, 76, 95, 14. They are served with shortest seek time first (SSTF). How many tracks does the head cross in total? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A hard disk spins at 15000 RPM with an average seek time of 9 ms and a transfer rate of 100 MB/s. Find the average time in ms to read one random block of 500 kB. (1 kB = 1000 bytes, 1 MB = 1000000 bytes.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Part of a file allocation table is `{2: 23, 4: 18, 5: 2, 8: 4, 13: 5, 18: -1, 23: -1}`, where each entry gives the next cluster and -1 marks the end of a file. A file starts at cluster 13. List its clusters in order. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A computer writes 500 GB to an SSD. Garbage collection copies a further 600 GB inside the drive. What is the write amplification? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **disk access time**.

<span class="xp">(a)</span> A hard disk spins at 15000 RPM with an average seek time of 9 ms and a transfer rate of 100 MB/s. Find the average time in ms to read one random block of 1000 kB. (1 kB = 1000 bytes, 1 MB = 1000000 bytes.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Blocks are 1024 bytes, pointers are 4 bytes, and an inode has 10 direct pointers, then one single and one double indirect pointer. The inode is already in memory and nothing else is cached. How many disk blocks must be read to fetch the byte at offset 29090505 of the file (count the data block)? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> 6 disks of 12 TB each are combined using RAID 5. What is the usable capacity in TB? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> An inode has 8 direct pointers, one single indirect pointer. Blocks are 1024 bytes and each pointer is 4 bytes. How many data blocks can the largest file have? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **RAID capacity**.

<span class="xp">(a)</span> 12 disks of 2 TB each are combined using RAID 5. What is the usable capacity in TB? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> In a RAID 5 stripe the old parity is `101000`. A data block changes from `011111` to `110001`. What is the new parity? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Part of a file allocation table is `{2: 3, 3: 12, 4: 15, 8: 19, 11: 2, 12: 8, 13: 4, 15: -1, 19: -1}`, where each entry gives the next cluster and -1 marks the end of a file. A file starts at cluster 11. List its clusters in order. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> An inode has 6 direct pointers, one single indirect pointer. Blocks are 1024 bytes and each pointer is 8 bytes. How many data blocks can the largest file have? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> A computer writes 400 GB to an SSD. Garbage collection copies a further 600 GB inside the drive. What is the write amplification? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> Discuss whether a small company should use RAID 5, RAID 1 or RAID 0 for a database that performs many small random writes. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
