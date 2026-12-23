---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "AP2-03"
marks: 100
type: "paper"
markscheme: "AP2-03 Mark Scheme"
chapters: [5, 6, 7, 8, 9, 10, 11, 15, 16, 18]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "AP2-03"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/AP2-03 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] AP2-03 · A-level Computer Science practice paper
> **A-level Paper 2 · Computer systems · Paper 3**
> Time allowed: **2 hours 30 minutes** · Total: **100 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[AP2-03 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/AP2-03 Paper.md", "code": "AP2-03", "mins": 150, "qs": [[1, 7], [2, 7], [3, 7], [4, 8], [5, 8], [6, 8], [7, 9], [8, 9], [9, 9], [10, 11], [11, 12], [12, 5]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "AP2-03", "paper": "06 Exam Prep/Practice Papers/AP2-03 Paper.md", "marks": 100, "mins": 150})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "AP2-03", "where": "paper", "marks": 100, "ms": "06 Exam Prep/Practice Papers/AP2-03 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/AP2-03 Paper.md", "ms": "06 Exam Prep/Practice Papers/AP2-03 Mark Scheme.md", "code": "AP2-03", "marks": 100})
```

<span class="xq">1</span> This question is about **text, images and sound as data**.

<span class="xp">(a)</span> A 64 MB file is sent over a link running at 5 Mbit/s. How many seconds does it take? Use 1 MB $= 10^6$ bytes, 1 Mbit $= 10^6$ bits, and ignore any extra data sent. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> The highest frequency in a sound is 7400 Hz. By Nyquist's theorem, what is the lowest suitable sample rate in Hz? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> The 7 data bits `1011101` are to be sent with odd parity, with the parity bit placed at the front. Write the 8 bits sent. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Data is sent with majority voting, each bit being sent three times in a row. The receiver gets `111 110 011 010 111`. What 5 bits of data does it accept? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **databases and SQL**.

<span class="xp">(a)</span> Film has 21 rows and Cinema has 86 rows. Each row of Cinema has a foreign key that matches exactly one row of Film. How many rows does the join of the two tables on that key return? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> How many rows does this query return?
```text
Customer
CustID  Name
1       Amir
2       Dev
3       Lena
4       Jude

Orders
OrderID  CustID  Total
20       4       21
21       4       70
22       1       89
23       3       10
24       3       80
25       3       59
```

```sql
SELECT Name, Total FROM Customer, Orders
WHERE Customer.CustID = Orders.CustID
AND Total > 22;
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A stock level is 78. Kofi and Dev both read it at the same time, with no locking. Kofi sells 9, Dev sells 8, and each writes back a new level based on the value they read. Dev writes last. By how much is the stored level wrong? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **networks and the internet**.

<span class="xp">(a)</span> A signal can take 64 different levels and changes 600 times a second. What is the bit rate in bits per second? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A device has IP address 192.168.134.79 and subnet mask 255.255.252.0. What is its network identifier (network address)? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A 25,104-byte message is split into packets that each hold at most 1200 bytes of data. How many packets are needed? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **the CPU and assembly language**.

<span class="xp">(a)</span> This program uses the Little Man Computer instructions.
```text
       LDA  x
       ADD  x
       STA  z
       SUB  z
       ADD  y
       OUT
       HLT
x      DAT  16
y      DAT  4
z      DAT  8
```

What number is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> In memory, location 26 holds 63, location 28 holds 5, location 35 holds 28, location 38 holds 74. The index register holds 3. A load instruction has the operand 35. What value is loaded with indexed addressing? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> This program uses the Little Man Computer instructions. BRP branches when the accumulator is zero or positive.
```text
       INP
top    SUB  d
       BRP  show
       HLT
show   OUT
       BRA  top
d      DAT  5
```

The input is 13. List the numbers output, in order, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **law, ethics and society**.

<span class="xp">(a)</span> A face recognition camera scans 50,000 innocent people and 20 wanted people. It flags 0.5% of the innocent people and 90% of the wanted people. What percentage of the people flagged are really wanted? Give 3 significant figures. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> For the most serious breaches of the UK GDPR, the maximum fine is £17.5 million or 4% of annual worldwide turnover, whichever is higher. A company has an annual worldwide turnover of £53 million. What is the maximum fine, in millions of pounds? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A program offers interviews. It says yes to 39 of 120 people in group X and 166 of 250 people in group Y. Work out the rate for X divided by the rate for Y, to 3 significant figures. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question is about **operating systems and translators**.

<span class="xp">(a)</span> Jobs arrive together at time 0 and join the queue in this order, with the time each needs in brackets: A (12), B (4), C (9), D (7). They are run by shortest job first, each to completion. Find the mean completion time. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> The page size is 2048 bytes. Give the page number and the offset for the logical address 12103, in that order, separated by a comma. Pages are numbered from 0. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A program of 324 KB is loaded using 16 KB pages. How many pages does it need? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Lexical analysis splits this line of Python into tokens. Each keyword, identifier, number, operator, bracket and colon is one token. How many tokens are passed on to syntax analysis?
```python
tax = (score + price) * 52  # update
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">7</span> This question is about **number systems and binary arithmetic**.

<span class="xp">(a)</span> Find `01101000` OR `00110111`. Give 8 bits. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> The true value 6.43 is stored as 6.5. Find the relative error as a percentage of the true value, to 3 significant figures. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> The byte `11010011` is in two's complement. Convert it to denary. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A floating point format has an 8-bit mantissa and a 3-bit exponent, both in two's complement. What is the most negative number it can represent? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">8</span> This question is about **compression, encryption and hashing**.

<span class="xp">(a)</span> Run-length encoding writes each run as a count followed by a letter. Decode `4B2W1B2W4B2W`. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> `EZHPC` was made with a Caesar cipher that shifts each letter 11 places forward. Decrypt it. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A row of 100 pixels with 24 bits per pixel contains 4 runs. Run-length encoding stores each run as an 8-bit count and a 24-bit colour. How many bits are saved by encoding the row? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> The letter `T` is `1010100` in 7-bit ASCII. Encrypt it with the Vernam cipher using the key `1110110`. Give 7 bits. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">9</span> This question is about **logic gates and circuits**.

<span class="xp">(a)</span> In a circuit, gate 1 is NOR with inputs A and B. Gate 2 is XOR with inputs C and D. Gate 3 is XOR with inputs from gates 1 and 2. Gate 4 is OR with inputs from gate 3 and A. When A = 0, B = 0, C = 0 and D = 1, write the outputs of gates 1, 2, 3 and 4 in order, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Write the output column of the truth table for $Q = (\overline{C} + A) \cdot B$ as 8 bits, with the rows in the order ABC = 000, 001, 010, 011, 100, 101, 110, 111. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> In NAND gates, a NOT costs 1, an AND costs 2, an OR costs 3 and an XOR costs 4. A circuit has 10 XOR gates and 8 NOT gates. If each is replaced separately with no sharing, how many NAND gates are needed? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">10</span> This question is about **Boolean algebra and Karnaugh maps**.

<span class="xp">(a)</span> How many cells of a four-variable Karnaugh map (A, B, C, D) contain a 1 for $F = A \cdot B \cdot C + \overline{A} \cdot \overline{B} \cdot C$? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Write the column for $F = (A + B) \cdot C$ in a truth table as 8 bits, with ABC in the order 000, 001, up to 111. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A Karnaugh map for $F = (B \oplus C) \cdot A$ has A down the side and BC along the top in the order 00, 01, 11, 10. Write the four entries of the row A = 1, from left to right, as 4 bits. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A term with 1 letter is read from a Karnaugh map with 5 variables. How many cells are in its group? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">11</span> This question is about **networks and the internet**.

<span class="xp">(a)</span> A 74,702-byte message is split into packets. Each holds at most 500 bytes of data and has a 60-byte header. How many bytes are sent in total? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A client at 172.24.74.215 uses client port 64131 to connect to a server that offers SMTP on its well-known port. What is the destination port number in the client's segments? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Page A is linked to by T1 (PageRank 1, 5 outgoing links), T2 (PageRank 2, 2 outgoing links). Use $PR(A) = (1 - d) + d \sum PR(T_i)/C(T_i)$ with $d = 0.85$ to find the PageRank of A to 3 significant figures. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A signal can take 32 different levels and changes 1200 times a second. What is the bit rate in bits per second? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> What is the broadcast address of the subnet that contains 10.18.117.7 with mask 255.255.255.224? The broadcast address has every host bit set to 1. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">12</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A team is writing a game that must run quickly on several kinds of computer. Discuss which translators they should use during development and for release. <span class="xm">[5]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
