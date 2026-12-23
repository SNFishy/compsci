---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "AP2-04"
marks: 100
type: "paper"
markscheme: "AP2-04 Mark Scheme"
chapters: [5, 6, 7, 8, 9, 10, 11, 15, 16, 18]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "AP2-04"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/AP2-04 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] AP2-04 · A-level Computer Science practice paper
> **A-level Paper 2 · Computer systems · Paper 4**
> Time allowed: **2 hours 30 minutes** · Total: **100 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[AP2-04 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/AP2-04 Paper.md", "code": "AP2-04", "mins": 150, "qs": [[1, 3], [2, 6], [3, 6], [4, 6], [5, 7], [6, 7], [7, 7], [8, 9], [9, 9], [10, 11], [11, 11], [12, 12], [13, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "AP2-04", "paper": "06 Exam Prep/Practice Papers/AP2-04 Paper.md", "marks": 100, "mins": 150})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "AP2-04", "where": "paper", "marks": 100, "ms": "06 Exam Prep/Practice Papers/AP2-04 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/AP2-04 Paper.md", "ms": "06 Exam Prep/Practice Papers/AP2-04 Mark Scheme.md", "code": "AP2-04", "marks": 100})
```

<span class="xq">1</span> This question is about **law, ethics and society**.

<span class="xp">(a)</span> A program accepts insurance claims. It says yes to 57 of 200 people in group X and 80 of 150 people in group Y. Work out the rate for X divided by the rate for Y, to 3 significant figures. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **Boolean algebra and Karnaugh maps**.

<span class="xp">(a)</span> A Karnaugh map for $F = (\overline{B} \oplus C) \cdot \overline{A}$ has A down the side and BC along the top in the order 00, 01, 11, 10. Write the four entries of the row A = 1, from left to right, as 4 bits. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> How many cells of a four-variable Karnaugh map (A, B, C, D) contain a 1 for $F = \overline{C} \cdot D + B \cdot \overline{D}$? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **text, images and sound as data**.

<span class="xp">(a)</span> The ASCII code for `a` is 97. What is the code, in denary, for `i`? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> An image uses 697 different colours. What is the smallest colour depth, in bits, that will do? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> The 7 data bits `1000100` are to be sent with even parity, with the parity bit placed at the front. Write the 8 bits sent. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A sound is sampled at 31800 Hz. By Nyquist's theorem, what is the highest frequency in Hz that can be captured? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **the CPU and assembly language**.

<span class="xp">(a)</span> In this program # marks an immediate value, and BNE branches if the values compared are not equal. The first register named in ADD, SUB and LSL receives the result.
```text
        MOV R0, #3
        MOV R1, #2
        MOV R2, #6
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
       LDA  x
       ADD  y
       STA  z
       SUB  y
       ADD  x
       OUT
       HLT
x      DAT  30
y      DAT  2
z      DAT  6
```

What number is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **number systems and binary arithmetic**.

<span class="xp">(a)</span> Convert the hexadecimal number `7F6` to binary, using 4 bits for each digit. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Write -2.75 in 8-bit fixed point two's complement, with 2 bits after the binary point. Give the 8 bits without the point. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Convert the denary number 45 to 8-bit unsigned binary. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question is about **operating systems and translators**.

<span class="xp">(a)</span> A program of 291 KB is loaded using 2 KB pages. How many pages does it need? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> The page size is 1024 bytes. The page table maps page 0 to frame 6, page 1 to frame 5, page 2 to frame 16, page 3 to frame 19. Find the physical address for the logical address 2432. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Lexical analysis splits this line of Python into tokens. Each keyword, identifier, number, operator, bracket and colon is one token. How many tokens are passed on to syntax analysis?
```python
print(total + 78)  # check this
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">7</span> This question is about **databases and SQL**.

<span class="xp">(a)</span> What number does this query return?
```text
Member
ID  Name  Town   Age
1   Lena  Bath   32
2   Dev   Leeds  44
3   Amir  Bath   31
4   Gita  Bath   43
5   Iris  Leeds  58
6   Beth  Leeds  69
7   Kofi  Bath   48
```

```sql
SELECT MIN(Age) FROM Member
WHERE Town <> 'Leeds';
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> List the names that this query returns, in order.
```text
Member
ID  Name  Town   Age
1   Gita  Leeds  38
2   Kofi  Bath   63
3   Ella  Leeds  35
4   Beth  York   25
5   Amir  Bath   56
6   Jude  Bath   68
```

```sql
SELECT Name FROM Member
WHERE Town = 'Leeds'
ORDER BY Age;
```
<span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> How many rows does this query return?
```text
Customer
CustID  Name
1       Amir
2       Hugo
3       Gita

Orders
OrderID  CustID  Total
20       3       78
21       1       47
22       1       80
23       2       44
24       3       10
25       2       23
```

```sql
SELECT Name, Total FROM Customer, Orders
WHERE Customer.CustID = Orders.CustID
AND Total > 20;
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">8</span> This question is about **logic gates and circuits**.

<span class="xp">(a)</span> A D-type flip-flop is triggered by the rising edge of its clock. At the start Q = 1. At time steps 1 to 7 the clock is `0101010` and D is `0001100`. If the clock goes from 0 to 1 between two steps, Q takes the value of D at the later step. Write the value of Q at each step as 7 bits. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> For how many of the 8 input combinations is $Q = (\overline{B} + \overline{A}) \cdot (\overline{A} + \overline{C})$ equal to 1? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Write the output column of the truth table for $Q = \overline{(\overline{C} + \overline{A}) \cdot B}$ as 8 bits, with the rows in the order ABC = 000, 001, 010, 011, 100, 101, 110, 111. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">9</span> This question is about **compression, encryption and hashing**.

<span class="xp">(a)</span> A symmetric cipher uses a 12-bit key. How many different keys would a brute-force attack have to try at most? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A row of 32 pixels with 4 bits per pixel contains 4 runs. Run-length encoding stores each run as a 4-bit count and a 4-bit colour. How many bits are saved by encoding the row? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A file of 12 MB is compressed to 3 MB. Find the compression ratio (original size divided by compressed size). <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Run-length encoding writes each run as a count followed by a letter. Decode `5B7R3G4B7G`. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> Encrypt `STACK` with a Caesar cipher that shifts each letter 16 places forward. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">10</span> This question is about **compression, encryption and hashing**.

<span class="xp">(a)</span> Compress `ZZXXXXYYX` with run-length encoding. Write each run as its count followed by its letter, including counts of 1. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> `GIOMY` was made with a Caesar cipher that shifts each letter 20 places forward. Decrypt it. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A row of 80 pixels with 24 bits per pixel contains 10 runs. Run-length encoding stores each run as an 8-bit count and a 24-bit colour. How many bits does the encoded row need? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A hash starts at 0. For each letter in turn (A = 1, B = 2, up to Z = 26) it becomes (hash × 5 + letter) MOD 17. Find the hash of `BYT`. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> A Vernam cipher gave the ciphertext `0111101` with the key `1111000`. Find the 7 plaintext bits. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">11</span> This question is about **law, ethics and society**.

<span class="xp">(a)</span> A face recognition camera scans 50,000 innocent people and 10 wanted people. It flags 0.5% of the innocent people and 80% of the wanted people. What percentage of the people flagged are really wanted? Give 3 significant figures. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> An office leaves 11 computers on for 9 hours every night for 150 nights. Each uses 40 W while idle. How many kilowatt-hours of energy are wasted? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> An organisation becomes aware of a personal data breach that must be reported within 72 hours. It has already spent 47 hours investigating. How many hours are left before the deadline? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> For the most serious breaches of the UK GDPR, the maximum fine is £17.5 million or 4% of annual worldwide turnover, whichever is higher. A company has an annual worldwide turnover of £28 million. What is the maximum fine, in millions of pounds? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> A UK author writes a program guide in 1989 and dies in 2024. Copyright in a literary work lasts until the end of the calendar year 70 years after the year of the author's death. In which year does the copyright end (on 31 December)? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">12</span> This question is about **networks and the internet**.

<span class="xp">(a)</span> Page A is linked to by T1 (PageRank 1, 3 outgoing links), T2 (PageRank 0.8, 4 outgoing links). Use $PR(A) = (1 - d) + d \sum PR(T_i)/C(T_i)$ with $d = 0.85$ to find the PageRank of A to 3 significant figures. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> What is the broadcast address of the subnet that contains 10.151.67.246 with mask 255.255.254.0? The broadcast address has every host bit set to 1. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A signal can take 8 different levels and changes 9600 times a second. What is the bit rate in bits per second? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> How many seconds does it take to send a 61 MB file over a 5 Mbit/s link? Use 1 MB = 1,000,000 bytes and 1 Mbit = 1,000,000 bits, and ignore latency and overheads. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> A 21,185-byte message is split into packets that each hold at most 1400 bytes of data. How many packets are needed? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">13</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> An online shop needs to protect its customers' passwords, card payments and messages. Discuss how hashing and the two kinds of encryption should be used. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
