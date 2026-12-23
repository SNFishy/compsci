---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "AP2-09"
marks: 100
type: "paper"
markscheme: "AP2-09 Mark Scheme"
chapters: [5, 6, 7, 8, 9, 10, 11, 15, 16, 18]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "AP2-09"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/AP2-09 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] AP2-09 · A-level Computer Science practice paper
> **A-level Paper 2 · Computer systems · Paper 9**
> Time allowed: **2 hours 30 minutes** · Total: **100 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[AP2-09 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/AP2-09 Paper.md", "code": "AP2-09", "mins": 150, "qs": [[1, 4], [2, 6], [3, 9], [4, 10], [5, 10], [6, 10], [7, 11], [8, 11], [9, 11], [10, 13], [11, 5]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "AP2-09", "paper": "06 Exam Prep/Practice Papers/AP2-09 Paper.md", "marks": 100, "mins": 150})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "AP2-09", "where": "paper", "marks": 100, "ms": "06 Exam Prep/Practice Papers/AP2-09 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/AP2-09 Paper.md", "ms": "06 Exam Prep/Practice Papers/AP2-09 Mark Scheme.md", "code": "AP2-09", "marks": 100})
```

<span class="xq">1</span> This question is about **compression, encryption and hashing**.

<span class="xp">(a)</span> A file of 5 MB is compressed to 2 MB. By what percentage has its size been reduced? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> The letter `H` is `1001000` in 7-bit ASCII. Encrypt it with the Vernam cipher using the key `1000111`. Give 7 bits. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **text, images and sound as data**.

<span class="xp">(a)</span> A sound is sampled at 43600 Hz. By Nyquist's theorem, what is the highest frequency in Hz that can be captured? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> The first 12 digits of an ISBN-13 are `978998004713`. The digits are multiplied by 1, 3, 1, 3 and so on from the left, and added up. The check digit brings the total up to a multiple of 10. Find the check digit. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> The 7 data bits `0010001` are to be sent with even parity, with the parity bit placed at the front. Write the 8 bits sent. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **operating systems and translators**.

<span class="xp">(a)</span> Lexical analysis splits this line of Python into tokens. Each keyword, identifier, number, operator, bracket and colon is one token. How many tokens are passed on to syntax analysis?
```python
if y > 8:  # update
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Jobs arrive together at time 0 and join the queue in this order, with the time each needs in brackets: A (3), B (6), C (8), D (2). They are run by shortest job first, each to completion. Find the mean completion time. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A program of 301 KB is loaded using 4 KB pages. How many KB are wasted in the last page? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> The page size is 512 bytes. Give the page number and the offset for the logical address 2280, in that order, separated by a comma. Pages are numbered from 0. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **databases and SQL**.

<span class="xp">(a)</span> How many rows does this query return?
```text
Customer
CustID  Name
1       Gita
2       Amir
3       Ella
4       Iris

Orders
OrderID  CustID  Total
20       4       72
21       1       56
22       1       33
23       1       81
24       2       47
25       4       83
```

```sql
SELECT Name, Total FROM Customer, Orders
WHERE Customer.CustID = Orders.CustID
AND Total > 23;
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> These statements are run in order.
```text
Item
ID  Name  Stock
1   Mug   14
2   Cup   6
3   Rug   4
4   Pen   36
5   Bag   12
```

```sql
UPDATE Item SET Stock = Stock + 2 WHERE Stock < 18;
DELETE FROM Item WHERE Stock > 15;
SELECT SUM(Stock) FROM Item;
```
What number does the last statement return? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> What number does this query return?
```text
Member
ID  Name  Town   Age
1   Beth  York   48
2   Hugo  Leeds  29
3   Kofi  York   66
4   Finn  York   55
5   Dev   York   17
6   Ella  Leeds  63
7   Gita  Leeds  58
```

```sql
SELECT MIN(Age) FROM Member
WHERE Town <> 'Leeds';
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A stock level is 83. Dev and Cara both read it at the same time, with no locking. Dev sells 3, Cara sells 6, and each writes back a new level based on the value they read. Cara writes last. By how much is the stored level wrong? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **Boolean algebra and Karnaugh maps**.

<span class="xp">(a)</span> A Karnaugh map for $F = \overline{(\overline{A} + C) \cdot \overline{B}}$ has A down the side and BC along the top in the order 00, 01, 11, 10. Write the four entries of the row A = 0, from left to right, as 4 bits. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A student claims that $F = C \oplus A$ and $G = C \cdot \overline{A} + \overline{B}$ are equivalent. For how many of the 8 combinations of A, B and C do F and G have different values? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Write the column for $F = \overline{(\overline{B} + C) \cdot A}$ in a truth table as 8 bits, with ABC in the order 000, 001, up to 111. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question is about **number systems and binary arithmetic**.

<span class="xp">(a)</span> A floating point number has mantissa `0.1011000` and exponent `0001`, both in two's complement. Convert it to denary. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Convert the binary number `00011011` to hexadecimal. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> The number `00010.111` is in 8-bit fixed point two's complement, with 3 bits after the binary point. Convert it to denary. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> 2.6 is stored in binary with 3 bits after the point, rounded to the nearest value available. What is the absolute error? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">7</span> This question is about **law, ethics and society**.

<span class="xp">(a)</span> An organisation becomes aware of a personal data breach at 8:00 on Saturday. If it must report the breach within 72 hours, on which day of the week is the deadline? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A program offers interviews. It says yes to 26 of 120 people in group X and 43 of 60 people in group Y. Work out the rate for X divided by the rate for Y, to 3 significant figures. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A face recognition camera scans 250,000 innocent people and 40 wanted people. It flags 1% of the innocent people and 80% of the wanted people. What percentage of the people flagged are really wanted? Give 3 significant figures. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> For the most serious breaches of the UK GDPR, the maximum fine is £17.5 million or 4% of annual worldwide turnover, whichever is higher. A company has an annual worldwide turnover of £2136 million. What is the maximum fine, in millions of pounds? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> A UK author writes a program guide in 1976 and dies in 1993. Copyright in a literary work lasts until the end of the calendar year 70 years after the year of the author's death. In which year does the copyright end (on 31 December)? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">8</span> This question is about **logic gates and circuits**.

<span class="xp">(a)</span> A D-type flip-flop is triggered by the rising edge of its clock. At the start Q = 0. At time steps 1 to 7 the clock is `0101011` and D is `1110101`. If the clock goes from 0 to 1 between two steps, Q takes the value of D at the later step. Write the value of Q at each step as 7 bits. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A 4-bit ripple-carry adder adds `1000` and `1000` with a first carry in of 0. List the carry out of each of the four full adders, starting from the rightmost column, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Write the output column of the truth table for $Q = \overline{A} \cdot B + A \cdot \overline{C}$ as 8 bits, with the rows in the order ABC = 000, 001, 010, 011, 100, 101, 110, 111. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> In NAND gates, a NOT costs 1, an AND costs 2, an OR costs 3 and an XOR costs 4. A circuit has 4 XOR gates and 7 NOT gates. If each is replaced separately with no sharing, how many NAND gates are needed? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">9</span> This question is about **the CPU and assembly language**.

<span class="xp">(a)</span> This program uses the Little Man Computer instructions.
```text
       LDA  x
       ADD  y
       STA  z
       ADD  y
       ADD  z
       OUT
       HLT
x      DAT  10
y      DAT  27
z      DAT  26
```

What number is output? <span class="xm">[3]</span>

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
d      DAT  5
```

The input is 17. List the numbers output, in order, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> In this program # marks an immediate value, and BNE branches if the values compared are not equal. The first register named in ADD, SUB and LSL receives the result.
```text
        MOV R0, #3
        MOV R1, #8
        MOV R2, #4
loop:   LSL R0, R0, #1
        SUB R2, R2, #1
        CMP R2, #0
        BNE loop
        HALT
```

What value is in R0 at the end? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A program executes 10 billion instructions (10 × 10⁹) at an average of 1 clock cycle each on a 4 GHz processor. How long does it take in seconds? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">10</span> This question is about **networks and the internet**.

<span class="xp">(a)</span> An IPv4 subnet uses a /26 prefix. How many addresses can be given to devices? The network and broadcast addresses cannot be used. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A 4,380-byte message is split into packets. Each holds at most 1000 bytes of data and has a 20-byte header. How many bytes are sent in total? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A link has a bit rate of 30000 bits per second and a baud rate of 5000. How many different signal levels does it use? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Page A is linked to by T1 (PageRank 1, 3 outgoing links), T2 (PageRank 1.5, 2 outgoing links). Use $PR(A) = (1 - d) + d \sum PR(T_i)/C(T_i)$ with $d = 0.85$ to find the PageRank of A to 3 significant figures. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> How many seconds does it take to send a 76 MB file over a 8 Mbit/s link? Use 1 MB = 1,000,000 bytes and 1 Mbit = 1,000,000 bits, and ignore latency and overheads. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">11</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A team is writing a game that must run quickly on several kinds of computer. Discuss which translators they should use during development and for release. <span class="xm">[5]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
