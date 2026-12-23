---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y1-16"
marks: 80
type: "paper"
markscheme: "Y1-16 Mark Scheme"
chapters: [19, 20, 21, 22, 23, 24, 25, 27, 28]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y1-16"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y1-16 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y1-16 · University computer science, first year
> **University Year 1 examination · Paper 16**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[Y1-16 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y1-16 Paper.md", "code": "Y1-16", "mins": 120, "qs": [[1, 6], [2, 7], [3, 7], [4, 8], [5, 8], [6, 8], [7, 9], [8, 9], [9, 13], [10, 5]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y1-16", "paper": "06 Exam Prep/Practice Papers/Y1-16 Paper.md", "marks": 80, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y1-16", "where": "paper", "marks": 80, "ms": "06 Exam Prep/Practice Papers/Y1-16 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y1-16 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y1-16 Mark Scheme.md", "code": "Y1-16", "marks": 80})
```

<span class="xq">1</span> This question is about **combinational and sequential logic**.

<span class="xp">(a)</span> In an 8-bit ripple-carry adder the first stage produces its carry out 41 ps after the inputs arrive. Every later stage produces its carry out 40 ps after its carry in is ready. How many picoseconds pass before the final carry out is ready? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A circuit must choose one of 4 words of 32 bits each. It is built only from 1-bit 2-to-1 multiplexers arranged as a tree for each bit. How many 2-to-1 multiplexers are needed? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A memory has 4096 words of 7 bits. A decoder selects one word line from the binary address. How many address bits does the decoder need? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **lists, amortisation and hash tables**.

<span class="xp">(a)</span> A dynamic array starts empty with capacity 2. When an append finds it full, its capacity is multiplied by 3 and every item is copied. How many item copies are made in total during 497 appends? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A chained hash table has 1024 slots and holds 2524 keys. Under simple uniform hashing, what is the expected number of keys looked at in an unsuccessful search? Give 3 significant figures. <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> An array starts empty with 100 slots. When an append finds it full, it is copied into a new array with 100 more slots. How many item copies are made in total during 438 appends? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **proof and induction for algorithms**.

<span class="xp">(a)</span> Euclid's algorithm repeats `a, b = b, a % b` while b is not 0. It starts with a = 90 and b = 23. How many times does the loop body run? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> The value of n strictly decreases, so this loop stops. What does it print?
```python
n = 174
steps = 0
while n > 0:
    n = n - 5
    steps += 1
print(steps)
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Find $1 + 2 + 4 + 8 + \dots + 2^{7}$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **building a CPU**.

<span class="xp">(a)</span> In a single-cycle processor the instruction memory takes 290 ps, a register file read or write 70 ps, the ALU 210 ps and the data memory 260 ps. Other delays are ignored. What is the shortest clock period in picoseconds if the processor must support `add`, `lw`, `sw` and `beq`? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> 85% of a program's running time is made 10 times faster. The rest does not change. What is the overall speedup, to 3 significant figures? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> 95% of a program's running time is made 3 times faster. The rest does not change. What is the overall speedup, to 3 significant figures? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **balanced trees and heaps**.

<span class="xp">(a)</span> A B-tree has minimum degree t = 424, so every node except the root has at least t - 1 keys and no node has more than 2t - 1 keys. What is the greatest number of children of any node? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A binary min-heap is stored in the list `[31, 45, 68, 86, 59, 76]` with its root at index 0. The minimum is removed: the last item is moved to the root and sifted down. Give the new list, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A binary min-heap is stored in the list `[4, 17, 23, 87, 68, 50, 24, 89]` with its root at index 0. The key 43 is inserted. Give the new list, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question is about **logic, sets and relations**.

<span class="xp">(a)</span> The truth table of $R \rightarrow (\neg P \lor Q)$ has 8 rows. In how many of them is the formula true? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> $\lvert A \rvert = 6$ and $\lvert B \rvert = 4$. How many elements does $A \times B$ have? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> R is the relation {(1, 5), (2, 4), (4, 1), (4, 5), (5, 1)} on the integers from 1 to 5. How many pairs are in its transitive closure? Count pairs such as (1, 1) if they are in it. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">7</span> This question is about **counting and probability**.

<span class="xp">(a)</span> How many integers from 1 to 791 are divisible by 10 or by 3 (or both)? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Passwords of length 6 are made from the letters a to f (6 symbols) and digits (10 symbols). Repeats are allowed. How many passwords contain at least one of digits? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Each of 5 servers is busy with probability 0.3, independently. What is the probability that exactly 3 of them are busy? Give 3 significant figures. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">8</span> This question is about **asymptotic analysis and recurrences**.

<span class="xp">(a)</span> $T(n) = T(n/4) + n$ for $n > 1$, and $T(1) = 3$. Find $T(64)$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> What does this program print?
```python
count = 0
for i in range(5):
    for j in range(i, 5):
        for k in range(6):
            count += 1
print(count)
```
<span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Find the critical exponent $\log_b a$ used in the master theorem for $T(n) = 12T(n/5) + f(n)$. Give 3 significant figures. <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> To show that $n + 62 = O(n)$ with the constant $c = 2$, you need $n + 62 \le 2n$ for all $n \ge n_0$. What is the smallest integer $n_0$ that works? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">9</span> This question is about **sorting in depth**.

<span class="xp">(a)</span> Quicksort with the last item as pivot sorts a list of 191 distinct items that is already in increasing order. Each partition of k items makes k - 1 comparisons. How many comparisons are made in total? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A comparison-based algorithm merges two sorted lists of 5 and 9 items, all distinct. Use a decision tree to find the smallest whole number of comparisons that the worst case can have according to this argument. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> 
```python
def partition(a):
    p, i = a[-1], 0
    for j in range(len(a) - 1):
        if a[j] <= p:
            a[i], a[j] = a[j], a[i]
            i += 1
    a[i], a[-1] = a[-1], a[i]
```
Give the list `a = [18, 51, 10, 28, 3, 21, 31]` after `partition(a)`, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Counting sort is used on `[3, 1, 2, 3, 2, 0, 0, 1]`, whose keys are from 0 to 3. For each key from 0 to 3, give the index in the sorted output where its block starts (indices begin at 0). If a key does not occur, give the total number of smaller keys. Separate the values with commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">10</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> Explain why digital systems are normally built as synchronous circuits, and discuss what limits their speed. <span class="xm">[5]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
