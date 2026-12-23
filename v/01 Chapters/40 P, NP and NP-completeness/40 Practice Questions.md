---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 40
page: "questions"
tags: ["oc/ch40", "oc/questions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 40"]]})
```

> [!tabs]
> [[40 Source Notes|Source]] [[40 Simple Notes|Simple]] [[40 Derivations|Proofs]] [[40 Flashcards|Flashcards]] **Questions** [[40 Exam Paper|Paper]] [[40 Definitions|Defs]] [[40 Equations|Eqns]] [[39 Practice Questions|◀ 39]] [[41 Practice Questions|41 ▶]]

# 40 · Practice Questions

> [!lede]
> 28 questions for chapter 40

> [!about]- How this page works
> 16 written questions (short answers, proofs, explain-why, true or false) and 12 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 40})
```

> [!list]- Show all 28 questions as one long list (for searching or printing)
> ### Question 40-1
> State what is meant by a problem being NP-complete. [2]
>
> > [!mine]- Mark scheme
> > - the problem is in NP ✓
> > - every problem in NP can be reduced to it in polynomial time ✓
>
>
> ### Question 40-2
> Describe the graph built when 3-SAT is reduced to independent set. [4]
>
> > [!mine]- Mark scheme
> > - one vertex for each literal in each clause ✓
> > - the three vertices of a clause are joined in a triangle ✓
> > - an edge joins every pair of opposite literals ✓
> > - the target size k is the number of clauses ✓
>
>
> ### Question 40-3
> Explain why the greedy edge-picking algorithm gives a vertex cover of at most twice the optimum size. [3]
>
> > [!mine]- Mark scheme
> > - the picked edges share no vertices, so they form a matching M ✓
> > - any cover needs at least one vertex from each edge of M, so the optimum is at least the size of M ✓
> > - the algorithm uses exactly two vertices for each edge of M ✓
>
>
> ### Question 40-4
> Compare P and NP. [3]
>
> > [!mine]- Mark scheme
> > - problems in P can be solved in polynomial time ✓
> > - problems in NP have yes answers that can be verified in polynomial time given a certificate ✓
> > - P is a subset of NP, and it is unknown whether they are equal ✓
>
>
> ### Question 40-5
> Why is every problem in P also in NP? [3]
>
> > [!mine]- Model answer
> > The verifier can ignore the certificate and solve the instance itself in polynomial time.
>
>
> ### Question 40-6
> Why does a reduction from SAT to B show that B is hard? [3]
>
> > [!mine]- Model answer
> > A fast algorithm for B could be combined with the reduction to solve SAT fast, so B is at least as hard as SAT.
>
>
> ### Question 40-7
> Why must a reduction be proved in both directions? [3]
>
> > [!mine]- Model answer
> > If only yes maps to yes, a no-instance might also map to a yes-instance, and the answer would be wrong.
>
>
> ### Question 40-8
> Why is trial division not a polynomial-time primality test? [2]
>
> > [!mine]- Model answer
> > The input length is the number of digits, and the number of divisions grows exponentially in that length.
>
>
> ### Question 40-9
> Why does the vertex cover proof not need to know the optimum? [2]
>
> > [!mine]- Model answer
> > It compares the answer with a matching, which is a lower bound on the optimum, so the ratio still holds.
>
>
> ### Question 40-10
> True or false? NP means non-polynomial. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It means nondeterministic polynomial. NP includes every problem in P.
>
>
> ### Question 40-11
> True or false? It has been proved that P is not equal to NP. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** The question is still open, although most researchers expect that they differ.
>
>
> ### Question 40-12
> True or false? Every NP-complete problem reduces to every other NP-complete problem. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Each is in NP, and each is NP-hard.
>
>
> ### Question 40-13
> True or false? An NP-hard problem must be in NP. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** The halting problem is NP-hard but is not in NP, because it is undecidable.
>
>
> ### Question 40-14
> True or false? If A reduces to B and B is in P, then A is in P. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Compute the reduction and then run the algorithm for B. Both take polynomial time.
>
>
> ### Question 40-15
> True or false? A small instance of an NP-complete problem can be solved exactly. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Hardness is about how the time grows, and small cases can be searched fully.
>
>
> ### Question 40-16
> True or false? Setting both ends of an uncovered edge aside always gives the smallest vertex cover. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It gives a cover at most twice the smallest.
>
>
> ### Question 40-17
> Take the formula $(x_1 \lor \lnot x_3 \lor x_4) \land (x_1 \lor x_2 \lor x_4) \land (\lnot x_1 \lor x_2 \lor x_4) \land (\lnot x_1 \lor x_2 \lor x_3)$ and the assignment $x_1 = 0$, $x_2 = 0$, $x_3 = 0$, $x_4 = 1$ (1 is true). How many of the clauses are satisfied? [2]
>
> > [!mine]- Worked answer
> > Clause 1 is true.
> > Clause 2 is true.
> > Clause 3 is true.
> > Clause 4 is true.
> > 4 of the 4 clauses are satisfied, so the certificate is accepted.
> > **Answer: $4$**
>
>
> ### Question 40-18
> How many of the 8 assignments to $x_1, x_2, x_3$ satisfy $(\lnot x_1 \lor x_3) \land (x_1 \lor x_2) \land (x_1 \lor x_3) \land (\lnot x_2 \lor x_3)$? [3]
>
> > [!mine]- Worked answer
> > Go through the 8 rows of the truth table and keep those that make every clause true.
> > Satisfying rows ($x_1x_2x_3$): 011, 101, 111.
> > There are 3.
> > **Answer: $3$**
>
>
> ### Question 40-19
> The formula $(\lnot x_1 \lor \lnot x_2 \lor x_3) \land (\lnot x_1 \lor \lnot x_2 \lor \lnot x_3) \land (\lnot x_1 \lor x_2 \lor x_3)$ is reduced to independent set: one triangle for each clause, plus an edge between every pair of opposite literals. How many edges does the graph have? [3]
>
> > [!mine]- Worked answer
> > Triangles: 3 × 3 = 9 edges.
> > Pairs of opposite literals in different clauses: 4.
> > Total: 9 + 4 = 13 edges.
> > **Answer: $13$**
>
>
> ### Question 40-20
> A graph has 22 vertices, and its largest independent set has 7 vertices. How many vertices are in its smallest vertex cover? [2]
>
> > [!mine]- Worked answer
> > The complement of an independent set is a vertex cover.
> > 22 - 7 = 15.
> > **Answer: $15$**
>
>
> ### Question 40-21
> The 2-approximation for vertex cover takes edges in this order: (3,4), (1,4), (3,5), (1,6), (2,4), (4,6), (2,3), (4,5). Whenever neither end of an edge is in the cover, it adds both. List the vertices of the cover in increasing order. [3]
>
> > [!mine]- Worked answer
> > Edges that add both ends: (3,4), (1,6).
> > All the other edges are already covered when they are reached.
> > Cover: 1, 3, 4, 6.
> > **Answer: $\texttt{1,\ 3,\ 4,\ 6}$**
>
>
> ### Question 40-22
> A program tests all subsets for a set of 20 items for subset sum, checking one billion (1000000000) per second. How many seconds does the full search take? [2]
>
> > [!mine]- Worked answer
> > Candidates: $2^{20}$ = 1048576.
> > Divide by the rate: 1048576 / 1000000000 = 0.001049 s.
> > **Answer: $0.001049\text{ s}$**
>
>
> ### Question 40-23
> Take the formula $(x_1 \lor \lnot x_2 \lor x_4) \land (\lnot x_1 \lor \lnot x_2 \lor x_4) \land (x_1 \lor x_3 \lor x_4) \land (x_1 \lor \lnot x_2 \lor \lnot x_4) \land (\lnot x_2 \lor \lnot x_3 \lor \lnot x_4) \land (x_2 \lor \lnot x_3 \lor \lnot x_4)$ and the assignment $x_1 = 0$, $x_2 = 0$, $x_3 = 0$, $x_4 = 1$ (1 is true). How many of the clauses are satisfied? [2]
>
> > [!mine]- Worked answer
> > Clause 1 is true.
> > Clause 2 is true.
> > Clause 3 is true.
> > Clause 4 is true.
> > Clause 5 is true.
> > Clause 6 is true.
> > 6 of the 6 clauses are satisfied, so the certificate is accepted.
> > **Answer: $6$**
>
>
> ### Question 40-24
> How many of the 8 assignments to $x_1, x_2, x_3$ satisfy $(\lnot x_1 \lor x_2) \land (\lnot x_2 \lor x_3) \land (x_2 \lor \lnot x_3) \land (\lnot x_2 \lor \lnot x_3)$? [3]
>
> > [!mine]- Worked answer
> > Go through the 8 rows of the truth table and keep those that make every clause true.
> > Satisfying rows ($x_1x_2x_3$): 000.
> > There are 1.
> > **Answer: $1$**
>
>
> ### Question 40-25
> The formula $(x_1 \lor \lnot x_2 \lor \lnot x_3) \land (\lnot x_1 \lor x_2 \lor x_3) \land (\lnot x_1 \lor x_2 \lor \lnot x_3)$ is reduced to independent set: one triangle for each clause, plus an edge between every pair of opposite literals. How many edges does the graph have? [3]
>
> > [!mine]- Worked answer
> > Triangles: 3 × 3 = 9 edges.
> > Pairs of opposite literals in different clauses: 6.
> > Total: 9 + 6 = 15 edges.
> > **Answer: $15$**
>
>
> ### Question 40-26
> A graph has 19 vertices, and its smallest vertex cover has 5 vertices. How many vertices are in its largest independent set? [2]
>
> > [!mine]- Worked answer
> > The complement of a vertex cover is an independent set.
> > 19 - 5 = 14.
> > **Answer: $14$**
>
>
> ### Question 40-27
> The 2-approximation for vertex cover takes edges in this order: (2,3), (1,3), (1,6), (5,7), (3,5), (7,8), (4,6), (2,4). Whenever neither end of an edge is in the cover, it adds both. List the vertices of the cover in increasing order. [3]
>
> > [!mine]- Worked answer
> > Edges that add both ends: (2,3), (1,6), (5,7).
> > All the other edges are already covered when they are reached.
> > Cover: 1, 2, 3, 5, 6, 7.
> > **Answer: $\texttt{1,\ 2,\ 3,\ 5,\ 6,\ 7}$**
>
>
> ### Question 40-28
> A program tests all subsets for a set of 36 items for subset sum, checking one hundred million per second. How many seconds does the full search take? [2]
>
> > [!mine]- Worked answer
> > Candidates: $2^{36}$ = 68719476736.
> > Divide by the rate: 68719476736 / 100000000 = 687.2 s.
> > **Answer: $687.2\text{ s}$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
