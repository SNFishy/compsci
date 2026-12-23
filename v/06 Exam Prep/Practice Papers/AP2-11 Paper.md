---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "AP2-11"
marks: 100
type: "paper"
markscheme: "AP2-11 Mark Scheme"
chapters: [5, 6, 7, 8, 9, 10, 11, 15, 16, 18]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "AP2-11"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/AP2-11 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] AP2-11 · A-level Computer Science practice paper
> **A-level Paper 2 · Computer systems · Paper 11**
> Time allowed: **2 hours 30 minutes** · Total: **100 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[AP2-11 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/AP2-11 Paper.md", "code": "AP2-11", "mins": 150, "qs": [[1, 6], [2, 7], [3, 9], [4, 9], [5, 9], [6, 10], [7, 11], [8, 11], [9, 11], [10, 12], [11, 5]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "AP2-11", "paper": "06 Exam Prep/Practice Papers/AP2-11 Paper.md", "marks": 100, "mins": 150})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "AP2-11", "where": "paper", "marks": 100, "ms": "06 Exam Prep/Practice Papers/AP2-11 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/AP2-11 Paper.md", "ms": "06 Exam Prep/Practice Papers/AP2-11 Mark Scheme.md", "code": "AP2-11", "marks": 100})
```

<span class="xq">1</span> This question is about **text, images and sound as data**.

<span class="xp">(a)</span> An uncompressed mono recording is sampled at 8000 Hz with 24 bits per sample and takes up 720000 bytes. How many seconds does it last? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> An image uses 1149 different colours. What is the smallest colour depth, in bits, that will do? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A sound is sampled at 5800 Hz. By Nyquist's theorem, what is the highest frequency in Hz that can be captured? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **compression, encryption and hashing**.

<span class="xp">(a)</span> A row of 64 pixels with 3 bits per pixel contains 8 runs. Run-length encoding stores each run as a 5-bit count and a 3-bit colour. How many bits does the encoded row need? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> `VAXNW` was made with a Caesar cipher that shifts each letter 22 places forward. Decrypt it. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A hash starts at 0. For each letter in turn (A = 1, B = 2, up to Z = 26) it becomes (hash × 5 + letter) MOD 11. Find the hash of `STA`. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **law, ethics and society**.

<span class="xp">(a)</span> For the most serious breaches of the UK GDPR, the maximum fine is £17.5 million or 4% of annual worldwide turnover, whichever is higher. A company has an annual worldwide turnover of £285 million. What is the maximum fine, in millions of pounds? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> An organisation becomes aware of a personal data breach that must be reported within 72 hours. It has already spent 16 hours investigating. How many hours are left before the deadline? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A program shortlists job applicants. It says yes to 17 of 80 people in group X and 32 of 50 people in group Y. Work out the rate for X divided by the rate for Y, to 3 significant figures. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> An office leaves 261 computers on for 12 hours every night for 150 nights. Each uses 30 W while idle. How many kilowatt-hours of energy are wasted? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **number systems and binary arithmetic**.

<span class="xp">(a)</span> Find `01001111` XOR `10011111`. Give 8 bits. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Add the unsigned binary numbers `00011010` and `01100110`. Give the 8-bit result. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> 3.32 is stored in binary with 3 bits after the point, rounded to the nearest value available. What is the absolute error? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> The 8-bit unsigned number `00001000` is shifted left logically by 3 places. Give the result in denary. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **Boolean algebra and Karnaugh maps**.

<span class="xp">(a)</span> A Karnaugh map for $F = \overline{C \cdot \overline{B}} + A$ has A down the side and BC along the top in the order 00, 01, 11, 10. Write the four entries of the row A = 1, from left to right, as 4 bits. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> How many cells of a four-variable Karnaugh map (A, B, C, D) contain a 1 for $F = A \cdot \overline{B} \cdot \overline{C} + B \cdot \overline{C} \cdot \overline{D}$? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> The input combinations ABC are numbered 0 to 7 by reading them as a binary number, with A as the most significant bit. List, in ascending order and separated by commas, the numbers for which $F = (A + \overline{B}) \cdot \overline{C}$ is 1. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question is about **the CPU and assembly language**.

<span class="xp">(a)</span> A program executes 10 billion instructions (10 × 10⁹) at an average of 4 clock cycles each on a 4 GHz processor. How long does it take in seconds? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> An instruction is 24 bits long and the processor has 140 different operations. The opcode uses as few bits as possible, and the remaining bits hold one direct address. How many locations can be addressed? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> In memory, location 20 holds 15, location 26 holds 20, location 27 holds 89, location 31 holds 23. The index register holds 1. A load instruction has the operand 26. What value is loaded with immediate addressing? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> This program uses the Little Man Computer instructions.
```text
       LDA  x
       ADD  y
       STA  z
       ADD  x
       ADD  y
       OUT
       HLT
x      DAT  32
y      DAT  39
z      DAT  11
```

What number is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">7</span> This question is about **operating systems and translators**.

<span class="xp">(a)</span> A program of 361 KB is loaded using 8 KB pages. How many KB are wasted in the last page? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Lexical analysis splits this line of Python into tokens. Each keyword, identifier, number, operator, bracket and colon is one token. How many tokens are passed on to syntax analysis?
```python
print(price + 26)  # check this
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A program of priority 1 is running. At time 9 an interrupt from a network card (priority 2) arrives, and its service routine needs 5 ms. At time 10 an interrupt from a disk (priority 3) arrives, and its routine needs 5 ms. A higher number is a higher priority, times are in ms, and saving registers takes no time. Give the times at which the first and the second routine finish, in that order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> The page size is 512 bytes. Give the page number and the offset for the logical address 314, in that order, separated by a comma. Pages are numbered from 0. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> A program of 145 KB is loaded using 8 KB pages. How many KB are wasted in the last page? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">8</span> This question is about **networks and the internet**.

<span class="xp">(a)</span> A device has IP address 172.28.94.221 and subnet mask 255.255.255.128. What is its network identifier (network address)? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A client at 10.191.72.12 uses client port 55588 to connect to a server that offers POP3 on its well-known port. What is the destination port number in the client's segments? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> An IPv4 subnet uses a /17 prefix. How many addresses can be given to devices? The network and broadcast addresses cannot be used. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A 63,904-byte message is split into packets that each hold at most 1200 bytes of data. How many packets are needed? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> A signal can take 16 different levels and changes 2400 times a second. What is the bit rate in bits per second? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">9</span> This question is about **logic gates and circuits**.

<span class="xp">(a)</span> Write the output column of the truth table for $Q = C \cdot A + A \cdot \overline{B}$ as 8 bits, with the rows in the order ABC = 000, 001, 010, 011, 100, 101, 110, 111. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A D-type flip-flop is triggered by the rising edge of its clock. At the start Q = 0. At time steps 1 to 6 the clock is `010110` and D is `111000`. If the clock goes from 0 to 1 between two steps, Q takes the value of D at the later step. Write the value of Q at each step as 6 bits. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> For how many of the 16 input combinations is $Q = (\overline{A} \oplus \overline{B}) + C \cdot \overline{D}$ equal to 1? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> In NAND gates, a NOT costs 1, an AND costs 2, an OR costs 3 and an XOR costs 4. A circuit has 5 OR gates and 5 XOR gates. If each is replaced separately with no sharing, how many NAND gates are needed? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">10</span> This question is about **databases and SQL**.

<span class="xp">(a)</span> How many rows does this query return?
```text
Customer
CustID  Name
1       Ella
2       Jude
3       Iris

Orders
OrderID  CustID  Total
20       2       58
21       1       77
22       2       86
23       2       35
24       1       37
25       2       43
```

```sql
SELECT Name, Total FROM Customer, Orders
WHERE Customer.CustID = Orders.CustID
AND Total > 38;
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> What number does this query return?
```text
Member
ID  Name  Town   Age
1   Finn  Leeds  36
2   Lena  Leeds  28
3   Iris  York   39
4   Beth  Bath   67
5   Hugo  Leeds  26
6   Gita  York   30
7   Cara  Bath   56
```

```sql
SELECT MIN(Age) FROM Member
WHERE Town = 'York';
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Film has 33 rows and Cinema has 87 rows. Each row of Cinema has a foreign key that matches exactly one row of Film. How many rows does the join of the two tables on that key return? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> These statements are run in order.
```text
Item
ID  Name  Stock
1   Pen   18
2   Lamp  8
3   Rug   13
4   Cup   12
5   Fan   3
```

```sql
UPDATE Item SET Stock = Stock + 3 WHERE Stock < 13;
DELETE FROM Item WHERE Stock > 7;
SELECT SUM(Stock) FROM Item;
```
What number does the last statement return? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> A stock level is 41. Hugo and Finn both read it at the same time, with no locking. Hugo sells 4, Finn sells 9, and each writes back a new level based on the value they read. Hugo writes last. By how much is the stored level wrong? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">11</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A company must choose between fixed point and floating point numbers for a scientific simulation that uses both very small and very large values. Discuss the choice. <span class="xm">[5]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
