---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 20
page: "flashcards"
tags: ["oc/ch20", "oc/flashcards"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 20"]]})
```

> [!tabs]
> [[20 Source Notes|Source]] [[20 Simple Notes|Simple]] [[20 Derivations|Proofs]] **Flashcards** [[20 Practice Questions|Questions]] [[20 Exam Paper|Paper]] [[20 Definitions|Defs]] [[20 Equations|Eqns]] [[19 Flashcards|◀ 19]] [[21 Flashcards|21 ▶]]

# 20 · Flashcards

> [!lede]
> 83 flashcards for chapter 20. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch20/definitions
Define: Direct proof::A proof that assumes the hypothesis and reasons step by step to the conclusion.
Define: Proof by contrapositive::A proof of "if P then Q" that shows "if not Q then not P".
Define: Proof by contradiction::A proof that assumes the claim is false and derives something impossible.
Define: Mathematical induction::A method that proves a statement for all natural numbers from a base case and an inductive step.
Define: Base case::The smallest case of an induction, which is proved directly.
Define: Inductive step::The part of an induction that shows if the statement holds for k then it holds for k + 1.
Define: Strong induction::Induction in which the step may assume the statement for all smaller cases.
Define: Structural induction::Induction on objects that are built up by rules, such as trees and lists.
Define: Loop invariant::A statement that is true each time the loop condition is about to be tested.
Define: Variant::A natural number expression that strictly decreases on each iteration, which proves that a loop stops.
Define: Partial correctness::The property that if an algorithm stops, its answer is right.
Define: Total correctness::Partial correctness together with a guarantee that the algorithm stops.
Define: Precondition::What must be true of the input before an algorithm runs.
Define: Postcondition::What the algorithm guarantees about its result when it finishes.

## Name the term
#flashcards/oc/ch20/terms
Which term means: A proof that assumes the hypothesis and reasons step by step to the conclusion.::Direct proof
Which term means: A proof of "if P then Q" that shows "if not Q then not P".::Proof by contrapositive
Which term means: A proof that assumes the claim is false and derives something impossible.::Proof by contradiction
Which term means: A method that proves a statement for all natural numbers from a base case and an inductive step.::Mathematical induction
Which term means: The smallest case of an induction, which is proved directly.::Base case
Which term means: The part of an induction that shows if the statement holds for k then it holds for k + 1.::Inductive step
Which term means: Induction in which the step may assume the statement for all smaller cases.::Strong induction
Which term means: Induction on objects that are built up by rules, such as trees and lists.::Structural induction
Which term means: A statement that is true each time the loop condition is about to be tested.::Loop invariant
Which term means: A natural number expression that strictly decreases on each iteration, which proves that a loop stops.::Variant
Which term means: The property that if an algorithm stops, its answer is right.::Partial correctness
Which term means: Partial correctness together with a guarantee that the algorithm stops.::Total correctness
Which term means: What must be true of the input before an algorithm runs.::Precondition
Which term means: What the algorithm guarantees about its result when it finishes.::Postcondition

## Equations
#flashcards/oc/ch20/equations
State the formula for: The principle of induction::$P(0) \land \forall k\, \big(P(k) \rightarrow P(k+1)\big) \implies \forall n\, P(n)$
In $P(0) \land \forall k\, \big(P(k) \rightarrow P(k+1)\big) \implies \forall n\, P(n)$, what does each symbol mean?::$P(n)$ = the statement about the natural number n
When do you use: The principle of induction?::Use for claims about every natural number. Start from another base value if needed.
State the formula for: Sum of the first n integers::$\sum_{i=1}^{n} i = \frac{n(n+1)}{2}$
In $\sum_{i=1}^{n} i = \frac{n(n+1)}{2}$, what does each symbol mean?::$n$ = the last integer in the sum
When do you use: Sum of the first n integers?::Use for counting the work of nested loops in which the inner loop grows by one each time.
State the formula for: Geometric sum::$\sum_{i=0}^{n} r^i = \frac{r^{n+1} - 1}{r - 1}$
In $\sum_{i=0}^{n} r^i = \frac{r^{n+1} - 1}{r - 1}$, what does each symbol mean?::$r$ = the common ratio (not equal to 1), $n$ = the largest power
When do you use: Geometric sum?::Use for recursion trees and for doubling. With r = 2 the sum is $2^{n+1} - 1$.
State the formula for: Using an invariant at the end of a loop::$\text{Inv} \land \neg \text{Cond} \implies \text{Post}$
In $\text{Inv} \land \neg \text{Cond} \implies \text{Post}$, what does each symbol mean?::$\text{Inv}$ = the loop invariant, $\text{Cond}$ = the loop condition, $\text{Post}$ = the postcondition
When do you use: Using an invariant at the end of a loop?::Use for the last part of a loop correctness proof.

## Key facts
#flashcards/oc/ch20/facts
What are the two parts of a proof by induction?::The base case and the inductive step.
What is the inductive hypothesis?::The assumption that the statement is true for k (or for all values up to k in strong induction).
When is strong induction the natural choice?::When a case depends on smaller cases that are not just the previous one, as in divide and conquer.
What three things do you prove about a loop invariant?::Initialisation, maintenance and termination.
How do you prove that a loop stops?::Find a natural number expression that strictly decreases on each iteration.
What is the difference between partial and total correctness?::Total correctness also proves that the algorithm stops.
Which two claims make up the correctness of a sort?::The output is in order, and it is a permutation of the input.
Which variant proves that Euclid's algorithm stops?::The value of b, because a mod b is less than b.
What kind of induction proves facts about binary trees?::Structural induction (or strong induction on the number of nodes).
How do you disprove a claim about all natural numbers?::Give one counterexample.

## Explain why
#flashcards/oc/ch20/why
Why is testing not the same as proving?::Tests check a limited number of inputs, while a program usually has far too many to try. A proof covers every input that meets the precondition.
Why does an induction need a base case?::The inductive step only says that one case leads to the next. Without a first true case the chain never starts.
Why does a decreasing natural number prove that a loop stops?::A natural number cannot fall below zero. If it drops by at least 1 each time, only a limited number of iterations is possible.
Why may we assume that a recursive call gives the right answer?::The proof is by strong induction on input size. The call has a smaller input, so its correctness is the inductive hypothesis.
Why must a loop invariant be strong enough?::At the end, the invariant and the false loop condition are all we know. If they do not imply the postcondition, the proof fails even if the program is right.

## True or false
#flashcards/oc/ch20/truefalse
True or false: Strong induction can prove statements that ordinary induction cannot.::False. They are equivalent in power. Strong induction is often more convenient.
True or false: A loop invariant must be true halfway through the loop body.::False. It must hold each time the condition is tested. It may be broken for a moment inside the body.
True or false: A single counterexample disproves a statement about all integers.::True. The claim says every case holds, and one does not.
True or false: A function that always returns an empty list produces output that is in sorted order.::True. It is sorted but is not a permutation of the input, so it is still not a correct sort.
True or false: It is proved that the Collatz process always reaches 1.::False. It has been checked for very many starting values, but no proof is known.
True or false: Every non-empty set of natural numbers has a smallest member.::True. This is the well-ordering principle.
True or false: A full binary tree with 8 leaves has 7 internal nodes.::True. There is always one more leaf than internal nodes.

## Quick questions
#flashcards/oc/ch20/mcq
Which is the correct inductive step for proving P(n) for all n from 1?::Assume P(k) for some k of at least 1 and prove P(k + 1) (The step must carry the truth from each case to the next.)
To prove "if n squared is odd then n is odd" by contrapositive, you assume that::n is even (The contrapositive is "if n is even then n squared is even".)
`total = 0` then `for i in range(n): total += a[i]`. Which is a suitable invariant at the start of the iteration with index i?::total is the sum of the first i items (At i = 0 it is 0, and when i reaches n it gives the full sum.)
Which variant proves that a standard binary search stops?::hi - lo + 1 (The number of items left gets smaller on every iteration.)
A proof shows that a loop's answer is right whenever the loop ends. What has been proved?::Partial correctness (Termination still has to be proved.)
Which claim is best suited to structural induction?::A binary tree of height h has at most $2^{h+1} - 1$ nodes (The claim is about all objects built by a recursive rule.)
A proof about Fibonacci numbers uses P(k) and P(k - 1) to get P(k + 1). What does it need?::Two base cases (The first step reaches back two places, so two starting facts are needed.)
What is wrong with "proving" a claim by checking it for n = 1 to 1000?::It says nothing about n = 1001 and beyond (A universal claim over an infinite domain needs an argument, not examples.)

## Cause and effect
#flashcards/oc/ch20/cause
What does this lead to: The base case is missing?::Nothing is proved, even if the inductive step is right
What does this lead to: A variant strictly decreases and is a natural number?::The loop stops
What does this lead to: A loop sets lo = mid when two items are left?::The variant may not decrease and the loop can run for ever
What does this lead to: An invariant does not imply the postcondition?::The proof fails and a stronger invariant is needed
What does this lead to: A step uses the two previous cases?::Two base cases are needed
What does this lead to: A sort drops repeated items?::The output is ordered but is not a permutation of the input

## Common mistakes
#flashcards/oc/ch20/mistakes
What is wrong with: "In the inductive step, assume P(k + 1) and show it is true."::Assume P(k) and derive P(k + 1). Assuming the goal proves nothing.
What is wrong with: "An invariant is any statement that is true at the end of the loop."::It must be true before the loop and after every iteration.
What is wrong with: "If the inductive step works, the base case does not matter."::"n = n + 1" passes the inductive step and is false for every n.
What is wrong with: "A program that passes many tests has been proved correct."::Tests cover only the inputs tried.
What is wrong with: "To prove P implies Q, it is enough to prove Q implies P."::That is the converse. Prove P implies Q or its contrapositive.

## Sequences
#flashcards/oc/ch20/order
Put in order: Writing a proof by induction::State P(n) and the values of n it covers → Prove the base case → Assume P(k) for an arbitrary k → Use the assumption to prove P(k + 1) → Conclude that P(n) is true for all n in the range
Put in order: Proving a loop correct::Write down the precondition and the postcondition → Choose a loop invariant → Show that it holds before the first iteration → Show that each iteration keeps it true → Show that a variant decreases, so the loop stops → Combine the invariant with the false condition to get the postcondition

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
