---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "AP2-08"
marks: 100
type: "paper"
markscheme: "AP2-08 Mark Scheme"
chapters: [5, 6, 7, 8, 9, 10, 11, 15, 16, 18]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "AP2-08"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/AP2-08 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] AP2-08 · A-level Computer Science practice paper
> **A-level Paper 2 · Computer systems · Paper 8**
> Time allowed: **2 hours 30 minutes** · Total: **100 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[AP2-08 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/AP2-08 Paper.md", "code": "AP2-08", "mins": 150, "qs": [[1, 6], [2, 6], [3, 6], [4, 8], [5, 8], [6, 8], [7, 9], [8, 10], [9, 11], [10, 11], [11, 11], [12, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "AP2-08", "paper": "06 Exam Prep/Practice Papers/AP2-08 Paper.md", "marks": 100, "mins": 150})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "AP2-08", "where": "paper", "marks": 100, "ms": "06 Exam Prep/Practice Papers/AP2-08 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/AP2-08 Paper.md", "ms": "06 Exam Prep/Practice Papers/AP2-08 Mark Scheme.md", "code": "AP2-08", "marks": 100})
```

<span class="xq">1</span> This question is about **compression, encryption and hashing**.

<span class="xp">(a)</span> A row of 100 pixels with 8 bits per pixel contains 3 runs. Run-length encoding stores each run as an 8-bit count and an 8-bit colour. How many bits does the encoded row need? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Encrypt `LOGIC` with a Caesar cipher that shifts each letter 12 places forward. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A file of 144 MB is compressed to 36 MB. By what percentage has its size been reduced? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **logic gates and circuits**.

<span class="xp">(a)</span> A D-type flip-flop is triggered by the rising edge of its clock. At the start Q = 1. At time steps 1 to 8 the clock is `01010101` and D is `01001000`. If the clock goes from 0 to 1 between two steps, Q takes the value of D at the later step. Write the value of Q at each step as 8 bits. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Write the output column of the truth table for $Q = \overline{B + \overline{A}} \cdot \overline{C}$ as 8 bits, with the rows in the order ABC = 000, 001, 010, 011, 100, 101, 110, 111. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **text, images and sound as data**.

<span class="xp">(a)</span> The first 12 digits of an ISBN-13 are `978868144367`. The digits are multiplied by 1, 3, 1, 3 and so on from the left, and added up. The check digit brings the total up to a multiple of 10. Find the check digit. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Data is sent with majority voting, each bit being sent three times in a row. The receiver gets `011 111 011 000 110`. What 5 bits of data does it accept? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> The ASCII code for `A` is 65. What is the code, in denary, for `U`? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **number systems and binary arithmetic**.

<span class="xp">(a)</span> Add the unsigned binary numbers `00110110` and `01000111`. Give the 8-bit result. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> The number `10010.111` is in 8-bit fixed point two's complement, with 3 bits after the binary point. Convert it to denary. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Find `11111101` AND `10110100`. Give 8 bits. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> The 8-bit unsigned number `00011001` is shifted left logically by 3 places. Give the result in denary. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **law, ethics and society**.

<span class="xp">(a)</span> An office leaves 171 computers on for 9 hours every night for 100 nights. Each uses 30 W while idle. How many kilowatt-hours of energy are wasted? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A program accepts insurance claims. It says yes to 8 of 50 people in group X and 168 of 250 people in group Y. Work out the rate for X divided by the rate for Y, to 3 significant figures. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A UK author writes a program guide in 1975 and dies in 2008. Copyright in a literary work lasts until the end of the calendar year 70 years after the year of the author's death. In which year does the copyright end (on 31 December)? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question is about **the CPU and assembly language**.

<span class="xp">(a)</span> This program uses the Little Man Computer instructions.
```text
loop   LDA  n
       BRZ  end
       SUB  one
       STA  n
       LDA  t
       SUB  a
       STA  t
       BRA  loop
end    LDA  t
       OUT
       HLT
n      DAT  5
a      DAT  8
t      DAT  55
one    DAT  1
```

What number is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> In this program # marks an immediate value, and BNE branches if the values compared are not equal. The first register named in ADD, SUB and LSL receives the result.
```text
        MOV R0, #7
        MOV R1, #3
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

<span class="xp">(c)</span> In memory, location 22 holds 15, location 27 holds 33, location 43 holds 22, location 48 holds 64. The index register holds 5. A load instruction has the operand 43. What value is loaded with immediate addressing? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">7</span> This question is about **Boolean algebra and Karnaugh maps**.

<span class="xp">(a)</span> A student claims that $F = \overline{B \cdot C}$ and $G = \overline{B} \cdot \overline{C}$ are equivalent. For how many of the 8 combinations of A, B and C do F and G have different values? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A group of 4 cells is made on a Karnaugh map with 3 variables. How many variables appear in the term for this group? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A Karnaugh map for $F = B \cdot A + \overline{B} \cdot C$ has A down the side and BC along the top in the order 00, 01, 11, 10. Write the four entries of the row A = 0, from left to right, as 4 bits. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">8</span> This question is about **operating systems and translators**.

<span class="xp">(a)</span> Processes arrive together at time 0 and join the queue in this order, with the time each needs in brackets: A (7), B (2), C (8), D (1). They are scheduled by round robin with a time slice of 2. A process that finishes early gives up the rest of its slice, and switching takes no time. List the processes in the order in which they finish, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A program of 359 KB is loaded using 2 KB pages. How many KB are wasted in the last page? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Jobs arrive together at time 0 and join the queue in this order, with the time each needs in brackets: A (2), B (4), C (3), D (10). They are run by first come first served, each to completion. Find the mean completion time. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Lexical analysis splits this line of Python into tokens. Each keyword, identifier, number, operator, bracket and colon is one token. How many tokens are passed on to syntax analysis?
```python
while rate < score + 40:
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">9</span> This question is about **the CPU and assembly language**.

<span class="xp">(a)</span> 198 instructions go through a 3-stage pipeline. Each stage takes one clock cycle and there are no stalls. How many cycles are needed? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> An instruction is 16 bits long. The operand uses 9 bits and the rest is the opcode. How many different operations can there be at most? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> This program uses the Little Man Computer instructions.
```text
       LDA  x
       ADD  z
       STA  z
       SUB  z
       ADD  x
       OUT
       HLT
x      DAT  13
y      DAT  9
z      DAT  20
```

What number is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> In memory, location 21 holds 37, location 26 holds 99, location 37 holds 8, location 63 holds 79. The index register holds 5. A load instruction has the operand 21. What value is loaded with indirect addressing? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> A program executes 12 billion instructions (12 × 10⁹) at an average of 3 clock cycles each on a 2 GHz processor. How long does it take in seconds? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">10</span> This question is about **networks and the internet**.

<span class="xp">(a)</span> How many seconds does it take to send a 51 MB file over a 10 Mbit/s link? Use 1 MB = 1,000,000 bytes and 1 Mbit = 1,000,000 bits, and ignore latency and overheads. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> An IPv4 subnet uses a /25 prefix. How many addresses can be given to devices? The network and broadcast addresses cannot be used. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A client at 10.1.83.84 uses client port 61155 to connect to a server that offers FTP (control) on its well-known port. What is the destination port number in the client's segments? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A link has a bit rate of 28800 bits per second and a baud rate of 9600. How many different signal levels does it use? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> Page A is linked to by T1 (PageRank 1, 1 outgoing link), T2 (PageRank 0.5, 2 outgoing links). Use $PR(A) = (1 - d) + d \sum PR(T_i)/C(T_i)$ with $d = 0.85$ to find the PageRank of A to 3 significant figures. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">11</span> This question is about **databases and SQL**.

<span class="xp">(a)</span> What number does this query return?
```text
Member
ID  Name  Town   Age
1   Finn  Leeds  55
2   Gita  Leeds  18
3   Ella  Bath   44
4   Jude  Leeds  46
5   Amir  York   62
6   Iris  Leeds  37
7   Lena  Leeds  43
```

```sql
SELECT MAX(Age) FROM Member
WHERE Town = 'York';
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> What number does this query return?
```text
Customer
CustID  Name
1       Cara
2       Amir
3       Lena
4       Dev

Orders
OrderID  CustID  Total
20       3       37
21       4       41
22       2       83
23       1       80
24       1       7
25       1       54
```

```sql
SELECT SUM(Total) FROM Customer, Orders
WHERE Customer.CustID = Orders.CustID
AND Name = 'Lena';
```
<span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> These statements are run in order.
```text
Item
ID  Name  Stock
1   Rug   26
2   Lamp  1
3   Fan   6
4   Pen   33
5   Bag   20
```

```sql
DELETE FROM Item WHERE Stock > 29;
UPDATE Item SET Stock = Stock + 5 WHERE Stock < 17;
SELECT SUM(Stock) FROM Item;
```
What number does the last statement return? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> List the names that this query returns, in order.
```text
Member
ID  Name  Town   Age
1   Amir  Leeds  22
2   Dev   York   19
3   Ella  Leeds  59
4   Lena  York   66
5   Iris  York   67
6   Hugo  Bath   21
```

```sql
SELECT Name FROM Member
WHERE Town <> 'Leeds'
ORDER BY Age DESC;
```
<span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">12</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> Explain how logic circuits allow a processor to add two 8-bit numbers and keep the answer. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
