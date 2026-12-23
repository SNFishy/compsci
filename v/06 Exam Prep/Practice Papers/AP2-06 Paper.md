---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "AP2-06"
marks: 100
type: "paper"
markscheme: "AP2-06 Mark Scheme"
chapters: [5, 6, 7, 8, 9, 10, 11, 15, 16, 18]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "AP2-06"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/AP2-06 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] AP2-06 · A-level Computer Science practice paper
> **A-level Paper 2 · Computer systems · Paper 6**
> Time allowed: **2 hours 30 minutes** · Total: **100 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[AP2-06 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/AP2-06 Paper.md", "code": "AP2-06", "mins": 150, "qs": [[1, 6], [2, 7], [3, 8], [4, 9], [5, 10], [6, 10], [7, 10], [8, 11], [9, 11], [10, 12], [11, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "AP2-06", "paper": "06 Exam Prep/Practice Papers/AP2-06 Paper.md", "marks": 100, "mins": 150})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "AP2-06", "where": "paper", "marks": 100, "ms": "06 Exam Prep/Practice Papers/AP2-06 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/AP2-06 Paper.md", "ms": "06 Exam Prep/Practice Papers/AP2-06 Mark Scheme.md", "code": "AP2-06", "marks": 100})
```

<span class="xq">1</span> This question is about **networks and the internet**.

<span class="xp">(a)</span> Page A is linked to by T1 (PageRank 1.2, 5 outgoing links), T2 (PageRank 1.2, 3 outgoing links). Use $PR(A) = (1 - d) + d \sum PR(T_i)/C(T_i)$ with $d = 0.85$ to find the PageRank of A to 3 significant figures. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A client at 172.20.210.203 uses client port 54528 to connect to a server that offers POP3 on its well-known port. What is the destination port number in the client's segments? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> How many seconds does it take to send a 59 MB file over a 4 Mbit/s link? Use 1 MB = 1,000,000 bytes and 1 Mbit = 1,000,000 bits, and ignore latency and overheads. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **databases and SQL**.

<span class="xp">(a)</span> These statements are run in order.
```text
Item
ID  Name  Stock
1   Lamp  39
2   Mug   4
3   Rug   23
4   Cup   31
5   Bag   18
```

```sql
DELETE FROM Item WHERE Stock > 24;
UPDATE Item SET Stock = Stock + 7 WHERE Stock < 9;
SELECT SUM(Stock) FROM Item;
```
What number does the last statement return? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Film has 44 rows and Cinema has 65 rows. Each row of Cinema has a foreign key that matches exactly one row of Film. How many rows does the join of the two tables on that key return? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A stock level is 24. Lena and Gita both read it at the same time, with no locking. Lena sells 9 and Gita sells 3. Each works out a new level from the value they read and writes it back. Gita writes last. What stock level is stored at the end? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **law, ethics and society**.

<span class="xp">(a)</span> A UK author writes a program guide in 1974 and dies in 2005. Copyright in a literary work lasts until the end of the calendar year 70 years after the year of the author's death. In which year does the copyright end (on 31 December)? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A program accepts insurance claims. It says yes to 32 of 120 people in group X and 138 of 250 people in group Y. Work out the rate for X divided by the rate for Y, to 3 significant figures. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> For the most serious breaches of the UK GDPR, the maximum fine is £17.5 million or 4% of annual worldwide turnover, whichever is higher. A company has an annual worldwide turnover of £1795 million. What is the maximum fine, in millions of pounds? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> An organisation becomes aware of a personal data breach that must be reported within 72 hours. It has already spent 32 hours investigating. How many hours are left before the deadline? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **number systems and binary arithmetic**.

<span class="xp">(a)</span> An 8-bit register holds unsigned integers. 162 is added to a register holding 134, and any ninth bit is lost. What denary value is left in the register? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> 1.64 is stored in binary with 3 bits after the point, rounded to the nearest value available. What is the absolute error? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Find `10010110` XOR `01110001`. Give 8 bits. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> The byte `10010101` is in two's complement. Convert it to denary. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **compression, encryption and hashing**.

<span class="xp">(a)</span> `VAXNW` was made with a Caesar cipher that shifts each letter 22 places forward. Decrypt it. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A simple hash function adds up the positions of the letters in the alphabet (A = 1, B = 2, up to Z = 26) and takes the total MOD 23. Find the hash of `WIZA`. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Compress `RRGGRRRRRRGGGGGGRRRRRRRG` with run-length encoding. Write each run as its count followed by its letter, including counts of 1. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> 22 people want to exchange messages in private, with a separate symmetric key for every pair. How many keys are needed altogether? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> The letter `I` is `1001001` in 7-bit ASCII. Encrypt it with the Vernam cipher using the key `1010000`. Give 7 bits. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question is about **Boolean algebra and Karnaugh maps**.

<span class="xp">(a)</span> How many cells of a four-variable Karnaugh map (A, B, C, D) contain a 1 for $F = \overline{A} \cdot B \cdot \overline{D} + A \cdot B \cdot \overline{C}$? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A Karnaugh map for $F = (\overline{B} + \overline{C}) \cdot (\overline{C} + \overline{A})$ has A down the side and BC along the top in the order 00, 01, 11, 10. Write the four entries of the row A = 0, from left to right, as 4 bits. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A student claims that $F = \overline{B} + B \cdot C$ and $G = (\overline{B} + C) \cdot (\overline{B} + A)$ are equivalent. For how many of the 8 combinations of A, B and C do F and G have different values? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">7</span> This question is about **operating systems and translators**.

<span class="xp">(a)</span> The page size is 4096 bytes. The page table maps page 0 to frame 16, page 1 to frame 4, page 2 to frame 8, page 3 to frame 18. Find the physical address for the logical address 13981. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A program of priority 1 is running. At time 20 an interrupt from a timer (priority 8) arrives, and its service routine needs 4 ms. At time 23 an interrupt from a printer (priority 4) arrives, and its routine needs 5 ms. A higher number is a higher priority, times are in ms, and saving registers takes no time. Give the times at which the first and the second routine finish, in that order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Jobs arrive together at time 0 and join the queue in this order, with the time each needs in brackets: A (10), B (11), C (6), D (12). They are run by shortest job first, each to completion. Find the mean completion time. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">8</span> This question is about **text, images and sound as data**.

<span class="xp">(a)</span> The ASCII code for `A` is 65. Write the code for `O` in 7-bit binary. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> The first 12 digits of an ISBN-13 are `978438079460`. The digits are multiplied by 1, 3, 1, 3 and so on from the left, and added up. The check digit brings the total up to a multiple of 10. Find the check digit. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> An image is 800 by 500 pixels and uses 2 different colours. Find the size of the pixel data in bytes, using as few bits per pixel as possible. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> The highest frequency in a sound is 17300 Hz. By Nyquist's theorem, what is the lowest suitable sample rate in Hz? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> Data is sent with majority voting, each bit being sent three times in a row. The receiver gets `000 010 100 111 000`. What 5 bits of data does it accept? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">9</span> This question is about **the CPU and assembly language**.

<span class="xp">(a)</span> 178 instructions run in a 5-stage pipeline with one cycle per stage. 7 taken branches each waste 4 cycles through flushing, and there are no other stalls. How many cycles are needed? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> This program uses the Little Man Computer instructions. BRP branches when the accumulator is zero or positive.
```text
       INP
top    SUB  d
       BRP  show
       HLT
show   OUT
       BRA  top
d      DAT  6
```

The input is 16. List the numbers output, in order, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> In this program # marks an immediate value, and BNE branches if the values compared are not equal. The first register named in ADD, SUB and LSL receives the result.
```text
        MOV R0, #7
        MOV R1, #7
        MOV R2, #3
loop:   LSL R0, R0, #1
        SUB R2, R2, #1
        CMP R2, #0
        BNE loop
        HALT
```

What value is in R0 at the end? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A program executes 4 billion instructions (4 × 10⁹) at an average of 2 clock cycles each on a 2 GHz processor. How long does it take in seconds? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">10</span> This question is about **logic gates and circuits**.

<span class="xp">(a)</span> In NAND gates, a NOT costs 1, an AND costs 2, an OR costs 3 and an XOR costs 4. A circuit has 3 XOR gates and 10 NOT gates. If each is replaced separately with no sharing, how many NAND gates are needed? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Write the output column of the truth table for $Q = (A \cdot C) \oplus B$ as 8 bits, with the rows in the order ABC = 000, 001, 010, 011, 100, 101, 110, 111. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A 4-bit ripple-carry adder adds `1110` and `1100` with a first carry in of 0. List the carry out of each of the four full adders, starting from the rightmost column, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> In a circuit, gate 1 is NOR with inputs A and B. Gate 2 is AND with inputs C and D. Gate 3 is NOR with inputs from gates 1 and 2. Gate 4 is NOR with inputs from gate 3 and A. When A = 0, B = 0, C = 0 and D = 0, write the outputs of gates 1, 2, 3 and 4 in order, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">11</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A city plans to use cameras with facial recognition to find wanted criminals. Discuss the legal and ethical issues. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
