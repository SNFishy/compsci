---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 31
page: "questions"
tags: ["oc/ch31", "oc/questions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 31"]]})
```

> [!tabs]
> [[31 Source Notes|Source]] [[31 Simple Notes|Simple]] [[31 Derivations|Proofs]] [[31 Flashcards|Flashcards]] **Questions** [[31 Exam Paper|Paper]] [[31 Definitions|Defs]] [[31 Equations|Eqns]] [[30 Practice Questions|◀ 30]] [[32 Practice Questions|32 ▶]]

# 31 · Practice Questions

> [!lede]
> 30 questions for chapter 31

> [!about]- How this page works
> 16 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 31})
```

> [!list]- Show all 30 questions as one long list (for searching or printing)
> ### Question 31-1
> Compare memoisation and tabulation. [4]
>
> > [!mine]- Mark scheme
> > - Both store the answer to each subproblem so that it is solved once ✓
> > - Memoisation is top-down and uses recursion ✓
> > - Tabulation is bottom-up and fills a table in dependency order ✓
> > - Memoisation solves only the subproblems that are needed, while tabulation avoids recursion overhead and depth limits ✓
>
>
> ### Question 31-2
> State the recurrence for the 0/1 knapsack and explain its two options. [3]
>
> > [!mine]- Mark scheme
> > - K(i, c) is the maximum of K(i-1, c) and K(i-1, c-w) + v ✓
> > - The first option leaves item i out and keeps the full capacity ✓
> > - The second takes item i, gaining its value but reducing the capacity by its weight ✓
>
>
> ### Question 31-3
> Describe how the longest common subsequence itself can be found after its table has been filled. [3]
>
> > [!mine]- Mark scheme
> > - Start at the last entry of the table ✓
> > - If the two characters match, add the character and move diagonally ✓
> > - Otherwise move to the neighbour above or to the left that has the larger value, until an edge is reached ✓
>
>
> ### Question 31-4
> Explain why plain recursion for the stairs problem is slow. [2]
>
> > [!mine]- Mark scheme
> > - The same subproblems are solved many times ✓
> > - The number of calls grows exponentially with n ✓
>
>
> ### Question 31-5
> Why does memoisation turn the stairs problem from exponential into linear time? [3]
>
> > [!mine]- Model answer
> > There are only n + 1 different subproblems. Each is calculated once with constant work, and every later request is a table lookup.
>
>
> ### Question 31-6
> Why does the longest simple path not have optimal substructure? [2]
>
> > [!mine]- Model answer
> > The best paths for the two parts may share vertices, so joining them does not give a simple path.
>
>
> ### Question 31-7
> Why is the 0/1 knapsack algorithm not considered polynomial? [3]
>
> > [!mine]- Model answer
> > Its time depends on the value W, and W is written with only about log W bits. One more bit can double the time.
>
>
> ### Question 31-8
> Why is a table with an extra row and column used for the LCS? [2]
>
> > [!mine]- Model answer
> > The extra row and column stand for the empty prefix, which is the base case, so no special checks are needed.
>
>
> ### Question 31-9
> Why must a memoised function depend only on its parameters? [2]
>
> > [!mine]- Model answer
> > A stored answer is used again whenever the parameters match. If something else affects the result, the stored value can be wrong.
>
>
> ### Question 31-10
> True or false? Top-down and bottom-up versions of the same recurrence have the same asymptotic running time in the worst case. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Both solve each needed subproblem once with the same work.
>
>
> ### Question 31-11
> True or false? A common subsequence must be made of neighbouring characters. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** That would be a common substring. A subsequence may have gaps.
>
>
> ### Question 31-12
> True or false? Edit distance is symmetric: the distance from X to Y equals the distance from Y to X. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Each insertion one way is a deletion the other way, and substitutions can be reversed.
>
>
> ### Question 31-13
> True or false? Dynamic programming always gives a polynomial-time algorithm. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** There may be exponentially many subproblems, or the size may depend on a number's value, as in the knapsack.
>
>
> ### Question 31-14
> True or false? The longest common subsequence of two strings is always unique. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** ABD and ACD are both longest for ABCD and ACBD. Only the length is unique.
>
>
> ### Question 31-15
> True or false? Bellman-Ford can be seen as dynamic programming. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Its subproblems are the shortest paths with at most i edges.
>
>
> ### Question 31-16
> True or false? The answer to a memoised problem changes if the calls are made in another order. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Each subproblem has one correct value, whichever call calculates it first.
>
>
> ### Question 31-17
> What is the length of the longest common subsequence of `BCDBA` and `CDACBCB`? [4]
>
> > [!mine]- Worked answer
> > Fill the table row by row: diagonal plus 1 when the characters match, otherwise the larger of the cells above and to the left.
> > Row B: 0, 0, 0, 0, 1, 1, 1.
> > Row C: 1, 1, 1, 1, 1, 2, 2.
> > Row D: 1, 2, 2, 2, 2, 2, 2.
> > Row B: 1, 2, 2, 2, 3, 3, 3.
> > Row A: 1, 2, 3, 3, 3, 3, 3.
> > The last entry is 3 (one such subsequence is BCB).
> > **Answer: $3$**
>
>
> ### Question 31-18
> What is the edit distance between `rain` and `point`? Insertions, deletions and substitutions of one character each cost 1. [4]
>
> > [!mine]- Worked answer
> > The first row is 0, 1, 2, 3, 4, 5.
> > Row r: 1, 1, 2, 3, 4, 5.
> > Row a: 2, 2, 2, 3, 4, 5.
> > Row i: 3, 3, 3, 2, 3, 4.
> > Row n: 4, 4, 4, 3, 2, 3.
> > The last entry is 3.
> > **Answer: $3$**
>
>
> ### Question 31-19
> A bag can carry 8 kg. The items, given as (value, weight in kg), are (13, 2), (15, 2), (14, 4), (9, 3). Each can be taken whole at most once. What is the greatest total value? [4]
>
> > [!mine]- Worked answer
> > After item 1, the best values for capacities 0 to 8 are 0, 0, 13, 13, 13, 13, 13, 13, 13.
> > After item 2, the best values for capacities 0 to 8 are 0, 0, 15, 15, 28, 28, 28, 28, 28.
> > After item 3, the best values for capacities 0 to 8 are 0, 0, 15, 15, 28, 28, 29, 29, 42.
> > After item 4, the best values for capacities 0 to 8 are 0, 0, 15, 15, 28, 28, 29, 37, 42.
> > The greatest value is 42.
> > **Answer: $42$**
>
>
> ### Question 31-20
> In how many different ways can the amount 18 be made from coins of 1, 8, 9? There are plenty of each coin, and the order does not matter. [4]
>
> > [!mine]- Worked answer
> > With coins up to 1, the numbers of ways for 0 to 18 are 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1.
> > With coins up to 8, the numbers of ways for 0 to 18 are 1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 3, 3, 3.
> > With coins up to 9, the numbers of ways for 0 to 18 are 1, 1, 1, 1, 1, 1, 1, 1, 2, 3, 3, 3, 3, 3, 3, 3, 4, 5, 6.
> > There are 6 ways.
> > **Answer: $6$**
>
>
> ### Question 31-21
> A robot climbs 6 stairs. Each move goes up by 2 or 3 stairs. In how many different ways can it reach the top exactly? (The order of the moves matters.) [3]
>
> > [!mine]- Worked answer
> > W(n) = W(n-2) + W(n-3), with W(0) = 1 and W of a negative number equal to 0.
> > W(0) to W(6) are 1, 0, 1, 1, 1, 2, 2.
> > There are 2 ways.
> > **Answer: $2$**
>
>
> ### Question 31-22
> Numbers are chosen from the list `[20, 20, 5, 19, 17, 19, 5, 14]` so that no two chosen numbers are next to each other in the list. What is the largest possible sum? [3]
>
> > [!mine]- Worked answer
> > Let B(i) be the best sum from the first i numbers. Then B(i) = max(B(i-1), B(i-2) + number i).
> > B(0) to B(8) are 0, 20, 20, 25, 39, 42, 58, 58, 72.
> > The largest sum is 72.
> > **Answer: $72$**
>
>
> ### Question 31-23
> Requests are given as (start, finish) with a value: (2, 5) value 12, (7, 9) value 6, (16, 17) value 5, (14, 21) value 7. Chosen requests must not overlap, but one may start exactly when another ends. What is the largest total value? [4]
>
> > [!mine]- Worked answer
> > The requests are in order of finish time. Let p be the number of earlier requests that finish by the start of this one.
> > Request 1: p = 0, so B(1) = max(0, 12 + 0) = 12.
> > Request 2: p = 1, so B(2) = max(12, 6 + 12) = 18.
> > Request 3: p = 2, so B(3) = max(18, 5 + 18) = 23.
> > Request 4: p = 2, so B(4) = max(23, 7 + 18) = 25.
> > The largest value is 25.
> > **Answer: $25$**
>
>
> ### Question 31-24
> What is the length of the longest common subsequence of `AABCAA` and `DBABDB`? [4]
>
> > [!mine]- Worked answer
> > Fill the table row by row: diagonal plus 1 when the characters match, otherwise the larger of the cells above and to the left.
> > Row A: 0, 0, 1, 1, 1, 1.
> > Row A: 0, 0, 1, 1, 1, 1.
> > Row B: 0, 1, 1, 2, 2, 2.
> > Row C: 0, 1, 1, 2, 2, 2.
> > Row A: 0, 1, 2, 2, 2, 2.
> > Row A: 0, 1, 2, 2, 2, 2.
> > The last entry is 2 (one such subsequence is AB).
> > **Answer: $2$**
>
>
> ### Question 31-25
> What is the edit distance between `track` and `trace`? Insertions, deletions and substitutions of one character each cost 1. [4]
>
> > [!mine]- Worked answer
> > The first row is 0, 1, 2, 3, 4, 5.
> > Row t: 1, 0, 1, 2, 3, 4.
> > Row r: 2, 1, 0, 1, 2, 3.
> > Row a: 3, 2, 1, 0, 1, 2.
> > Row c: 4, 3, 2, 1, 0, 1.
> > Row k: 5, 4, 3, 2, 1, 1.
> > The last entry is 1.
> > **Answer: $1$**
>
>
> ### Question 31-26
> A bag can carry 7 kg. The items, given as (value, weight in kg), are (14, 3), (13, 1), (20, 4), (5, 6). Each can be taken whole at most once. What is the greatest total value? [4]
>
> > [!mine]- Worked answer
> > After item 1, the best values for capacities 0 to 7 are 0, 0, 0, 14, 14, 14, 14, 14.
> > After item 2, the best values for capacities 0 to 7 are 0, 13, 13, 14, 27, 27, 27, 27.
> > After item 3, the best values for capacities 0 to 7 are 0, 13, 13, 14, 27, 33, 33, 34.
> > After item 4, the best values for capacities 0 to 7 are 0, 13, 13, 14, 27, 33, 33, 34.
> > The greatest value is 34.
> > **Answer: $34$**
>
>
> ### Question 31-27
> There are plenty of coins of 1, 4, 8. What is the smallest number of coins that make 14? [4]
>
> > [!mine]- Worked answer
> > Let F(a) be the fewest coins for amount a, with F(0) = 0.
> > F(a) = 1 + the smallest of F(a - c) over the coins c.
> > F(0) to F(14) are 0, 1, 2, 3, 1, 2, 3, 4, 1, 2, 3, 4, 2, 3, 4.
> > The answer is 4.
> > **Answer: $4$**
>
>
> ### Question 31-28
> A robot climbs 10 stairs. Each move goes up by 1 or 3 stairs. In how many different ways can it reach the top exactly? (The order of the moves matters.) [3]
>
> > [!mine]- Worked answer
> > W(n) = W(n-1) + W(n-3), with W(0) = 1 and W of a negative number equal to 0.
> > W(0) to W(10) are 1, 1, 1, 2, 3, 4, 6, 9, 13, 19, 28.
> > There are 28 ways.
> > **Answer: $28$**
>
>
> ### Question 31-29
> Numbers are chosen from the list `[19, 14, 12, 17, 19, 11, 18]` so that no two chosen numbers are next to each other in the list. What is the largest possible sum? [3]
>
> > [!mine]- Worked answer
> > Let B(i) be the best sum from the first i numbers. Then B(i) = max(B(i-1), B(i-2) + number i).
> > B(0) to B(7) are 0, 19, 19, 31, 36, 50, 50, 68.
> > The largest sum is 68.
> > **Answer: $68$**
>
>
> ### Question 31-30
> Requests are given as (start, finish) with a value: (0, 2) value 9, (1, 7) value 10, (1, 8) value 1, (4, 9) value 2, (13, 14) value 1. Chosen requests must not overlap, but one may start exactly when another ends. What is the largest total value? [4]
>
> > [!mine]- Worked answer
> > The requests are in order of finish time. Let p be the number of earlier requests that finish by the start of this one.
> > Request 1: p = 0, so B(1) = max(0, 9 + 0) = 9.
> > Request 2: p = 0, so B(2) = max(9, 10 + 0) = 10.
> > Request 3: p = 0, so B(3) = max(10, 1 + 0) = 10.
> > Request 4: p = 1, so B(4) = max(10, 2 + 9) = 11.
> > Request 5: p = 4, so B(5) = max(11, 1 + 11) = 12.
> > The largest value is 12.
> > **Answer: $12$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
