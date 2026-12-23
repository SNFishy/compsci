---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y1-03"
marks: 80
type: "paper"
markscheme: "Y1-03 Mark Scheme"
chapters: [19, 20, 21, 22, 23, 25, 27]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y1-03"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y1-03 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y1-03 · University computer science, first year
> **University Year 1 examination · Paper 3**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[Y1-03 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y1-03 Paper.md", "code": "Y1-03", "mins": 120, "qs": [[1, 9], [2, 9], [3, 10], [4, 11], [5, 11], [6, 12], [7, 13], [8, 5]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y1-03", "paper": "06 Exam Prep/Practice Papers/Y1-03 Paper.md", "marks": 80, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y1-03", "where": "paper", "marks": 80, "ms": "06 Exam Prep/Practice Papers/Y1-03 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y1-03 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y1-03 Mark Scheme.md", "code": "Y1-03", "marks": 80})
```

<span class="xq">1</span> This question is about **asymptotic analysis and recurrences**.

<span class="xp">(a)</span> Find the critical exponent $\log_b a$ used in the master theorem for $T(n) = 9T(n/6) + f(n)$. Give 3 significant figures. <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> $T(n) = T(n/3) + 1$ for $n > 1$, and $T(1) = 5$. Find $T(81)$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> What does this program print?
```python
count = 0
for i in range(1, 21):
    for j in range(20 // i):
        count += 1
print(count)
```
<span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> To show that $5n + 73 = O(n)$ with the constant $c = 8$, you need $5n + 73 \le 8n$ for all $n \ge n_0$. What is the smallest integer $n_0$ that works? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **logic, sets and relations**.

<span class="xp">(a)</span> $\lvert A \rvert = 38$, $\lvert B \rvert = 27$ and $\lvert A \cap B \rvert = 16$. Find $\lvert A \cup B \rvert$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> R is the relation {(2, 3), (2, 5), (4, 1), (5, 2), (5, 3)} on the integers from 1 to 5. How many pairs are in its transitive closure? Count pairs such as (1, 1) if they are in it. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> The truth table of $(\neg (P \land Q)) \land R$ has 8 rows. In how many of them is the formula true? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **combinational and sequential logic**.

<span class="xp">(a)</span> In a 16-bit ripple-carry adder the first stage produces its carry out 56 ps after the inputs arrive. Every later stage produces its carry out 31 ps after its carry in is ready. How many picoseconds pass before the final carry out is ready? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A memory has 512 words of 19 bits. A decoder selects one word line from the binary address. How many address bits does the decoder need? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A 5-bit adder and subtractor has a control line M (0 = add, 1 = subtract). Its inputs are A = 01111, B = 10111 and M = 0. What is the 5-bit result? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Between two registers there are two logic paths. One has blocks with delays 290, 350, 340 ps in series, and the other has 340, 300 ps in series. The clock-to-Q delay is 80 ps and the setup time is 40 ps. What is the maximum clock frequency in GHz? (Give 3 significant figures.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **proof and induction for algorithms**.

<span class="xp">(a)</span> What does this program print?
```python
def f(n):
    if n == 0:
        return 0
    return 3 * f(n - 1) + 2
print(f(4))
```
<span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> The variant n strictly decreases, so this loop stops. What does it print?
```python
n = 4448
steps = 0
while n > 0:
    n = n // 3
    steps += 1
print(steps)
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Use Euclid's algorithm to find the greatest common divisor of 113 and 37. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> What does this program print? An invariant will save you from tracing every step.
```python
a, b, total = 36, 26, 0
while a > 0:
    if a % 2 == 1:
        total = total + b
    a = a // 2
    b = b * 2
print(total)
```
<span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **lists, amortisation and hash tables**.

<span class="xp">(a)</span> An array starts empty with 10 slots. When an append finds it full, it is copied into a new array with 10 more slots. How many item copies are made in total during 73 appends? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A hash table with chaining has 9 slots and uses h(k) = k mod 9. The keys 17, 61, 39, 31, 70, 81, 12, 64 are inserted. How many pairs of keys collide (have the same slot)? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A binary counter holds 46, which is 101110 in binary. How many bits change when 1 is added? Count a new leading 1 as a change. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A string hash starts with h = 0. For each character in turn it sets h = (h × 7 + v) mod 97, where v is 1 for a, 2 for b, and so on. What is the hash of "bhc"? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question is about **sorting in depth**.

<span class="xp">(a)</span> Least-significant-digit radix sort in base 10 is used on `[755, 745, 263, 340, 735, 805]`. Give the list after the first pass, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Counting sort is used on `[3, 3, 1, 3, 3, 2, 0, 1, 2, 2, 1]`, whose keys are from 0 to 3. For each key from 0 to 3, give the index in the sorted output where its block starts (indices begin at 0). If a key does not occur, give the total number of smaller keys. Separate the values with commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A comparison-based algorithm sorts 8 distinct items. Use a decision tree to find the smallest whole number of comparisons that the worst case can have according to this argument. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> The sorted lists `[7, 22, 36, 38, 49]` and `[13, 33, 40, 44, 48]` are merged by repeatedly comparing the two front items and moving the smaller one to the output. When one list is empty, the rest of the other is copied without comparisons. How many comparisons are made? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">7</span> This question is about **counting and probability**.

<span class="xp">(a)</span> Items are placed in 28 boxes. What is the smallest number of items that guarantees that some box holds at least 3, however they are placed? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> 55 keys are hashed independently and uniformly into 21 slots. What is the expected number of empty slots? Give 3 significant figures. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A team of 2 is chosen from 7 people. The order does not matter. How many teams are possible? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> How many integers from 1 to 364 are divisible by 10 or by 3 (or both)? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> Passwords of length 4 are made from the letters A, B, C, D (4 symbols) and the symbols # and % (2 symbols). Repeats are allowed. How many passwords contain at least one of the symbols # and %? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">8</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> Explain why digital systems are normally built as synchronous circuits, and discuss what limits their speed. <span class="xm">[5]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
