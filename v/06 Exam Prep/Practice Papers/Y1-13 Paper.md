---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y1-13"
marks: 80
type: "paper"
markscheme: "Y1-13 Mark Scheme"
chapters: [19, 20, 21, 22, 23, 24, 27]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y1-13"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y1-13 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y1-13 · University computer science, first year
> **University Year 1 examination · Paper 13**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[Y1-13 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y1-13 Paper.md", "code": "Y1-13", "mins": 120, "qs": [[1, 8], [2, 8], [3, 11], [4, 11], [5, 11], [6, 12], [7, 13], [8, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y1-13", "paper": "06 Exam Prep/Practice Papers/Y1-13 Paper.md", "marks": 80, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y1-13", "where": "paper", "marks": 80, "ms": "06 Exam Prep/Practice Papers/Y1-13 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y1-13 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y1-13 Mark Scheme.md", "code": "Y1-13", "marks": 80})
```

<span class="xq">1</span> This question is about **asymptotic analysis and recurrences**.

<span class="xp">(a)</span> Find the critical exponent $\log_b a$ used in the master theorem for $T(n) = 27T(n/7) + f(n)$. Give 3 significant figures. <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> In the recursion tree of $T(n) = 4T(n/4) + n$, the root is level 0. How many nodes are on level 3? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> $T(n) = 2T(n/2) + 1$ for $n > 1$, and $T(1) = 1$. Find $T(16)$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> What does this program print?
```python
count = 0
for i in range(1, 13):
    for j in range(12 // i):
        count += 1
print(count)
```
<span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **proof and induction for algorithms**.

<span class="xp">(a)</span> Use Euclid's algorithm to find the greatest common divisor of 347 and 32. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> What does this program print? An invariant will save you from tracing every step.
```python
x, e = 2, 7
result = 1
while e > 0:
    if e % 2 == 1:
        result = result * x
    x = x * x
    e = e // 2
print(result)
```
<span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Use $\sum_{i=1}^{n} i^2 = \frac{n(n+1)(2n+1)}{6}$ to find $1^2 + 2^2 + \dots + 35^2$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **combinational and sequential logic**.

<span class="xp">(a)</span> Between two registers there are two logic paths. One has blocks with delays 240 ps in series, and the other has 70, 220 ps in series. The clock-to-Q delay is 60 ps and the setup time is 20 ps. What is the maximum clock frequency in GHz? (Give 3 significant figures.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A register bit has a write enable input WE and starts at 0. At 8 rising clock edges the inputs are D = 0, 1, 1, 1, 0, 1, 1, 0 and WE = 1, 0, 0, 1, 0, 0, 1, 1. Give its output after each edge, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A 4-bit adder and subtractor has a control line M (0 = add, 1 = subtract). Its inputs are A = 0101, B = 1010 and M = 1. What is the 4-bit result? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> In a 64-bit ripple-carry adder the first stage produces its carry out 32 ps after the inputs arrive. Every later stage produces its carry out 16 ps after its carry in is ready. How many picoseconds pass before the final carry out is ready? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **logic, sets and relations**.

<span class="xp">(a)</span> The truth table of $(P \rightarrow Q) \lor \neg R$ has 8 rows. In how many of them is the formula true? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> R is the relation {(1, 2), (2, 1), (3, 1), (3, 4)} on the integers from 1 to 5. How many pairs are in its transitive closure? Count pairs such as (1, 1) if they are in it. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> On the set of integers from 0 to 47, let a R b when a - b is a multiple of 3. How many equivalence classes does R have? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> $\lvert A \rvert = 10$ and $\lvert B \rvert = 6$. How many elements does $A \times B$ have? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> $A = \{3, 4, 5, 8, 9, 11\}$, $B = \{3, 4, 8, 9, 10, 11\}$ and $C = \{4, 6, 8, 10, 12\}$. List the members of $(A \setminus B) \cup (B \setminus A)$ in ascending order. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **balanced trees and heaps**.

<span class="xp">(a)</span> A binary min-heap is stored in the list `[5, 11, 20, 32, 69, 33, 58, 80]` with its root at index 0. The key 28 is inserted. Give the new list, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> The keys 55, 34, 37, 19, 25 are inserted in this order into an empty AVL tree, which is rebalanced after each insertion. List the keys of the final tree in level order (top to bottom, left to right), separated by commas. <span class="xm">[5]</span>

> [!answerlines|6]
>

<span class="xp">(c)</span> A binary min-heap is stored in the list `[22, 34, 40, 55, 37, 65, 45, 56, 70]` with its root at index 0. The minimum is removed: the last item is moved to the root and sifted down. Give the new list, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question is about **lists, amortisation and hash tables**.

<span class="xp">(a)</span> A dynamic array starts empty with capacity 1. When an append finds it full, its capacity is multiplied by 2. What is its capacity after 459 appends? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A hash table with open addressing has 1000 slots and holds 750 keys. Use the uniform hashing bound $1/(1-\alpha)$ to find the greatest expected number of probes in an unsuccessful search, to 3 significant figures. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A hash table with chaining has 5 slots and uses h(k) = k mod 5. The keys 95, 86, 68, 11, 103, 14, 107, 51 are inserted. How many keys are in the longest chain? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A string hash starts with h = 0. For each character in turn it sets h = (h × 7 + v) mod 13, where v is 1 for a, 2 for b, and so on. What is the hash of "hde"? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> A binary counter starts at 0 and 1 is added 44 times. How many bit changes are there in total? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">7</span> This question is about **counting and probability**.

<span class="xp">(a)</span> 9 keys are hashed independently and uniformly into 365 slots. What is the probability that at least two keys share a slot? Give 3 significant figures (work it out exactly, not with the approximation). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> 0.5% of logins are malicious. A check flags 95% of those that are malicious and 1% of those that are not. One of the logins is flagged. What is the probability that it is malicious? Give a decimal to 3 significant figures. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Each of 9 servers is busy with probability 0.1, independently. What is the probability that exactly 3 of them are busy? Give 3 significant figures. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Each attempt to connect succeeds with probability 0.04, independently. What is the expected number of attempts up to and including the first success? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> A code uses 2 different symbols chosen from 13, and order matters. How many codes are there? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">8</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> Explain how you would prove that insertion sort is totally correct. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
