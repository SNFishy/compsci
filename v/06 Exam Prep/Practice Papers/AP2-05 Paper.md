---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "AP2-05"
marks: 100
type: "paper"
markscheme: "AP2-05 Mark Scheme"
chapters: [5, 6, 7, 8, 9, 10, 11, 15, 16, 18]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "AP2-05"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/AP2-05 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] AP2-05 · A-level Computer Science practice paper
> **A-level Paper 2 · Computer systems · Paper 5**
> Time allowed: **2 hours 30 minutes** · Total: **100 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[AP2-05 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/AP2-05 Paper.md", "code": "AP2-05", "mins": 150, "qs": [[1, 5], [2, 6], [3, 6], [4, 8], [5, 8], [6, 8], [7, 9], [8, 10], [9, 11], [10, 11], [11, 12], [12, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "AP2-05", "paper": "06 Exam Prep/Practice Papers/AP2-05 Paper.md", "marks": 100, "mins": 150})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "AP2-05", "where": "paper", "marks": 100, "ms": "06 Exam Prep/Practice Papers/AP2-05 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/AP2-05 Paper.md", "ms": "06 Exam Prep/Practice Papers/AP2-05 Mark Scheme.md", "code": "AP2-05", "marks": 100})
```

<span class="xq">1</span> This question is about **Boolean algebra and Karnaugh maps**.

<span class="xp">(a)</span> A term with 2 letters is read from a Karnaugh map with 6 variables. How many cells are in its group? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> How many cells of a four-variable Karnaugh map (A, B, C, D) contain a 1 for $F = A \cdot B + A \cdot C$? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **number systems and binary arithmetic**.

<span class="xp">(a)</span> The 8-bit unsigned number `10110100` is shifted right logically by 1 place. Give the result in denary. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> The byte `10110101` is in two's complement. Convert it to denary. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Find `11101010` OR `10100110`. Give 8 bits. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **the CPU and assembly language**.

<span class="xp">(a)</span> This program uses the Little Man Computer instructions.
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
n      DAT  4
a      DAT  15
t      DAT  4
one    DAT  1
```

What number is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> This program uses the Little Man Computer instructions.
```text
       LDA  x
       ADD  y
       STA  z
       ADD  x
       ADD  z
       OUT
       HLT
x      DAT  47
y      DAT  24
z      DAT  17
```

What number is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **networks and the internet**.

<span class="xp">(a)</span> How many seconds does it take to send a 42 MB file over a 8 Mbit/s link? Use 1 MB = 1,000,000 bytes and 1 Mbit = 1,000,000 bits, and ignore latency and overheads. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A client at 172.30.210.110 uses client port 56137 to connect to a server that offers POP3 on its well-known port. What is the destination port number in the client's segments? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> An IPv4 subnet uses the subnet mask 255.255.255.240. How many addresses can be given to devices? The network and broadcast addresses cannot be used. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A 26,061-byte message is split into packets that each hold at most 1000 bytes of data. How many packets are needed? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **text, images and sound as data**.

<span class="xp">(a)</span> An uncompressed mono recording is sampled at 16000 Hz with 8 bits per sample and takes up 80000 bytes. How many seconds does it last? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> The 7 data bits `0101111` are to be sent with odd parity, with the parity bit placed at the front. Write the 8 bits sent. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A sound is sampled at 18000 Hz. By Nyquist's theorem, what is the highest frequency in Hz that can be captured? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> An 18 MB file is sent over a link running at 4 Mbit/s. How many seconds does it take? Use 1 MB $= 10^6$ bytes, 1 Mbit $= 10^6$ bits, and ignore any extra data sent. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question is about **operating systems and translators**.

<span class="xp">(a)</span> Processes arrive together at time 0 and join the queue in this order, with the time each needs in brackets: A (4), B (6), C (3). They are scheduled by round robin with a time slice of 3. A process that finishes early gives up the rest of its slice, and switching takes no time. List the processes in the order in which they finish, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A program of priority 1 is running. At time 6 an interrupt from a printer (priority 2) arrives, and its service routine needs 9 ms. At time 7 an interrupt from a network card (priority 4) arrives, and its routine needs 3 ms. A higher number is a higher priority, times are in ms, and saving registers takes no time. Give the times at which the first and the second routine finish, in that order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Lexical analysis splits this line of Python into tokens. Each keyword, identifier, number, operator, bracket and colon is one token. How many tokens are passed on to syntax analysis?
```python
x = total * 44 + y  # update
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">7</span> This question is about **Boolean algebra and Karnaugh maps**.

<span class="xp">(a)</span> A student claims that $F = B + A \cdot C$ and $G = (B + A) \cdot C$ are equivalent. For how many of the 8 combinations of A, B and C do F and G have different values? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A Karnaugh map for $F = \overline{B + A} \cdot C$ has A down the side and BC along the top in the order 00, 01, 11, 10. Write the four entries of the row A = 0, from left to right, as 4 bits. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A term with 3 letters is read from a Karnaugh map with 5 variables. How many cells are in its group? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">8</span> This question is about **databases and SQL**.

<span class="xp">(a)</span> How many rows does this query return?
```text
Customer
CustID  Name
1       Kofi
2       Amir
3       Dev
4       Ella

Orders
OrderID  CustID  Total
20       1       34
21       1       27
22       2       14
23       3       54
24       2       77
25       2       44
```

```sql
SELECT Name, Total FROM Customer, Orders
WHERE Customer.CustID = Orders.CustID
AND Total > 31;
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> List the names that this query returns, in order.
```text
Member
ID  Name  Town   Age
1   Iris  York   23
2   Dev   Leeds  60
3   Gita  Leeds  62
4   Jude  Bath   51
5   Cara  Bath   55
6   Finn  Leeds  36
```

```sql
SELECT Name FROM Member
WHERE Age > 38 AND Town <> 'Leeds'
ORDER BY Name;
```
<span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A stock level is 59. Ella and Gita both read it at the same time, with no locking. Ella sells 8 and Gita sells 3. Each works out a new level from the value they read and writes it back. Ella writes last. What stock level is stored at the end? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> These statements are run in order.
```text
Item
ID  Name  Stock
1   Cup   7
2   Rug   27
3   Mug   17
4   Bag   13
5   Pen   12
```

```sql
UPDATE Item SET Stock = Stock + 3 WHERE Stock < 20;
DELETE FROM Item WHERE Stock > 21;
SELECT SUM(Stock) FROM Item;
```
What number does the last statement return? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">9</span> This question is about **compression, encryption and hashing**.

<span class="xp">(a)</span> Encrypt `WIZARD` with a Caesar cipher that shifts each letter 13 places forward. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Compress `WWWWWWBBBBWWWWWWBBBBBBB` with run-length encoding. Write each run as its count followed by its letter, including counts of 1. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A Vernam cipher gave the ciphertext `0000000` with the key `1000001`. Find the 7 plaintext bits. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A hash starts at 0. For each letter in turn (A = 1, B = 2, up to Z = 26) it becomes (hash × 5 + letter) MOD 23. Find the hash of `MOU`. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> A file of 64 MB is compressed to 32 MB. By what percentage has its size been reduced? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">10</span> This question is about **law, ethics and society**.

<span class="xp">(a)</span> A UK author writes a program guide in 1934 and dies in 1953. Copyright in a literary work lasts until the end of the calendar year 70 years after the year of the author's death. In which year does the copyright end (on 31 December)? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A program accepts insurance claims. It says yes to 48 of 200 people in group X and 74 of 150 people in group Y. Work out the rate for X divided by the rate for Y, to 3 significant figures. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> An organisation becomes aware of a personal data breach at 14:00 on Friday. If it must report the breach within 72 hours, on which day of the week is the deadline? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> An office leaves 206 computers on for 14 hours every night for 190 nights. Each uses 30 W while idle. How many kilowatt-hours of energy are wasted? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> For the most serious breaches of the UK GDPR, the maximum fine is £17.5 million or 4% of annual worldwide turnover, whichever is higher. A company has an annual worldwide turnover of £925 million. What is the maximum fine, in millions of pounds? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">11</span> This question is about **logic gates and circuits**.

<span class="xp">(a)</span> Write the output column of the truth table for $Q = (\overline{B} + A) \cdot \overline{C}$ as 8 bits, with the rows in the order ABC = 000, 001, 010, 011, 100, 101, 110, 111. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> In a circuit, gate 1 is AND with inputs A and B. Gate 2 is OR with inputs C and D. Gate 3 is OR with inputs from gates 1 and 2. Gate 4 is OR with inputs from gate 3 and A. When A = 0, B = 1, C = 1 and D = 0, write the outputs of gates 1, 2, 3 and 4 in order, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A D-type flip-flop is triggered by the rising edge of its clock. At the start Q = 1. At time steps 1 to 6 the clock is `000101` and D is `000110`. If the clock goes from 0 to 1 between two steps, Q takes the value of D at the later step. Write the value of Q at each step as 6 bits. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> In NAND gates, a NOT costs 1, an AND costs 2, an OR costs 3 and an XOR costs 4. A circuit has 5 XOR gates and 10 OR gates. If each is replaced separately with no sharing, how many NAND gates are needed? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">12</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> Explain how logic circuits allow a processor to add two 8-bit numbers and keep the answer. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
