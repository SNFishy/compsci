---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "AP2-01"
marks: 100
type: "paper"
markscheme: "AP2-01 Mark Scheme"
chapters: [5, 6, 7, 8, 9, 10, 11, 15, 16, 18]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "AP2-01"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/AP2-01 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] AP2-01 · A-level Computer Science practice paper
> **A-level Paper 2 · Computer systems · Paper 1**
> Time allowed: **2 hours 30 minutes** · Total: **100 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[AP2-01 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/AP2-01 Paper.md", "code": "AP2-01", "mins": 150, "qs": [[1, 7], [2, 8], [3, 8], [4, 8], [5, 9], [6, 10], [7, 10], [8, 11], [9, 12], [10, 12], [11, 5]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "AP2-01", "paper": "06 Exam Prep/Practice Papers/AP2-01 Paper.md", "marks": 100, "mins": 150})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "AP2-01", "where": "paper", "marks": 100, "ms": "06 Exam Prep/Practice Papers/AP2-01 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/AP2-01 Paper.md", "ms": "06 Exam Prep/Practice Papers/AP2-01 Mark Scheme.md", "code": "AP2-01", "marks": 100})
```

<span class="xq">1</span> This question is about **databases and SQL**.

<span class="xp">(a)</span> What number does this query return?
```text
Member
ID  Name  Town   Age
1   Hugo  Bath   53
2   Finn  Bath   48
3   Cara  York   50
4   Ella  Bath   29
5   Iris  Leeds  28
6   Gita  Bath   49
7   Jude  Bath   19
```

```sql
SELECT MAX(Age) FROM Member
WHERE Town <> 'York';
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> These statements are run in order.
```text
Item
ID  Name  Stock
1   Pen   7
2   Mug   8
3   Lamp  17
4   Fan   27
5   Cup   6
```

```sql
UPDATE Item SET Stock = Stock + 7 WHERE Stock < 11;
DELETE FROM Item WHERE Stock > 19;
SELECT SUM(Stock) FROM Item;
```
What number does the last statement return? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Driver has 33 rows and Van has 72 rows. How many rows does `SELECT * FROM Driver, Van` return? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **networks and the internet**.

<span class="xp">(a)</span> A device has IP address 192.168.244.165 and subnet mask 255.255.240.0. What is its network identifier (network address)? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> How many seconds does it take to send a 30 MB file over a 100 Mbit/s link? Use 1 MB = 1,000,000 bytes and 1 Mbit = 1,000,000 bits, and ignore latency and overheads. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A signal can take 32 different levels and changes 1000 times a second. What is the bit rate in bits per second? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A client at 10.1.47.152 uses client port 62596 to connect to a server that offers SSH on its well-known port. What is the destination port number in the client's segments? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **logic gates and circuits**.

<span class="xp">(a)</span> A D-type flip-flop is triggered by the rising edge of its clock. At the start Q = 0. At time steps 1 to 7 the clock is `0100101` and D is `1011110`. If the clock goes from 0 to 1 between two steps, Q takes the value of D at the later step. Write the value of Q at each step as 7 bits. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Write the output column of the truth table for $Q = A \cdot B + \overline{A} \cdot C$ as 8 bits, with the rows in the order ABC = 000, 001, 010, 011, 100, 101, 110, 111. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> In NAND gates, a NOT costs 1, an AND costs 2, an OR costs 3 and an XOR costs 4. A circuit has 9 NOT gates and 9 XOR gates. If each is replaced separately with no sharing, how many NAND gates are needed? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **law, ethics and society**.

<span class="xp">(a)</span> A UK author writes a program guide in 1999 and dies in 2024. Copyright in a literary work lasts until the end of the calendar year 70 years after the year of the author's death. In which year does the copyright end (on 31 December)? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A face recognition camera scans 100,000 people who are not on a watch list. It wrongly flags 0.5% of them. How many innocent people are flagged? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> For the most serious breaches of the UK GDPR, the maximum fine is £17.5 million or 4% of annual worldwide turnover, whichever is higher. A company has an annual worldwide turnover of £135 million. What is the maximum fine, in millions of pounds? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> An office leaves 118 computers on for 10 hours every night for 150 nights. Each uses 40 W while idle. How many kilowatt-hours of energy are wasted? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **Boolean algebra and Karnaugh maps**.

<span class="xp">(a)</span> A group of 2 cells is made on a Karnaugh map with 5 variables. How many variables appear in the term for this group? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> The input combinations ABC are numbered 0 to 7 by reading them as a binary number, with A as the most significant bit. List, in ascending order and separated by commas, the numbers for which $F = (B \oplus C) + A$ is 1. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A student claims that $F = \overline{B} \oplus A$ and $G = \overline{B} \cdot \overline{A} + \overline{C}$ are equivalent. For how many of the 8 combinations of A, B and C do F and G have different values? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question is about **number systems and binary arithmetic**.

<span class="xp">(a)</span> The 8-bit unsigned number `01110011` is shifted left logically by 1 place. Give the result in denary. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Work out $90 - 58$ by adding in 8-bit two's complement. Give the 8-bit result. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A floating point number has mantissa `1.1110001` and exponent `0000`, both in two's complement. Normalise it. Give the new mantissa bits, then the new exponent bits, separated by a comma (leave out the binary point). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> The true value 7.41 is stored as 7.5. Find the relative error as a percentage of the true value, to 3 significant figures. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">7</span> This question is about **compression, encryption and hashing**.

<span class="xp">(a)</span> A file of 288 MB is compressed to 36 MB. By what percentage has its size been reduced? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Encrypt `CACHE` with a Caesar cipher that shifts each letter 7 places forward. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A Vernam cipher gave the ciphertext `1010010` with the key `0011110`. Find the 7 plaintext bits. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Run-length encoding writes each run as a count followed by a letter. Decode `1B3W1B5W3B2W`. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> 13 people want to exchange messages in private, with a separate symmetric key for every pair. How many keys are needed altogether? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">8</span> This question is about **the CPU and assembly language**.

<span class="xp">(a)</span> In this program # marks an immediate value, and BNE branches if the values compared are not equal. The first register named in ADD, SUB and LSL receives the result.
```text
        MOV R0, #4
        MOV R1, #4
        MOV R2, #5
loop:   ADD R0, R0, R1
        SUB R2, R2, #1
        CMP R2, #0
        BNE loop
        HALT
```

What value is in R0 at the end? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> This program uses the Little Man Computer instructions.
```text
loop   LDA  n
       BRZ  end
       SUB  one
       STA  n
       LDA  t
       ADD  a
       STA  t
       BRA  loop
end    LDA  t
       OUT
       HLT
n      DAT  3
a      DAT  6
t      DAT  6
one    DAT  1
```

What number is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A program executes 12 billion instructions (12 × 10⁹) at an average of 2 clock cycles each on a 1 GHz processor. How long does it take in seconds? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> This program uses the Little Man Computer instructions. BRP branches when the accumulator is zero or positive.
```text
       INP
top    SUB  d
       BRP  show
       HLT
show   OUT
       BRA  top
d      DAT  7
```

The input is 25. List the numbers output, in order, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">9</span> This question is about **text, images and sound as data**.

<span class="xp">(a)</span> An uncompressed stereo recording is sampled at 48000 Hz with 8 bits per sample and takes up 960000 bytes. How many seconds does it last? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> The ASCII code for `A` is 65. What is the code, in denary, for `J`? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> An image is 1000 by 480 pixels with a colour depth of 24 bits. Find the size of the pixel data in bytes. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> An image uses 1583 different colours. What is the smallest colour depth, in bits, that will do? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> The first 12 digits of an ISBN-13 are `978879902394`. The digits are multiplied by 1, 3, 1, 3 and so on from the left, and added up. The check digit brings the total up to a multiple of 10. Find the check digit. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">10</span> This question is about **operating systems and translators**.

<span class="xp">(a)</span> A program of priority 1 is running. At time 14 an interrupt from a network card (priority 3) arrives, and its service routine needs 8 ms. At time 21 an interrupt from a timer (priority 5) arrives, and its routine needs 4 ms. A higher number is a higher priority, times are in ms, and saving registers takes no time. Give the times at which the first and the second routine finish, in that order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Jobs arrive together at time 0 and join the queue in this order, with the time each needs in brackets: A (5), B (2), C (8), D (12). They are run by first come first served, each to completion. Find the mean completion time. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> The page size is 1024 bytes. The page table maps page 0 to frame 16, page 1 to frame 17, page 2 to frame 6, page 3 to frame 14. Find the physical address for the logical address 1195. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A program of 118 KB is loaded using 8 KB pages. How many KB are wasted in the last page? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">11</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A team is writing a game that must run quickly on several kinds of computer. Discuss which translators they should use during development and for release. <span class="xm">[5]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
