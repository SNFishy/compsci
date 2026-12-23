---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y1-02"
marks: 80
type: "paper"
markscheme: "Y1-02 Mark Scheme"
chapters: [19, 21, 23, 24, 25, 26, 27, 28]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y1-02"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y1-02 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y1-02 · University computer science, first year
> **University Year 1 examination · Paper 2**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[Y1-02 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y1-02 Paper.md", "code": "Y1-02", "mins": 120, "qs": [[1, 6], [2, 7], [3, 10], [4, 12], [5, 13], [6, 13], [7, 13], [8, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y1-02", "paper": "06 Exam Prep/Practice Papers/Y1-02 Paper.md", "marks": 80, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y1-02", "where": "paper", "marks": 80, "ms": "06 Exam Prep/Practice Papers/Y1-02 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y1-02 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y1-02 Mark Scheme.md", "code": "Y1-02", "marks": 80})
```

<span class="xq">1</span> This question is about **building a CPU**.

<span class="xp">(a)</span> A program executes 35% ALU instructions (1 cycle each), 20% loads and stores (5 cycles each) and 45% branches (2 cycles each). It executes 4 x 10^9 instructions on a 2 GHz processor. How many seconds does it take? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> 65% of a program's running time is made 8 times faster. The rest does not change. What is the overall speedup, to 3 significant figures? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **logic, sets and relations**.

<span class="xp">(a)</span> The truth table of $(P \leftrightarrow Q) \lor \neg R$ has 8 rows. In how many of them is the formula true? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> $A = \{3, 5, 6, 8, 10\}$, $B = \{2, 5, 8, 9\}$ and $C = \{2, 4, 5, 6, 8, 9\}$. List the members of $(A \setminus B) \cup (B \setminus A)$ in ascending order. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> On the set of integers from 0 to 14, let a R b when a - b is a multiple of 3. List the equivalence class of 1 in ascending order. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **counting and probability**.

<span class="xp">(a)</span> Each of 10 servers is busy with probability 0.2, independently. What is the probability that exactly 3 of them are busy? Give 3 significant figures. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> 9 keys are hashed independently and uniformly into 100 slots. What is the probability that at least two keys share a slot? Give 3 significant figures (work it out exactly, not with the approximation). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> 5% of parts are faulty. A check flags 99% of those that are faulty and 2% of those that are not. One of the parts is flagged. What is the probability that it is faulty? Give a decimal to 3 significant figures. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **combinational and sequential logic**.

<span class="xp">(a)</span> A 5-bit adder and subtractor has a control line M (0 = add, 1 = subtract). Its inputs are A = 10000, B = 10000 and M = 0. What is the 5-bit result? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> In a 48-bit ripple-carry adder the first stage produces its carry out 44 ps after the inputs arrive. Every later stage produces its carry out 38 ps after its carry in is ready. How many picoseconds pass before the final carry out is ready? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A 3-to-8 decoder has the input 001. Write its outputs as 8 bits, with output 7 on the left and output 0 on the right. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> An SR latch starts with Q = 0. Its inputs take these values of (S, R) in order: (0, 1), (0, 1), (0, 1), (1, 0), (1, 0), (1, 0), (0, 0). Give Q after each one, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> A circuit must choose one of 16 words of 16 bits each. It is built only from 1-bit 2-to-1 multiplexers arranged as a tree for each bit. How many 2-to-1 multiplexers are needed? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **sorting in depth**.

<span class="xp">(a)</span> A comparison-based algorithm sorts 11 distinct items. Use a decision tree to find the smallest whole number of comparisons that the worst case can have according to this argument. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Quicksort with the last item as pivot sorts a list of 245 distinct items that is already in increasing order. Each partition of k items makes k - 1 comparisons. How many comparisons are made in total? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Least-significant-digit radix sort in base 10 is used on `[916, 657, 402, 337, 775, 293]`. Give the list after the first pass, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> 
```python
def partition(a):
    p, i = a[-1], 0
    for j in range(len(a) - 1):
        if a[j] <= p:
            a[i], a[j] = a[j], a[i]
            i += 1
    a[i], a[-1] = a[-1], a[i]
```
Give the list `a = [53, 17, 8, 51, 30, 36, 11]` after `partition(a)`, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question is about **balanced trees and heaps**.

<span class="xp">(a)</span> A binary min-heap is stored in the list `[18, 75, 23, 84, 81, 31, 73]` with its root at index 0. The minimum is removed: the last item is moved to the root and sifted down. Give the new list, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> The list `[42, 7, 24, 59, 6, 27, 35, 16]` is turned into a min-heap by the bottom-up method: sift down each index from 3 to 0, always swapping with the smaller child. Give the final list, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> The keys 11, 39, 3, 55, 5, 51, 16 are inserted in this order into an empty binary search tree with no balancing. What is the height of the tree, counted in edges (a single node has height 0)? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A binary min-heap is stored in the list `[8, 21, 18, 37, 57, 72, 53, 42, 54]` with its root at index 0. The key 51 is inserted. Give the new list, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">7</span> This question is about **memory, references and pointers**.

<span class="xp">(a)</span> Part of a memory is shown as address: contents. 16: 44, 20: 16, 24: 20, 44: 650, 60: 24. A program starts with the pointer 60 and loads a value from that address. It uses each loaded value as the next address. What value is loaded by load number 4? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> An array of 8-byte items starts at address 4056. Which index has the item at address 4136? (Indices start at 0.) <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> 
```python
def f(p):
    p.append(3)
    p = [7]

x = [17, 2]
f(x)
print(x)
```
What does this program print? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A record has fields of 1, 2, 8 bytes in this order. Each field starts at a multiple of its own size, and the total size is rounded up to a multiple of the largest field. How many bytes of padding does the record contain? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> The 32-bit value 0x3C0BB57C is stored from address 0x11C on a little-endian machine. Which byte (two hex digits) is at address 0x11E? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">8</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A web service stores millions of session records and looks them up by a text identifier. Evaluate the use of a hash table for this job. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
