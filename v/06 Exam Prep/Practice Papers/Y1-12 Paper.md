---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y1-12"
marks: 80
type: "paper"
markscheme: "Y1-12 Mark Scheme"
chapters: [19, 20, 21, 22, 24, 26, 28]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y1-12"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y1-12 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y1-12 · University computer science, first year
> **University Year 1 examination · Paper 12**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[Y1-12 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y1-12 Paper.md", "code": "Y1-12", "mins": 120, "qs": [[1, 7], [2, 9], [3, 11], [4, 11], [5, 12], [6, 12], [7, 12], [8, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y1-12", "paper": "06 Exam Prep/Practice Papers/Y1-12 Paper.md", "marks": 80, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y1-12", "where": "paper", "marks": 80, "ms": "06 Exam Prep/Practice Papers/Y1-12 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y1-12 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y1-12 Mark Scheme.md", "code": "Y1-12", "marks": 80})
```

<span class="xq">1</span> This question is about **counting and probability**.

<span class="xp">(a)</span> 10 keys are hashed independently and uniformly into 25 slots. What is the expected number of empty slots? Give 3 significant figures. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A team of 4 is chosen from 14 people. The order does not matter. How many teams are possible? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> 708 keys are stored in a hash table with 41 slots that uses chaining. What is the largest number k for which you can be certain that some slot holds at least k keys? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **building a CPU**.

<span class="xp">(a)</span> 
```text
addi x5, x0, 3
addi x6, x0, 19
sub x6, x6, x7
add x7, x5, x5
addi x7, x5, 4
```
All registers start at 0. What value (in decimal) does x7 hold after this RISC-V program? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> The RISC-V I format is immediate (12 bits), rs1 (5), funct3 (3), rd (5), opcode (7), from bit 31 down to bit 0. What is the immediate as a signed decimal number in the I format instruction 0xDC7A7C13? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> In a single-cycle processor the instruction memory takes 260 ps, a register file read or write 50 ps, the ALU 220 ps and the data memory 160 ps. Other delays are ignored. The clock period is set by `lw`. How many picoseconds of each cycle are wasted when `add` runs? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **balanced trees and heaps**.

<span class="xp">(a)</span> A B-tree has minimum degree t = 6, so every node except the root has at least t - 1 keys and no node has more than 2t - 1 keys. What is the greatest number of keys in any node? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A binary min-heap is stored in the list `[2, 6, 36, 34, 20, 67, 53, 44, 81]` with its root at index 0. The minimum is removed: the last item is moved to the root and sifted down. Give the new list, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> The list `[27, 34, 56, 33, 58, 26, 54]` is turned into a min-heap by the bottom-up method: sift down each index from 2 to 0, always swapping with the smaller child. Give the final list, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A large binary heap is stored in a list with its root at index 1. What is the index of the right child of the item at index 15? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **logic, sets and relations**.

<span class="xp">(a)</span> The truth table of $(P \leftrightarrow Q) \lor \neg R$ has 8 rows. In how many of them is the formula true? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> R is the relation {(1, 2), (1, 4), (2, 1), (4, 1), (4, 2)} on the integers from 1 to 5. How many pairs are in its transitive closure? Count pairs such as (1, 1) if they are in it. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> $\lvert A \rvert = 2$ and $\lvert B \rvert = 4$. How many different functions are there from A to B? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> $A = \{4, 8, 11, 12\}$, $B = \{1, 2, 5, 8, 10, 12\}$ and $C = \{2, 5, 9, 10\}$. List the members of $(A \cup B) \cap C$ in ascending order. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **asymptotic analysis and recurrences**.

<span class="xp">(a)</span> In the recursion tree of $T(n) = 5T(n/2) + n^2$ with $n = 32$, the root is level 0. What is the total work done on level 4, outside the recursive calls? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> What does this program print?
```python
count = 0
for i in range(1, 17):
    for j in range(16 // i):
        count += 1
print(count)
```
<span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> To show that $3n^2 + 58n = O(n^2)$ with the constant $c = 5$, what is the smallest integer $n_0 \ge 1$ for which $3n^2 + 58n \le 5n^2$ for all $n \ge n_0$? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Find the critical exponent $\log_b a$ used in the master theorem for $T(n) = 2T(n/5) + f(n)$. Give 3 significant figures. <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> $T(n) = 3T(n/2) + 1$ for $n > 1$, and $T(1) = 2$. Find $T(16)$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question is about **proof and induction for algorithms**.

<span class="xp">(a)</span> Euclid's algorithm repeats `a, b = b, a % b` while b is not 0. It starts with a = 200 and b = 39. How many times does the loop body run? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> The value of n strictly decreases, so this loop stops. What does it print?
```python
n = 185
steps = 0
while n > 0:
    n = n - 8
    steps += 1
print(steps)
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> What does this program print?
```python
def f(n):
    if n == 0:
        return 1
    return 2 * f(n - 1) + 1
print(f(4))
```
<span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Postage is made up from 4p and 7p stamps, as many as you like of each. Find the smallest n such that every amount of n pence or more can be made. (This n is where the base cases of a strong induction start.) <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">7</span> This question is about **memory, references and pointers**.

<span class="xp">(a)</span> Four bytes in memory, from the lowest address up, are 89 59 20 1C. What 32-bit value do they form on a little-endian machine? Give 8 hex digits. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> An array of 1-byte items starts at address 5296. What is the address of the item with index 17? (Indices start at 0.) <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> 
```python
x = [3, 18]
y = x[:]
y.append(2)
x[0] = 6
print(x, y)
```
What does this program print? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> 
```python
def f(p):
    p += [1]
    p = [8]

x = [11, 16]
f(x)
print(x)
```
What does this program print? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> Part of a memory is shown as address: contents. 8: 746, 12: 40, 32: 12, 40: 8, 48: 32. A program starts with the pointer 48 and loads a value from that address. It uses each loaded value as the next address. What value is loaded by load number 2? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">8</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> Explain how you would prove that insertion sort is totally correct. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
