---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "AP2-10"
marks: 100
type: "paper"
markscheme: "AP2-10 Mark Scheme"
chapters: [5, 6, 7, 8, 9, 10, 11, 15, 16, 18]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "AP2-10"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/AP2-10 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] AP2-10 · A-level Computer Science practice paper
> **A-level Paper 2 · Computer systems · Paper 10**
> Time allowed: **2 hours 30 minutes** · Total: **100 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[AP2-10 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/AP2-10 Paper.md", "code": "AP2-10", "mins": 150, "qs": [[1, 4], [2, 7], [3, 7], [4, 8], [5, 9], [6, 10], [7, 10], [8, 13], [9, 13], [10, 13], [11, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "AP2-10", "paper": "06 Exam Prep/Practice Papers/AP2-10 Paper.md", "marks": 100, "mins": 150})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "AP2-10", "where": "paper", "marks": 100, "ms": "06 Exam Prep/Practice Papers/AP2-10 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/AP2-10 Paper.md", "ms": "06 Exam Prep/Practice Papers/AP2-10 Mark Scheme.md", "code": "AP2-10", "marks": 100})
```

<span class="xq">1</span> This question is about **law, ethics and society**.

<span class="xp">(a)</span> A face recognition camera scans 80,000 innocent people and 10 wanted people. It flags 1% of the innocent people and 80% of the wanted people. What percentage of the people flagged are really wanted? Give 3 significant figures. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> An organisation becomes aware of a personal data breach at 7:00 on Friday. If it must report the breach within 72 hours, on which day of the week is the deadline? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **the CPU and assembly language**.

<span class="xp">(a)</span> A processor has 19 address lines. How many different memory locations can it address? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> In this program # marks an immediate value, and BNE branches if the values compared are not equal. The first register named in ADD, SUB and LSL receives the result.
```text
        MOV R0, #4
        MOV R1, #4
        MOV R2, #2
loop:   ADD R0, R0, R2
        SUB R2, R2, #1
        CMP R2, #0
        BNE loop
        HALT
```

What value is in R0 at the end? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> 137 instructions run in a 3-stage pipeline with one cycle per stage. 3 taken branches each waste 2 cycles through flushing, and there are no other stalls. How many cycles are needed? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **number systems and binary arithmetic**.

<span class="xp">(a)</span> Convert the unsigned binary number `01111101` to denary. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Find `00110100` XOR `11110011`. Give 8 bits. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Work out $82 - 10$ by adding in 8-bit two's complement. Give the 8-bit result. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **databases and SQL**.

<span class="xp">(a)</span> A stock level is 55. Ella and Amir both read it at the same time, with no locking. Ella sells 5, Amir sells 3, and each writes back a new level based on the value they read. Ella writes last. By how much is the stored level wrong? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> What number does this query return?
```text
Member
ID  Name  Town   Age
1   Amir  Leeds  31
2   Finn  Bath   68
3   Cara  York   20
4   Gita  York   69
5   Ella  Leeds  26
6   Beth  Leeds  37
7   Hugo  Leeds  17
```

```sql
SELECT MAX(Age) FROM Member
WHERE Town = 'Leeds';
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> List the names that this query returns, in order.
```text
Member
ID  Name  Town   Age
1   Hugo  Leeds  48
2   Ella  Bath   65
3   Amir  Bath   19
4   Kofi  York   27
5   Dev   York   35
6   Gita  Leeds  18
```

```sql
SELECT Name FROM Member
WHERE Age < 30 OR Town = 'York'
ORDER BY Name DESC;
```
<span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **compression, encryption and hashing**.

<span class="xp">(a)</span> Encrypt `DATA` with a Caesar cipher that shifts each letter 3 places forward. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A file of 180 MB is compressed to 9 MB. Find the compression ratio (original size divided by compressed size). <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> 11 people want to exchange messages in private, with a separate symmetric key for every pair. How many keys are needed altogether? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Run-length encoding writes each run as a count followed by a letter. Decode `2R1B5G7B5R`. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> A simple hash function adds up the positions of the letters in the alphabet (A = 1, B = 2, up to Z = 26) and takes the total MOD 17. Find the hash of `ARRA`. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question is about **text, images and sound as data**.

<span class="xp">(a)</span> An image uses 2975 different colours. What is the smallest colour depth, in bits, that will do? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Data is sent with majority voting, each bit being sent three times in a row. The receiver gets `111 000 100 110 010`. What 5 bits of data does it accept? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> The ASCII code for `A` is 65. Write the code for `I` in 7-bit binary. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A 66 MB file is sent over a link running at 8 Mbit/s. How many seconds does it take? Use 1 MB $= 10^6$ bytes, 1 Mbit $= 10^6$ bits, and ignore any extra data sent. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> The 7 data bits `0010010` are to be sent with even parity, with the parity bit placed at the front. Write the 8 bits sent. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">7</span> This question is about **networks and the internet**.

<span class="xp">(a)</span> How many seconds does it take to send a 44 MB file over a 16 Mbit/s link? Use 1 MB = 1,000,000 bytes and 1 Mbit = 1,000,000 bits, and ignore latency and overheads. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A device has IP address 172.20.244.137 and subnet mask 255.255.248.0. What is its network identifier (network address)? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A link has a bit rate of 9600 bits per second and a baud rate of 2400. How many different signal levels does it use? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A 89,408-byte message is split into packets. Each holds at most 500 bytes of data and has a 60-byte header. How many bytes are sent in total? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">8</span> This question is about **Boolean algebra and Karnaugh maps**.

<span class="xp">(a)</span> A Karnaugh map for $F = \overline{A + C} \cdot B$ has A down the side and BC along the top in the order 00, 01, 11, 10. Write the four entries of the row A = 0, from left to right, as 4 bits. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A student claims that $F = B \cdot (C + \overline{A})$ and $G = B \cdot C + \overline{A}$ are equivalent. For how many of the 8 combinations of A, B and C do F and G have different values? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> How many cells of a four-variable Karnaugh map (A, B, C, D) contain a 1 for $F = A \cdot \overline{D} + \overline{B} \cdot \overline{D}$? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> The input combinations ABC are numbered 0 to 7 by reading them as a binary number, with A as the most significant bit. List, in ascending order and separated by commas, the numbers for which $F = C \cdot B + B \cdot \overline{A}$ is 1. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">9</span> This question is about **operating systems and translators**.

<span class="xp">(a)</span> A program of priority 1 is running. At time 20 an interrupt from a timer (priority 8) arrives, and its service routine needs 7 ms. At time 21 an interrupt from a disk (priority 4) arrives, and its routine needs 6 ms. A higher number is a higher priority, times are in ms, and saving registers takes no time. Give the times at which the first and the second routine finish, in that order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A program of 57 KB is loaded using 8 KB pages. How many pages does it need? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> The page size is 1024 bytes. The page table maps page 0 to frame 19, page 1 to frame 15, page 2 to frame 6, page 3 to frame 17, page 4 to frame 13, page 5 to frame 5. Find the physical address for the logical address 1906. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Lexical analysis splits this line of Python into tokens. Each keyword, identifier, number, operator, bracket and colon is one token. How many tokens are passed on to syntax analysis?
```python
y = count * 14 + x   # step 2
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> Jobs arrive together at time 0 and join the queue in this order, with the time each needs in brackets: A (11), B (9), C (6), D (5). They are run by first come first served, each to completion. Find the mean completion time. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">10</span> This question is about **logic gates and circuits**.

<span class="xp">(a)</span> For how many of the 16 input combinations is $Q = (A \oplus B) + C \cdot D$ equal to 1? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A 4-bit ripple-carry adder adds `0010` and `1100` with a first carry in of 0. Give the 4 sum bits and then the final carry out, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A D-type flip-flop is triggered by the rising edge of its clock. At the start Q = 0. At time steps 1 to 7 the clock is `0110100` and D is `1110111`. If the clock goes from 0 to 1 between two steps, Q takes the value of D at the later step. Write the value of Q at each step as 7 bits. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> In a circuit, gate 1 is OR with inputs A and B. Gate 2 is NAND with inputs C and D. Gate 3 is NAND with inputs from gates 1 and 2. Gate 4 is AND with inputs from gate 3 and A. When A = 0, B = 0, C = 0 and D = 1, write the outputs of gates 1, 2, 3 and 4 in order, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">11</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> Explain how logic circuits allow a processor to add two 8-bit numbers and keep the answer. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
