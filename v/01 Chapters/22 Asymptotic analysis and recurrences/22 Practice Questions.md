---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 22
page: "questions"
tags: ["oc/ch22", "oc/questions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 22"]]})
```

> [!tabs]
> [[22 Source Notes|Source]] [[22 Simple Notes|Simple]] [[22 Derivations|Proofs]] [[22 Flashcards|Flashcards]] **Questions** [[22 Exam Paper|Paper]] [[22 Definitions|Defs]] [[22 Equations|Eqns]] [[21 Practice Questions|◀ 21]] [[23 Practice Questions|23 ▶]]

# 22 · Practice Questions

> [!lede]
> 27 questions for chapter 22

> [!about]- How this page works
> 17 written questions (short answers, proofs, explain-why, true or false) and 10 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 22})
```

> [!list]- Show all 27 questions as one long list (for searching or printing)
> ### Question 22-1
> Prove from the definition that $4n + 7 = O(n)$. [2]
>
> > [!mine]- Mark scheme
> > - for $n \ge 1$, $7 \le 7n$ so $4n + 7 \le 11n$ ✓
> > - so the definition holds with c = 11 and $n_0 = 1$ (other valid constants accepted) ✓
>
>
> ### Question 22-2
> Describe how a recursion tree is used to solve a recurrence. [4]
>
> > [!mine]- Mark scheme
> > - draw one node for each call, labelled with its work outside the recursive calls ✓
> > - find the number of nodes and the problem size on level i ✓
> > - add up the work on each level ✓
> > - sum over all the levels, including the leaves ✓
>
>
> ### Question 22-3
> Compare the three cases of the master theorem in terms of where the work is done. [3]
>
> > [!mine]- Mark scheme
> > - in case 1 most of the work is at the leaves ✓
> > - in case 2 the work is about the same on every level ✓
> > - in case 3 most of the work is at the root ✓
>
>
> ### Question 22-4
> State the solution of $T(n) = 9T(n/3) + n^2$ and explain which case is used. [3]
>
> > [!mine]- Mark scheme
> > - the critical function is $n^{\log_3 9} = n^2$ ✓
> > - f(n) matches it, so case 2 applies ✓
> > - $T(n) = \Theta(n^2 \log n)$ ✓
>
>
> ### Question 22-5
> Explain why $n^2$ is not $O(n)$. [2]
>
> > [!mine]- Mark scheme
> > - suppose $n^2 \le cn$ for all $n \ge n_0$, then $n \le c$ ✓
> > - this fails for every n larger than c, so no constant works ✓
>
>
> ### Question 22-6
> Why is it wrong to say that Big-O means worst case? [2]
>
> > [!mine]- Model answer
> > Big-O is an upper bound on any function. The worst case, best case and average case are all functions of n, and each can be given an upper or lower bound.
>
>
> ### Question 22-7
> Why does the size of f(n) compared with $n^{\log_b a}$ decide the answer in the master theorem? [2]
>
> > [!mine]- Model answer
> > One is the work at the root and the other is the work at the leaves. If one is larger by a polynomial factor, the levels form a geometric series that it dominates.
>
>
> ### Question 22-8
> Why is it wrong to conclude T(n) = O(n) from T(n) being at most cn + n in a substitution proof? [2]
>
> > [!mine]- Model answer
> > The induction must prove the guessed form with the same constant c. The bound cn + n means that the constant grows at every step.
>
>
> ### Question 22-9
> Why do floors and ceilings usually not matter in divide and conquer recurrences? [2]
>
> > [!mine]- Model answer
> > They change the subproblem size by less than 1. Over all levels this affects the total by at most a constant factor.
>
>
> ### Question 22-10
> Why can two nested loops take less than quadratic time? [2]
>
> > [!mine]- Model answer
> > The number of inner iterations may shrink quickly as the outer loop runs. The cost is the sum of the inner counts, which may be n log n or even n.
>
>
> ### Question 22-11
> True or false? If f = O(g) then g = Omega(f). Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** The same constant works in the form 1/c.
>
>
> ### Question 22-12
> True or false? $2^{2n} = O(2^n)$. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** The ratio is $2^n$, which is unbounded.
>
>
> ### Question 22-13
> True or false? $2^{n+3} = O(2^n)$. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** It equals $8 \cdot 2^n$, a constant multiple.
>
>
> ### Question 22-14
> True or false? Every two functions f and g satisfy f = O(g) or g = O(f). Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Functions that swing between large and small may satisfy neither.
>
>
> ### Question 22-15
> True or false? $\log_2 n = \Theta(\log_{10} n)$. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** They differ by a constant factor.
>
>
> ### Question 22-16
> True or false? $T(n) = T(n/3) + T(2n/3) + n$ has solution $\Theta(n \log n)$. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Each full level costs n and there are $\Theta(\log n)$ levels.
>
>
> ### Question 22-17
> True or false? An $O(n \log n)$ algorithm is faster than an $O(n^2)$ algorithm for every n. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** The bounds say nothing about small n, and $O(n^2)$ might not even be tight.
>
>
> ### Question 22-18
> Find the critical exponent $\log_b a$ used in the master theorem for $T(n) = 30T(n/3) + f(n)$. Give 3 significant figures. [1]
>
> > [!mine]- Worked answer
> > $\log_{3} 30 = \ln 30 / \ln 3$.
> > The critical exponent is 3.096.
> > **Answer: $3.096$**
>
>
> ### Question 22-19
> $T(n) = 4T(n/2) + n^2$ for $n > 1$, and $T(1) = 2$. Find $T(8)$. [3]
>
> > [!mine]- Worked answer
> > T(1) = 2.
> > T(2) = 4 × 2 + 4 = 12.
> > T(4) = 4 × 12 + 16 = 64.
> > T(8) = 4 × 64 + 64 = 320.
> > **Answer: $320$**
>
>
> ### Question 22-20
> In the recursion tree of $T(n) = 4T(n/2) + n$ with $n = 8$, the root is level 0. What is the total work done on level 2, outside the recursive calls? [3]
>
> > [!mine]- Worked answer
> > Level 2 has $4^2 = 16$ nodes.
> > Each has size 8 ÷ 4 = 2 and does 2 work.
> > The total is 16 × 2 = 32.
> > **Answer: $32$**
>
>
> ### Question 22-21
> What does this program print?
> ```python
> count = 0
> for i in range(1, 13):
>     for j in range(i):
>         count += 1
> print(count)
> ```
>  [3]
>
> > [!mine]- Worked answer
> > The inner loop runs 1, 2, ..., 12 times.
> > The sum is 12 × 13 ÷ 2.
> > It prints 78.
> > **Answer: $78$**
>
>
> ### Question 22-22
> To show that $3n + 32 = O(n)$ with the constant $c = 5$, you need $3n + 32 \le 5n$ for all $n \ge n_0$. What is the smallest integer $n_0$ that works? [2]
>
> > [!mine]- Worked answer
> > Rearrange: $32 \le 2n$.
> > 32 ÷ 2 = 16, so round up if needed.
> > The smallest $n_0$ is 16.
> > **Answer: $16$**
>
>
> ### Question 22-23
> Find the critical exponent $\log_b a$ used in the master theorem for $T(n) = 24T(n/3) + f(n)$. Give 3 significant figures. [1]
>
> > [!mine]- Worked answer
> > $\log_{3} 24 = \ln 24 / \ln 3$.
> > The critical exponent is 2.893.
> > **Answer: $2.893$**
>
>
> ### Question 22-24
> $T(n) = 4T(n/3) + n$ for $n > 1$, and $T(1) = 4$. Find $T(27)$. [3]
>
> > [!mine]- Worked answer
> > T(1) = 4.
> > T(3) = 4 × 4 + 3 = 19.
> > T(9) = 4 × 19 + 9 = 85.
> > T(27) = 4 × 85 + 27 = 367.
> > **Answer: $367$**
>
>
> ### Question 22-25
> In the recursion tree of $T(n) = 5T(n/3) + n$ with $n = 27$, the root is level 0. What is the total work done on level 2, outside the recursive calls? [3]
>
> > [!mine]- Worked answer
> > Level 2 has $5^2 = 25$ nodes.
> > Each has size 27 ÷ 9 = 3 and does 3 work.
> > The total is 25 × 3 = 75.
> > **Answer: $75$**
>
>
> ### Question 22-26
> What does this program print?
> ```python
> count = 0
> for i in range(6):
>     for j in range(i, 6):
>         for k in range(12):
>             count += 1
> print(count)
> ```
>  [3]
>
> > [!mine]- Worked answer
> > The two outer loops give 6 + 5 + ... + 1 = 21 pairs.
> > Each pair adds 12.
> > It prints 252.
> > **Answer: $252$**
>
>
> ### Question 22-27
> To show that $6n^2 + 72n = O(n^2)$ with the constant $c = 11$, what is the smallest integer $n_0 \ge 1$ for which $6n^2 + 72n \le 11n^2$ for all $n \ge n_0$? [2]
>
> > [!mine]- Worked answer
> > Divide by n and rearrange: $72 \le 5n$.
> > 72 ÷ 5 = 14.4, so round up if needed.
> > The smallest $n_0$ is 15.
> > **Answer: $15$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
