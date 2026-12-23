---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "AP2-07"
marks: 100
type: "paper"
markscheme: "AP2-07 Mark Scheme"
chapters: [5, 6, 7, 8, 9, 10, 11, 15, 16, 18]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "AP2-07"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/AP2-07 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] AP2-07 · A-level Computer Science practice paper
> **A-level Paper 2 · Computer systems · Paper 7**
> Time allowed: **2 hours 30 minutes** · Total: **100 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[AP2-07 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/AP2-07 Paper.md", "code": "AP2-07", "mins": 150, "qs": [[1, 5], [2, 5], [3, 6], [4, 6], [5, 7], [6, 9], [7, 9], [8, 11], [9, 11], [10, 13], [11, 13], [12, 5]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "AP2-07", "paper": "06 Exam Prep/Practice Papers/AP2-07 Paper.md", "marks": 100, "mins": 150})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "AP2-07", "where": "paper", "marks": 100, "ms": "06 Exam Prep/Practice Papers/AP2-07 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/AP2-07 Paper.md", "ms": "06 Exam Prep/Practice Papers/AP2-07 Mark Scheme.md", "code": "AP2-07", "marks": 100})
```

<span class="xq">1</span> This question is about **text, images and sound as data**.

<span class="xp">(a)</span> The 7 data bits `1001000` are to be sent with even parity, with the parity bit placed at the front. Write the 8 bits sent. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> An image is 500 by 600 pixels with a colour depth of 16 bits. Find the size of the pixel data in bytes. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **operating systems and translators**.

<span class="xp">(a)</span> A program of priority 1 is running. At time 20 an interrupt from a keyboard (priority 7) arrives, and its service routine needs 7 ms. At time 21 an interrupt from a timer (priority 2) arrives, and its routine needs 4 ms. A higher number is a higher priority, times are in ms, and saving registers takes no time. Give the times at which the first and the second routine finish, in that order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A program of 133 KB is loaded using 16 KB pages. How many KB are wasted in the last page? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **compression, encryption and hashing**.

<span class="xp">(a)</span> A Vernam cipher gave the ciphertext `1110101` with the key `0100000`. Find the 7 plaintext bits. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Compress `WWWWWWWBBBWWWWBBBWWWWWBBBBBBB` with run-length encoding. Write each run as its count followed by its letter, including counts of 1. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> 8 people want to exchange messages in private, with a separate symmetric key for every pair. How many keys are needed altogether? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **networks and the internet**.

<span class="xp">(a)</span> A device has IP address 10.44.188.125 and subnet mask 255.255.254.0. What is its network identifier (network address)? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> What is the broadcast address of the subnet that contains 192.168.1.154 with mask 255.255.255.240? The broadcast address has every host bit set to 1. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **Boolean algebra and Karnaugh maps**.

<span class="xp">(a)</span> A student claims that $F = \overline{A \cdot C}$ and $G = \overline{A} \cdot \overline{C}$ are equivalent. For how many of the 8 combinations of A, B and C do F and G have different values? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Write the column for $F = (\overline{C} + A) \cdot \overline{B}$ in a truth table as 8 bits, with ABC in the order 000, 001, up to 111. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question is about **number systems and binary arithmetic**.

<span class="xp">(a)</span> Find `01010110` OR `10111100`. Give 8 bits. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> The byte `10100101` is in two's complement. Convert it to denary. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> 5.97 is stored in binary with 2 bits after the point, rounded to the nearest value available. What is the absolute error? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> An 8-bit register holds unsigned integers. 197 is added to a register holding 156, and any ninth bit is lost. What denary value is left in the register? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">7</span> This question is about **law, ethics and society**.

<span class="xp">(a)</span> A UK author writes a program guide in 1934 and dies in 1958. Copyright in a literary work lasts until the end of the calendar year 70 years after the year of the author's death. In which year does the copyright end (on 31 December)? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> An organisation becomes aware of a personal data breach that must be reported within 72 hours. It has already spent 53 hours investigating. How many hours are left before the deadline? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A face recognition camera scans 250,000 people who are not on a watch list. It wrongly flags 0.1% of them. How many innocent people are flagged? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> For the most serious breaches of the UK GDPR, the maximum fine is £17.5 million or 4% of annual worldwide turnover, whichever is higher. A company has an annual worldwide turnover of £189 million. What is the maximum fine, in millions of pounds? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> A program accepts insurance claims. It says yes to 10 of 40 people in group X and 31 of 50 people in group Y. Work out the rate for X divided by the rate for Y, to 3 significant figures. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">8</span> This question is about **the CPU and assembly language**.

<span class="xp">(a)</span> This program uses the Little Man Computer instructions.
```text
       LDA  x
       ADD  y
       STA  z
       SUB  y
       ADD  x
       OUT
       HLT
x      DAT  56
y      DAT  38
z      DAT  20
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
d      DAT  6
```

The input is 30. List the numbers output, in order, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> This program uses the Little Man Computer instructions.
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
a      DAT  5
t      DAT  7
one    DAT  1
```

What number is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> In memory, location 32 holds 10, location 39 holds 32, location 44 holds 81, location 64 holds 35. The index register holds 5. A load instruction has the operand 39. What value is loaded with immediate addressing? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">9</span> This question is about **logic gates and circuits**.

<span class="xp">(a)</span> In NAND gates, a NOT costs 1, an AND costs 2, an OR costs 3 and an XOR costs 4. A circuit has 12 OR gates and 4 XOR gates. If each is replaced separately with no sharing, how many NAND gates are needed? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Write the output column of the truth table for $Q = (\overline{B} + \overline{A}) \cdot (\overline{A} + \overline{C})$ as 8 bits, with the rows in the order ABC = 000, 001, 010, 011, 100, 101, 110, 111. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> For how many of the 8 input combinations is $Q = \overline{(\overline{B} + C) \cdot A}$ equal to 1? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A 4-bit ripple-carry adder adds `1101` and `1000` with a first carry in of 0. List the carry out of each of the four full adders, starting from the rightmost column, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">10</span> This question is about **operating systems and translators**.

<span class="xp">(a)</span> The page size is 512 bytes. The page table maps page 0 to frame 17, page 1 to frame 7, page 2 to frame 8, page 3 to frame 13, page 4 to frame 1, page 5 to frame 14. Find the physical address for the logical address 2281. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Lexical analysis splits this line of Python into tokens. Each keyword, identifier, number, operator, bracket and colon is one token. How many tokens are passed on to syntax analysis?
```python
while x < tax + 80:
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A program of 306 KB is loaded using 16 KB pages. How many KB are wasted in the last page? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Jobs arrive together at time 0 and join the queue in this order, with the time each needs in brackets: A (12), B (10), C (2), D (3). They are run by shortest job first, each to completion. Find the mean completion time. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> Lexical analysis splits this line of Python into tokens. Each keyword, identifier, number, operator, bracket and colon is one token. How many tokens are passed on to syntax analysis?
```python
while price < tax + 36:
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">11</span> This question is about **databases and SQL**.

<span class="xp">(a)</span> What number does this query return?
```text
Member
ID  Name  Town   Age
1   Lena  Leeds  49
2   Hugo  Bath   63
3   Gita  Leeds  34
4   Cara  York   61
5   Finn  Leeds  56
6   Amir  Leeds  17
7   Ella  Leeds  69
```

```sql
SELECT MIN(Age) FROM Member
WHERE Town <> 'York';
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> List the names that this query returns, in order.
```text
Member
ID  Name  Town   Age
1   Iris  York   66
2   Ella  Leeds  58
3   Gita  York   33
4   Kofi  Bath   25
5   Dev   Leeds  28
6   Finn  Bath   17
```

```sql
SELECT Name FROM Member
WHERE Age < 28 AND Town <> 'Leeds'
ORDER BY Age DESC;
```
<span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> These statements are run in order.
```text
Item
ID  Name  Stock
1   Rug   36
2   Fan   39
3   Cup   33
4   Pen   4
5   Bag   27
```

```sql
DELETE FROM Item WHERE Stock > 25;
UPDATE Item SET Stock = Stock + 3 WHERE Stock < 21;
SELECT SUM(Stock) FROM Item;
```
What number does the last statement return? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A stock level is 28. Ella and Iris both read it at the same time, with no locking. Ella sells 6, Iris sells 9, and each writes back a new level based on the value they read. Ella writes last. By how much is the stored level wrong? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> How many rows does this query return?
```text
Customer
CustID  Name
1       Jude
2       Dev
3       Ella

Orders
OrderID  CustID  Total
20       3       79
21       2       10
22       3       27
23       1       65
24       1       73
25       2       26
```

```sql
SELECT Name, Total FROM Customer, Orders
WHERE Customer.CustID = Orders.CustID
AND Total > 25;
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">12</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> Explain how a designer could take a problem described in words and produce a circuit with as few gates as possible, and why this is worth doing. <span class="xm">[5]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
