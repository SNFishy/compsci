---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "AP2-02"
marks: 100
type: "paper"
markscheme: "AP2-02 Mark Scheme"
chapters: [5, 6, 7, 8, 9, 10, 11, 15, 16, 18]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "AP2-02"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/AP2-02 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] AP2-02 · A-level Computer Science practice paper
> **A-level Paper 2 · Computer systems · Paper 2**
> Time allowed: **2 hours 30 minutes** · Total: **100 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[AP2-02 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/AP2-02 Paper.md", "code": "AP2-02", "mins": 150, "qs": [[1, 7], [2, 8], [3, 8], [4, 9], [5, 9], [6, 10], [7, 10], [8, 10], [9, 11], [10, 12], [11, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "AP2-02", "paper": "06 Exam Prep/Practice Papers/AP2-02 Paper.md", "marks": 100, "mins": 150})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "AP2-02", "where": "paper", "marks": 100, "ms": "06 Exam Prep/Practice Papers/AP2-02 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/AP2-02 Paper.md", "ms": "06 Exam Prep/Practice Papers/AP2-02 Mark Scheme.md", "code": "AP2-02", "marks": 100})
```

<span class="xq">1</span> This question is about **databases and SQL**.

<span class="xp">(a)</span> What number does this query return?
```text
Member
ID  Name  Town   Age
1   Lena  York   67
2   Jude  Bath   53
3   Finn  York   41
4   Dev   York   31
5   Gita  York   36
6   Iris  Leeds  55
7   Ella  York   33
```

```sql
SELECT MAX(Age) FROM Member
WHERE Town <> 'York';
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Film has 42 rows and Cinema has 54 rows. Each row of Cinema has a foreign key that matches exactly one row of Film. How many rows does the join of the two tables on that key return? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> These statements are run in order.
```text
Item
ID  Name  Stock
1   Rug   14
2   Cup   12
3   Bag   37
4   Lamp  7
5   Pen   36
```

```sql
DELETE FROM Item WHERE Stock > 10;
UPDATE Item SET Stock = Stock + 4 WHERE Stock < 11;
SELECT SUM(Stock) FROM Item;
```
What number does the last statement return? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **text, images and sound as data**.

<span class="xp">(a)</span> Data is sent with majority voting, each bit being sent three times in a row. The receiver gets `100 011 000 100 000`. What 5 bits of data does it accept? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> An uncompressed mono recording is sampled at 8000 Hz with 24 bits per sample and takes up 240000 bytes. How many seconds does it last? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> An image uses 2109 different colours. What is the smallest colour depth, in bits, that will do? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A sound is sampled at 7400 Hz. By Nyquist's theorem, what is the highest frequency in Hz that can be captured? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **operating systems and translators**.

<span class="xp">(a)</span> Jobs arrive together at time 0 and join the queue in this order, with the time each needs in brackets: A (7), B (5), C (6), D (11). They are run by shortest job first, each to completion. Find the mean completion time. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Lexical analysis splits this line of Python into tokens. Each keyword, identifier, number, operator, bracket and colon is one token. How many tokens are passed on to syntax analysis?
```python
total = (rate + tax) * 36  # check this
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A program of priority 1 is running. At time 10 an interrupt from a printer (priority 7) arrives, and its service routine needs 6 ms. At time 15 an interrupt from a timer (priority 3) arrives, and its routine needs 3 ms. A higher number is a higher priority, times are in ms, and saving registers takes no time. Give the times at which the first and the second routine finish, in that order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **law, ethics and society**.

<span class="xp">(a)</span> An organisation becomes aware of a personal data breach at 16:00 on Saturday. If it must report the breach within 72 hours, on which day of the week is the deadline? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A face recognition camera scans 250,000 people who are not on a watch list. It wrongly flags 0.5% of them. How many innocent people are flagged? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A UK author writes a program guide in 1948 and dies in 1988. Copyright in a literary work lasts until the end of the calendar year 70 years after the year of the author's death. In which year does the copyright end (on 31 December)? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> For the most serious breaches of the UK GDPR, the maximum fine is £17.5 million or 4% of annual worldwide turnover, whichever is higher. A company has an annual worldwide turnover of £816 million. What is the maximum fine, in millions of pounds? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> A program offers interviews. It says yes to 13 of 50 people in group X and 41 of 100 people in group Y. Work out the rate for X divided by the rate for Y, to 3 significant figures. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **networks and the internet**.

<span class="xp">(a)</span> An IPv4 subnet uses the subnet mask 255.255.255.192. How many addresses can be given to devices? The network and broadcast addresses cannot be used. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> What is the broadcast address of the subnet that contains 10.18.242.16 with mask 255.255.240.0? The broadcast address has every host bit set to 1. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A device has IP address 10.105.141.15 and subnet mask 255.255.248.0. What is its network identifier (network address)? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question is about **number systems and binary arithmetic**.

<span class="xp">(a)</span> An 8-bit register holds unsigned integers. 135 is added to a register holding 164, and any ninth bit is lost. What denary value is left in the register? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> The 8-bit unsigned number `00011101` is shifted left logically by 3 places. Give the result in denary. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A floating point number has mantissa `1.1011001` and exponent `0010`, both in two's complement. Normalise it. Give the new mantissa bits, then the new exponent bits, separated by a comma (leave out the binary point). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A floating point number has mantissa `0.1101000` and exponent `1111`, both in two's complement. Convert it to denary. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">7</span> This question is about **the CPU and assembly language**.

<span class="xp">(a)</span> This program uses the Little Man Computer instructions.
```text
       LDA  x
       SUB  y
       STA  z
       ADD  x
       SUB  z
       OUT
       HLT
x      DAT  45
y      DAT  39
z      DAT  22
```

What number is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A program executes 20 billion instructions (20 × 10⁹) at an average of 5 clock cycles each on a 1 GHz processor. How long does it take in seconds? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> In memory, location 23 holds 8, location 39 holds 23, location 42 holds 90, location 61 holds 10. The index register holds 3. A load instruction has the operand 39. What value is loaded with indirect addressing? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> 163 instructions go through a 3-stage pipeline. Each stage takes one clock cycle and there are no stalls. How many cycles are needed? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> A processor has 12 address lines. How many different memory locations can it address? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xq">8</span> This question is about **compression, encryption and hashing**.

<span class="xp">(a)</span> `FJTJT` was made with a Caesar cipher that shifts each letter 15 places forward. Decrypt it. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A file of 50 MB is compressed to 5 MB. By what percentage has its size been reduced? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A plaintext `1001000` was encrypted with the Vernam cipher to give `0011010`. Find the 7 bits of the key. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A simple hash function adds up the positions of the letters in the alphabet (A = 1, B = 2, up to Z = 26) and takes the total MOD 23. Find the hash of `DATA`. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> A row of 48 pixels with 2 bits per pixel contains 14 runs. Run-length encoding stores each run as a 6-bit count and a 2-bit colour. How many bits does the encoded row need? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">9</span> This question is about **Boolean algebra and Karnaugh maps**.

<span class="xp">(a)</span> A group of 2 cells is made on a Karnaugh map with 5 variables. How many variables appear in the term for this group? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A Karnaugh map for $F = \overline{C + B} \cdot A$ has A down the side and BC along the top in the order 00, 01, 11, 10. Write the four entries of the row A = 0, from left to right, as 4 bits. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Write the column for $F = \overline{\overline{B} \cdot \overline{A} + \overline{C}}$ in a truth table as 8 bits, with ABC in the order 000, 001, up to 111. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> How many cells of a four-variable Karnaugh map (A, B, C, D) contain a 1 for $F = C \cdot D + \overline{B} \cdot \overline{D}$? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">10</span> This question is about **logic gates and circuits**.

<span class="xp">(a)</span> In a circuit, gate 1 is AND with inputs A and B. Gate 2 is AND with inputs C and D. Gate 3 is XOR with inputs from gates 1 and 2. Gate 4 is AND with inputs from gate 3 and A. When A = 1, B = 0, C = 0 and D = 0, write the outputs of gates 1, 2, 3 and 4 in order, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Write the output column of the truth table for $Q = (\overline{A} + C) \cdot (C + B)$ as 8 bits, with the rows in the order ABC = 000, 001, 010, 011, 100, 101, 110, 111. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A D-type flip-flop is triggered by the rising edge of its clock. At the start Q = 0. At time steps 1 to 8 the clock is `01010101` and D is `00001101`. If the clock goes from 0 to 1 between two steps, Q takes the value of D at the later step. Write the value of Q at each step as 8 bits. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> In NAND gates, a NOT costs 1, an AND costs 2, an OR costs 3 and an XOR costs 4. A circuit has 9 NOT gates and 11 AND gates. If each is replaced separately with no sharing, how many NAND gates are needed? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">11</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A company is choosing processors for a new range of battery-powered smart cameras. Discuss the features of the processor that it should consider. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
