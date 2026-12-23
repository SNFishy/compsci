---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 44
page: "paper"
paper: "CH44"
marks: 61
type: "paper"
markscheme: "44 Mark Scheme"
chapters: [44]
tags: ["oc/paper", "oc/ch44"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 44"]]})
```

> [!tabs]
> [[44 Source Notes|Source]] [[44 Simple Notes|Simple]] [[44 Derivations|Proofs]] [[44 Flashcards|Flashcards]] [[44 Practice Questions|Questions]] **Paper** [[44 Mark Scheme|Mark scheme]] [[44 Definitions|Defs]] [[44 Equations|Eqns]] [[43 Exam Paper|◀ 43]] [[45 Exam Paper|45 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/44 Kernels, protection and virtualisation/44 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH44 · Chapter paper
> **Chapter 44: Kernels, protection and virtualisation**
> Time allowed: **1 hour** · Total: **61 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[44 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/44 Kernels, protection and virtualisation/44 Exam Paper.md", "code": "CH44", "mins": 60, "qs": [[1, 11], [2, 11], [3, 11], [4, 11], [5, 11], [6, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH44", "paper": "01 Chapters/44 Kernels, protection and virtualisation/44 Exam Paper.md", "marks": 61, "mins": 60, "chapter": 44})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH44", "where": "paper", "marks": 61, "ms": "01 Chapters/44 Kernels, protection and virtualisation/44 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/44 Kernels, protection and virtualisation/44 Exam Paper.md", "ms": "01 Chapters/44 Kernels, protection and virtualisation/44 Mark Scheme.md", "code": "CH44", "marks": 61})
```

<span class="xq">1</span> This question is about **checking access**.

<span class="xp">(a)</span> A file has mode 007, and its group is staff. Can ana, who is not the owner and is only in group sales, write it? Only the first matching class (owner, group, others) is checked, and nobody is the superuser. Answer yes or no. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A file has the octal mode 770. Write the mode as nine binary digits (owner, group, others). <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A program creates a file asking for mode 666, and its umask is 033. Every bit set in the umask is cleared from the mode. What mode does the file get, as three octal digits? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A server handles 80000 interrupts per second, and each costs 0.1 microseconds of overhead. What percentage of one core is lost? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> A guest uses 5-level page tables and the host uses 5-level nested page tables. With no caching of any kind, how many memory references does one address translation need? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **checking access**.

<span class="xp">(a)</span> A file has mode 577, and its group is dev. Can cy, who is not the owner but is in group dev, read it? Only the first matching class (owner, group, others) is checked, and nobody is the superuser. Answer yes or no. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A guest uses 4-level page tables and the host uses 2-level nested page tables. With no caching of any kind, how many memory references does one address translation need? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A file's permissions are shown as `rw-r-x---` (owner, group, others). What is the mode as three octal digits? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A program creates a directory asking for mode 777, and its umask is 022. Every bit set in the umask is cleared from the mode. What mode does the directory get, as three octal digits? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> A server handles 20000 system calls per second, and each costs 0.2 microseconds of overhead. What percentage of one core is lost? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **default permissions**.

<span class="xp">(a)</span> A program creates a file asking for mode 666, and its umask is 033. Every bit set in the umask is cleared from the mode. What mode does the file get, as three octal digits? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A server handles 50000 interrupts per second, and each costs 2 microseconds of overhead. What percentage of one core is lost? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A file has mode 376, and its group is admin. Can cy, who is not the owner but is in group admin, execute it? Only the first matching class (owner, group, others) is checked, and nobody is the superuser. Answer yes or no. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A file's permissions are shown as `rwxr-x---` (owner, group, others). What is the mode as three octal digits? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> A guest uses 3-level page tables and the host uses 2-level nested tables. 5% of memory accesses miss the TLB, and each miss needs a full nested walk with no caching, at 80 ns for each reference. How many ns does translation add to an average access? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **permission bits**.

<span class="xp">(a)</span> A file's permissions are shown as `r-xrw----` (owner, group, others). What is the mode as three octal digits? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A server handles 80000 virtual machine exits per second, and each costs 0.5 microseconds of overhead. What percentage of one core is lost? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A file has mode 443, and its group is sales. Can ana, who owns the file and is in group sales, execute it? Only the first matching class (owner, group, others) is checked, and nobody is the superuser. Answer yes or no. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A program creates a directory asking for mode 777, and its umask is 066. Every bit set in the umask is cleared from the mode. What mode does the directory get, as three octal digits? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> A guest uses 2-level page tables and the host uses 3-level nested tables. 5% of memory accesses miss the TLB, and each miss needs a full nested walk with no caching, at 50 ns for each reference. How many ns does translation add to an average access? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **checking access**.

<span class="xp">(a)</span> A file has mode 355, and its group is staff. Can ana, who is not the owner but is in group staff, write it? Only the first matching class (owner, group, others) is checked, and nobody is the superuser. Answer yes or no. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A server handles 10000 interrupts per second, and each costs 1 microseconds of overhead. Batching cuts their number to one quarter. What percentage of one core is then lost? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A program creates a file asking for mode 666, and its umask is 033. Every bit set in the umask is cleared from the mode. What mode does the file get, as three octal digits? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A guest uses 2-level page tables and the host uses 5-level nested tables. 2% of memory accesses miss the TLB, and each miss needs a full nested walk with no caching, at 100 ns for each reference. How many ns does translation add to an average access? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> A file's permissions are shown as `r--r--r-x` (owner, group, others). What is the mode as three octal digits? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A company wants to let customers upload and run their own code on its servers. Discuss whether it should use processes, containers or virtual machines. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
