---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "AP2-12"
marks: 100
type: "paper"
markscheme: "AP2-12 Mark Scheme"
chapters: [5, 6, 7, 8, 9, 10, 11, 15, 16, 18]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "AP2-12"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/AP2-12 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] AP2-12 · A-level Computer Science practice paper
> **A-level Paper 2 · Computer systems · Paper 12**
> Time allowed: **2 hours 30 minutes** · Total: **100 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[AP2-12 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/AP2-12 Paper.md", "code": "AP2-12", "mins": 150, "qs": [[1, 2], [2, 6], [3, 7], [4, 9], [5, 9], [6, 10], [7, 12], [8, 12], [9, 13], [10, 14], [11, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "AP2-12", "paper": "06 Exam Prep/Practice Papers/AP2-12 Paper.md", "marks": 100, "mins": 150})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "AP2-12", "where": "paper", "marks": 100, "ms": "06 Exam Prep/Practice Papers/AP2-12 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/AP2-12 Paper.md", "ms": "06 Exam Prep/Practice Papers/AP2-12 Mark Scheme.md", "code": "AP2-12", "marks": 100})
```

<span class="xq">1</span> This question is about **operating systems and translators**.

<span class="xp">(a)</span> Lexical analysis splits this line of Python into tokens. Each keyword, identifier, number, operator, bracket and colon is one token. How many tokens are passed on to syntax analysis?
```python
tax = x - price / (34 + 6)   # step 6
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **law, ethics and society**.

<span class="xp">(a)</span> A program approves loans. It says yes to 11 of 40 people in group X and 26 of 60 people in group Y. Work out the rate for X divided by the rate for Y, to 3 significant figures. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A face recognition camera scans 20,000 people who are not on a watch list. It wrongly flags 0.1% of them. How many innocent people are flagged? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> For the most serious breaches of the UK GDPR, the maximum fine is £17.5 million or 4% of annual worldwide turnover, whichever is higher. A company has an annual worldwide turnover of £219 million. What is the maximum fine, in millions of pounds? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **networks and the internet**.

<span class="xp">(a)</span> A client at 10.226.151.112 uses client port 55140 to connect to a server that offers FTP (control) on its well-known port. What is the destination port number in the client's segments? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A link has a bit rate of 3000 bits per second and a baud rate of 600. How many different signal levels does it use? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> How many seconds does it take to send an 18 MB file over a 100 Mbit/s link? Use 1 MB = 1,000,000 bytes and 1 Mbit = 1,000,000 bits, and ignore latency and overheads. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A 3,853-byte message is split into packets that each hold at most 1400 bytes of data. How many packets are needed? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **text, images and sound as data**.

<span class="xp">(a)</span> An image is 1000 by 500 pixels with a colour depth of 1 bit. Find the size of the pixel data in bytes. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A 64 MB file is sent over a link running at 20 Mbit/s. How many seconds does it take? Use 1 MB $= 10^6$ bytes, 1 Mbit $= 10^6$ bits, and ignore any extra data sent. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> The ASCII code for `A` is 65. What is the code, in denary, for `T`? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A mono sound lasting 20 seconds is sampled at 16000 Hz with 16 bits per sample. Find its uncompressed size in bytes. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **compression, encryption and hashing**.

<span class="xp">(a)</span> A row of 80 pixels with 3 bits per pixel contains 5 runs. Run-length encoding stores each run as a 5-bit count and a 3-bit colour. How many bits are saved by encoding the row? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A file of 275 MB is compressed to 22 MB. Find the compression ratio (original size divided by compressed size). <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A Vernam cipher gave the ciphertext `0011100` with the key `1001010`. Find the 7 plaintext bits. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> `KOYOY` was made with a Caesar cipher that shifts each letter 20 places forward. Decrypt it. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> 16 people use asymmetric encryption, each with their own public and private key. How many keys are there altogether? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question is about **databases and SQL**.

<span class="xp">(a)</span> These statements are run in order.
```text
Item
ID  Name  Stock
1   Mug   21
2   Cup   4
3   Lamp  39
4   Bag   13
5   Pen   33
```

```sql
DELETE FROM Item WHERE Stock > 12;
UPDATE Item SET Stock = Stock + 3 WHERE Stock < 20;
SELECT SUM(Stock) FROM Item;
```
What number does the last statement return? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Student has 20 rows and Course has 57 rows. How many rows does `SELECT * FROM Student, Course` return? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A stock level is 72. Kofi and Beth both read it at the same time, with no locking. Kofi sells 5, Beth sells 2, and each writes back a new level based on the value they read. Beth writes last. By how much is the stored level wrong? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> What number does this query return?
```text
Member
ID  Name  Town   Age
1   Amir  Leeds  24
2   Finn  Bath   39
3   Lena  Bath   20
4   Kofi  York   18
5   Hugo  York   46
6   Ella  York   16
7   Iris  Leeds  37
```

```sql
SELECT SUM(Age) FROM Member
WHERE Town = 'Bath';
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">7</span> This question is about **the CPU and assembly language**.

<span class="xp">(a)</span> This program uses the Little Man Computer instructions.
```text
       LDA  x
       SUB  y
       STA  z
       ADD  z
       SUB  y
       OUT
       HLT
x      DAT  33
y      DAT  2
z      DAT  21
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

The input is 16. List the numbers output, in order, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A processor has 16 address lines. How many different memory locations can it address? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> In this program # marks an immediate value, and BNE branches if the values compared are not equal. The first register named in ADD, SUB and LSL receives the result.
```text
        MOV R0, #4
        MOV R1, #3
        MOV R2, #4
loop:   ADD R0, R0, R2
        SUB R2, R2, #1
        CMP R2, #0
        BNE loop
        HALT
```

What value is in R0 at the end? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> In memory, location 25 holds 26, location 26 holds 15, location 28 holds 19, location 30 holds 89. The index register holds 5. A load instruction has the operand 25. What value is loaded with direct addressing? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">8</span> This question is about **number systems and binary arithmetic**.

<span class="xp">(a)</span> Convert the binary number `10111001` to hexadecimal. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> The number `0100.1111` is in 8-bit fixed point two's complement, with 4 bits after the binary point. Convert it to denary. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A floating point number has mantissa `1.1100101` and exponent `0101`, both in two's complement. Normalise it. Give the new mantissa bits, then the new exponent bits, separated by a comma (leave out the binary point). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Find `10000001` OR `11101101`. Give 8 bits. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> 5.28 is stored in binary with 1 bit after the point, rounded to the nearest value available. What is the absolute error? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">9</span> This question is about **Boolean algebra and Karnaugh maps**.

<span class="xp">(a)</span> A Karnaugh map for $F = (B + A) \cdot C$ has A down the side and BC along the top in the order 00, 01, 11, 10. Write the four entries of the row A = 1, from left to right, as 4 bits. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Write the column for $F = \overline{C + A} \cdot B$ in a truth table as 8 bits, with ABC in the order 000, 001, up to 111. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A student claims that $F = B + \overline{C}$ and $G = B \oplus \overline{C}$ are equivalent. For how many of the 8 combinations of A, B and C do F and G have different values? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> How many cells of a four-variable Karnaugh map (A, B, C, D) contain a 1 for $F = \overline{B} \cdot \overline{D} + \overline{A} \cdot \overline{C}$? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">10</span> This question is about **logic gates and circuits**.

<span class="xp">(a)</span> For how many of the 16 input combinations is $Q = A \cdot \overline{B} + C \cdot D$ equal to 1? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A D-type flip-flop is triggered by the rising edge of its clock. At the start Q = 1. At time steps 1 to 8 the clock is `01010010` and D is `11000100`. If the clock goes from 0 to 1 between two steps, Q takes the value of D at the later step. Write the value of Q at each step as 8 bits. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> In NAND gates, a NOT costs 1, an AND costs 2, an OR costs 3 and an XOR costs 4. A circuit has 8 AND gates and 3 NOT gates. If each is replaced separately with no sharing, how many NAND gates are needed? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Write the output column of the truth table for $Q = (A + C) \oplus B$ as 8 bits, with the rows in the order ABC = 000, 001, 010, 011, 100, 101, 110, 111. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> A D-type flip-flop is triggered by the rising edge of its clock. At the start Q = 1. At time steps 1 to 6 the clock is `000101` and D is `100011`. If the clock goes from 0 to 1 between two steps, Q takes the value of D at the later step. Write the value of Q at each step as 6 bits. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">11</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A college with 800 students is choosing between a client-server network and a peer-to-peer network. Discuss which is more suitable. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
