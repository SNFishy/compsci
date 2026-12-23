---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 20
page: "questions"
tags: ["oc/ch20", "oc/questions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 20"]]})
```

> [!tabs]
> [[20 Source Notes|Source]] [[20 Simple Notes|Simple]] [[20 Derivations|Proofs]] [[20 Flashcards|Flashcards]] **Questions** [[20 Exam Paper|Paper]] [[20 Definitions|Defs]] [[20 Equations|Eqns]] [[19 Practice Questions|◀ 19]] [[21 Practice Questions|21 ▶]]

# 20 · Practice Questions

> [!lede]
> 31 questions for chapter 20

> [!about]- How this page works
> 17 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 20})
```

> [!list]- Show all 31 questions as one long list (for searching or printing)
> ### Question 20-1
> Describe the three parts of a loop invariant proof. [3]
>
> > [!mine]- Mark scheme
> > - initialisation: the invariant is true before the first iteration ✓
> > - maintenance: if it is true before an iteration it is true after it ✓
> > - termination: when the loop ends, the invariant and the false condition give the result ✓
>
>
> ### Question 20-2
> Prove by induction that $2^n > n$ for all $n \ge 0$. [4]
>
> > [!mine]- Mark scheme
> > - base case: $2^0 = 1 > 0$ ✓
> > - assume $2^k > k$ for some k ✓
> > - then $2^{k+1} = 2^k + 2^k > k + 2^k$ ✓
> > - $2^k \ge 1$, so $2^{k+1} > k + 1$ and the result follows by induction ✓
>
>
> ### Question 20-3
> Compare partial correctness with total correctness. [2]
>
> > [!mine]- Mark scheme
> > - partial correctness says that the answer is right if the algorithm stops ✓
> > - total correctness also requires that the algorithm always stops ✓
>
>
> ### Question 20-4
> Explain why Euclid's algorithm always stops. [3]
>
> > [!mine]- Mark scheme
> > - each iteration replaces b with a mod b ✓
> > - a mod b is at least 0 and less than b ✓
> > - so b is a natural number that strictly decreases and must reach 0 ✓
>
>
> ### Question 20-5
> State the precondition and postcondition of a binary search that returns an index or -1. [3]
>
> > [!mine]- Mark scheme
> > - precondition: the list is sorted in ascending order ✓
> > - postcondition: if an index is returned, the item at that index equals the target ✓
> > - if -1 is returned, the target is not in the list ✓
>
>
> ### Question 20-6
> Why is testing not the same as proving? [2]
>
> > [!mine]- Model answer
> > Tests check a limited number of inputs, while a program usually has far too many to try. A proof covers every input that meets the precondition.
>
>
> ### Question 20-7
> Why does an induction need a base case? [2]
>
> > [!mine]- Model answer
> > The inductive step only says that one case leads to the next. Without a first true case the chain never starts.
>
>
> ### Question 20-8
> Why does a decreasing natural number prove that a loop stops? [2]
>
> > [!mine]- Model answer
> > A natural number cannot fall below zero. If it drops by at least 1 each time, only a limited number of iterations is possible.
>
>
> ### Question 20-9
> Why may we assume that a recursive call gives the right answer? [2]
>
> > [!mine]- Model answer
> > The proof is by strong induction on input size. The call has a smaller input, so its correctness is the inductive hypothesis.
>
>
> ### Question 20-10
> Why must a loop invariant be strong enough? [2]
>
> > [!mine]- Model answer
> > At the end, the invariant and the false loop condition are all we know. If they do not imply the postcondition, the proof fails even if the program is right.
>
>
> ### Question 20-11
> True or false? Strong induction can prove statements that ordinary induction cannot. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** They are equivalent in power. Strong induction is often more convenient.
>
>
> ### Question 20-12
> True or false? A loop invariant must be true halfway through the loop body. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It must hold each time the condition is tested. It may be broken for a moment inside the body.
>
>
> ### Question 20-13
> True or false? A single counterexample disproves a statement about all integers. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** The claim says every case holds, and one does not.
>
>
> ### Question 20-14
> True or false? A function that always returns an empty list produces output that is in sorted order. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** It is sorted but is not a permutation of the input, so it is still not a correct sort.
>
>
> ### Question 20-15
> True or false? It is proved that the Collatz process always reaches 1. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It has been checked for very many starting values, but no proof is known.
>
>
> ### Question 20-16
> True or false? Every non-empty set of natural numbers has a smallest member. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** This is the well-ordering principle.
>
>
> ### Question 20-17
> True or false? A full binary tree with 8 leaves has 7 internal nodes. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** There is always one more leaf than internal nodes.
>
>
> ### Question 20-18
> What does this program print? An invariant will save you from tracing every step.
> ```python
> q, rem = 0, 47
> while rem >= 5:
>     rem = rem - 5
>     q = q + 1
> print(q * 100 + rem)
> ```
>  [3]
>
> > [!mine]- Worked answer
> > The invariant is 47 = q × 5 + rem.
> > The loop ends with rem less than 5, so q = 9 and rem = 2.
> > It prints 902.
> > **Answer: $902$**
>
>
> ### Question 20-19
> Use Euclid's algorithm to find the greatest common divisor of 227 and 31. [3]
>
> > [!mine]- Worked answer
> > (227, 31): 227 mod 31 = 10.
> > (31, 10): 31 mod 10 = 1.
> > (10, 1): 10 mod 1 = 0.
> > When b is 0, a = 1 is the greatest common divisor.
> > **Answer: $1$**
>
>
> ### Question 20-20
> The variant n strictly decreases, so this loop stops. What does it print?
> ```python
> n = 1331
> steps = 0
> while n > 0:
>     n = n // 3
>     steps += 1
> print(steps)
> ```
>  [2]
>
> > [!mine]- Worked answer
> > n takes the values 1331, 443, 147, 49, 16, 5, 1, 0.
> > That is 7 iterations.
> > It prints 7.
> > **Answer: $7$**
>
>
> ### Question 20-21
> Find $1 + 2 + 4 + 8 + \dots + 2^{14}$. [2]
>
> > [!mine]- Worked answer
> > The sum is $2^{n+1} - 1$.
> > $2^{15} - 1 = 32767$.
> > **Answer: $32{,}767$**
>
>
> ### Question 20-22
> Postage is made up from 3p and 13p stamps, as many as you like of each. Find the smallest n such that every amount of n pence or more can be made. (This n is where the base cases of a strong induction start.) [4]
>
> > [!mine]- Worked answer
> > If 3 amounts in a row can be made, every later amount can be made by adding 3p stamps.
> > 23p cannot be made.
> > 24p to 26p can all be made, which is 3 amounts in a row.
> > The smallest n is 24.
> > **Answer: $24$**
>
>
> ### Question 20-23
> Someone claims that $n^2 \le 7n + 7$ for every natural number n. Find the smallest n that is a counterexample. [3]
>
> > [!mine]- Worked answer
> > At n = 7: 49 and 56, so the claim holds.
> > At n = 8: 64 and 63, so it fails.
> > The smallest counterexample is n = 8.
> > **Answer: $8$**
>
>
> ### Question 20-24
> What does this program print?
> ```python
> def f(n):
>     if n == 0:
>         return 5
>     return 3 * f(n - 1) + 5
> print(f(5))
> ```
>  [3]
>
> > [!mine]- Worked answer
> > f(0) = 5.
> > f(1) = 3 × 5 + 5 = 20.
> > f(2) = 3 × 20 + 5 = 65.
> > f(3) = 3 × 65 + 5 = 200.
> > f(4) = 3 × 200 + 5 = 605.
> > f(5) = 3 × 605 + 5 = 1820.
> > **Answer: $1{,}820$**
>
>
> ### Question 20-25
> What does this program print? An invariant will save you from tracing every step.
> ```python
> a, b, total = 19, 12, 0
> while a > 0:
>     if a % 2 == 1:
>         total = total + b
>     a = a // 2
>     b = b * 2
> print(total)
> ```
>  [3]
>
> > [!mine]- Worked answer
> > The invariant is that total + a × b never changes.
> > It starts as 0 + 19 × 12 and the loop ends with a = 0.
> > So it prints 228.
> > **Answer: $228$**
>
>
> ### Question 20-26
> Use Euclid's algorithm to find the greatest common divisor of 199 and 37. [3]
>
> > [!mine]- Worked answer
> > (199, 37): 199 mod 37 = 14.
> > (37, 14): 37 mod 14 = 9.
> > (14, 9): 14 mod 9 = 5.
> > (9, 5): 9 mod 5 = 4.
> > (5, 4): 5 mod 4 = 1.
> > (4, 1): 4 mod 1 = 0.
> > When b is 0, a = 1 is the greatest common divisor.
> > **Answer: $1$**
>
>
> ### Question 20-27
> The value of n strictly decreases, so this loop stops. What does it print?
> ```python
> n = 57
> steps = 0
> while n > 0:
>     n = n - 7
>     steps += 1
> print(steps)
> ```
>  [2]
>
> > [!mine]- Worked answer
> > n falls by 7 each time and the loop stops when n is 0 or less.
> > 57 ÷ 7, rounded up, is 9.
> > It prints 9.
> > **Answer: $9$**
>
>
> ### Question 20-28
> Use a formula to find $1 + 2 + 3 + \dots + 176$. [2]
>
> > [!mine]- Worked answer
> > The sum is $n(n+1)/2$.
> > 176 × 177 ÷ 2 = 15576.
> > **Answer: $15{,}576$**
>
>
> ### Question 20-29
> Postage is made up from 7p and 11p stamps, as many as you like of each. Find the smallest n such that every amount of n pence or more can be made. (This n is where the base cases of a strong induction start.) [4]
>
> > [!mine]- Worked answer
> > If 7 amounts in a row can be made, every later amount can be made by adding 7p stamps.
> > 59p cannot be made.
> > 60p to 66p can all be made, which is 7 amounts in a row.
> > The smallest n is 60.
> > **Answer: $60$**
>
>
> ### Question 20-30
> Someone claims that $n^2 \le 4n + 4$ for every natural number n. Find the smallest n that is a counterexample. [3]
>
> > [!mine]- Worked answer
> > At n = 4: 16 and 20, so the claim holds.
> > At n = 5: 25 and 24, so it fails.
> > The smallest counterexample is n = 5.
> > **Answer: $5$**
>
>
> ### Question 20-31
> What does this program print?
> ```python
> def f(n):
>     if n == 0:
>         return 4
>     return 2 * f(n - 1) + 6
> print(f(7))
> ```
>  [3]
>
> > [!mine]- Worked answer
> > f(0) = 4.
> > f(1) = 2 × 4 + 6 = 14.
> > f(2) = 2 × 14 + 6 = 34.
> > f(3) = 2 × 34 + 6 = 74.
> > f(4) = 2 × 74 + 6 = 154.
> > f(5) = 2 × 154 + 6 = 314.
> > f(6) = 2 × 314 + 6 = 634.
> > f(7) = 2 × 634 + 6 = 1274.
> > **Answer: $1{,}274$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
