---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 22
page: "flashcards"
tags: ["oc/ch22", "oc/flashcards"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 22"]]})
```

> [!tabs]
> [[22 Source Notes|Source]] [[22 Simple Notes|Simple]] [[22 Derivations|Proofs]] **Flashcards** [[22 Practice Questions|Questions]] [[22 Exam Paper|Paper]] [[22 Definitions|Defs]] [[22 Equations|Eqns]] [[21 Flashcards|◀ 21]] [[23 Flashcards|23 ▶]]

# 22 · Flashcards

> [!lede]
> 85 flashcards for chapter 22. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch22/definitions
Define: Big-O::An asymptotic upper bound: f is at most a constant times g for all large enough n.
Define: Big-Omega::An asymptotic lower bound: f is at least a constant times g for all large enough n.
Define: Big-Theta::A tight bound: f is both Big-O and Big-Omega of g.
Define: Little-o::A strict upper bound: the ratio f(n)/g(n) tends to 0.
Define: Witness::A pair of constants c and n0 that shows an asymptotic bound holds.
Define: Worst-case cost::The largest cost of an algorithm over all inputs of size n.
Define: Harmonic sum::The sum of 1/i for i from 1 to n, which grows like the natural log of n.
Define: Recurrence::An equation that defines a function using its values on smaller inputs.
Define: Recursion tree::A tree with one node for each recursive call, labelled with the work done in that call alone.
Define: Master theorem::A result that solves recurrences of the form T(n) = aT(n/b) + f(n) by comparing f(n) with the number of leaves.
Define: Critical exponent::The value of log base b of a, which gives the growth in the number of leaves.
Define: Regularity condition::The requirement in case 3 of the master theorem that the work shrinks by a constant factor from each level to the next.
Define: Substitution method::Proving a guessed solution of a recurrence by induction.

## Name the term
#flashcards/oc/ch22/terms
Which term means: An asymptotic upper bound: f is at most a constant times g for all large enough n.::Big-O
Which term means: An asymptotic lower bound: f is at least a constant times g for all large enough n.::Big-Omega
Which term means: A tight bound: f is both Big-O and Big-Omega of g.::Big-Theta
Which term means: A strict upper bound: the ratio f(n)/g(n) tends to 0.::Little-o
Which term means: A pair of constants c and n0 that shows an asymptotic bound holds.::Witness
Which term means: The largest cost of an algorithm over all inputs of size n.::Worst-case cost
Which term means: The sum of 1/i for i from 1 to n, which grows like the natural log of n.::Harmonic sum
Which term means: An equation that defines a function using its values on smaller inputs.::Recurrence
Which term means: A tree with one node for each recursive call, labelled with the work done in that call alone.::Recursion tree
Which term means: A result that solves recurrences of the form T(n) = aT(n/b) + f(n) by comparing f(n) with the number of leaves.::Master theorem
Which term means: The value of log base b of a, which gives the growth in the number of leaves.::Critical exponent
Which term means: The requirement in case 3 of the master theorem that the work shrinks by a constant factor from each level to the next.::Regularity condition
Which term means: Proving a guessed solution of a recurrence by induction.::Substitution method

## Equations
#flashcards/oc/ch22/equations
State the formula for: Definition of Big-O::$f = O(g) \iff \exists c > 0\ \exists n_0\ \forall n \ge n_0 : f(n) \le c\,g(n)$
In $f = O(g) \iff \exists c > 0\ \exists n_0\ \forall n \ge n_0 : f(n) \le c\,g(n)$, what does each symbol mean?::$f$ = the function being bounded, $g$ = the simpler comparison function, $c$ = a constant multiplier, $n_0$ = the point from which the bound holds
When do you use: Definition of Big-O?::Use when proving or disproving an upper bound.
State the formula for: Master theorem, critical function::$T(n) = a\,T(n/b) + f(n), \qquad \text{compare } f(n) \text{ with } n^{\log_b a}$
In $T(n) = a\,T(n/b) + f(n), \qquad \text{compare } f(n) \text{ with } n^{\log_b a}$, what does each symbol mean?::$a$ = number of recursive calls, $b$ = factor by which the size shrinks, $f(n)$ = work outside the recursive calls
When do you use: Master theorem, critical function?::Use when all subproblems have the same size n/b.
State the formula for: Master theorem for a polynomial f::$f(n) = n^c: \quad T(n) = \begin{cases} \Theta(n^{\log_b a}) & c < \log_b a \\ \Theta(n^c \log n) & c = \log_b a \\ \Theta(n^c) & c > \log_b a \end{cases}$
In $f(n) = n^c: \quad T(n) = \begin{cases} \Theta(n^{\log_b a}) & c < \log_b a \\ \Theta(n^c \log n) & c = \log_b a \\ \Theta(n^c) & c > \log_b a \end{cases}$, what does each symbol mean?::$c$ = exponent of the work outside the calls, $\log_b a$ = critical exponent
When do you use: Master theorem for a polynomial f?::Use for most exam recurrences.
State the formula for: Total work in a recursion tree::$T(n) = \sum_{i=0}^{\log_b n - 1} a^i f\!\left(\frac{n}{b^i}\right) + \Theta\!\left(n^{\log_b a}\right)$
In $T(n) = \sum_{i=0}^{\log_b n - 1} a^i f\!\left(\frac{n}{b^i}\right) + \Theta\!\left(n^{\log_b a}\right)$, what does each symbol mean?::$a^i$ = number of nodes on level i, $n/b^i$ = size of each problem on level i
When do you use: Total work in a recursion tree?::Use when the master theorem does not apply or when you need to show the reason.
State the formula for: Harmonic sum::$\sum_{i=1}^{n} \frac{1}{i} = \ln n + O(1)$
In $\sum_{i=1}^{n} \frac{1}{i} = \ln n + O(1)$, what does each symbol mean?::$n$ = the number of terms
When do you use: Harmonic sum?::Use for loops whose inner loop runs n/i times.

## Key facts
#flashcards/oc/ch22/facts
What two constants does a proof of f = O(g) need?::A multiplier c > 0 and a threshold $n_0$.
What is the difference between O and Theta?::O is only an upper bound. Theta is an upper and a lower bound.
If f(n)/g(n) tends to 0, how are they related?::$f = o(g)$: f grows strictly more slowly.
Why is no base written in $O(\log n)$?::Changing the base only multiplies the log by a constant.
What is $\Theta$ of $\log(n!)$?::$\Theta(n \log n)$
What is the sum 1 + 2 + 4 + ... + n, for n a power of 2?::$2n - 1$, which is $\Theta(n)$.
How many leaves does the tree of T(n) = aT(n/b) + f(n) have?::$n^{\log_b a}$
What is the solution of T(n) = 2T(n/2) + n?::$\Theta(n \log n)$
What is the solution of T(n) = T(n - 1) + n?::$\Theta(n^2)$
What is the solution of T(n) = 4T(n/2) + n?::$\Theta(n^2)$, because $n^{\log_2 4} = n^2$ dominates n.
When does case 3 of the master theorem need an extra check?::Always: the regularity condition $a f(n/b) \le k f(n)$ with k < 1. It holds for polynomials.

## Explain why
#flashcards/oc/ch22/why
Why is it wrong to say that Big-O means worst case?::Big-O is an upper bound on any function. The worst case, best case and average case are all functions of n, and each can be given an upper or lower bound.
Why does the size of f(n) compared with $n^{\log_b a}$ decide the answer in the master theorem?::One is the work at the root and the other is the work at the leaves. If one is larger by a polynomial factor, the levels form a geometric series that it dominates.
Why is it wrong to conclude T(n) = O(n) from T(n) being at most cn + n in a substitution proof?::The induction must prove the guessed form with the same constant c. The bound cn + n means that the constant grows at every step.
Why do floors and ceilings usually not matter in divide and conquer recurrences?::They change the subproblem size by less than 1. Over all levels this affects the total by at most a constant factor.
Why can two nested loops take less than quadratic time?::The number of inner iterations may shrink quickly as the outer loop runs. The cost is the sum of the inner counts, which may be n log n or even n.

## True or false
#flashcards/oc/ch22/truefalse
True or false: If f = O(g) then g = Omega(f).::True. The same constant works in the form 1/c.
True or false: $2^{2n} = O(2^n)$.::False. The ratio is $2^n$, which is unbounded.
True or false: $2^{n+3} = O(2^n)$.::True. It equals $8 \cdot 2^n$, a constant multiple.
True or false: Every two functions f and g satisfy f = O(g) or g = O(f).::False. Functions that swing between large and small may satisfy neither.
True or false: $\log_2 n = \Theta(\log_{10} n)$.::True. They differ by a constant factor.
True or false: $T(n) = T(n/3) + T(2n/3) + n$ has solution $\Theta(n \log n)$.::True. Each full level costs n and there are $\Theta(\log n)$ levels.
True or false: An $O(n \log n)$ algorithm is faster than an $O(n^2)$ algorithm for every n.::False. The bounds say nothing about small n, and $O(n^2)$ might not even be tight.

## Quick questions
#flashcards/oc/ch22/mcq
Which statement is true?::$5n = O(n^2)$ (An upper bound need not be tight.)
What is the solution of $T(n) = 8T(n/2) + n^2$?::$\Theta(n^3)$ ($n^{\log_2 8} = n^3$ is polynomially larger than $n^2$, so case 1 applies.)
Which grows fastest?::$1.1^n$ (Any exponential with base above 1 beats every polynomial in the end.)
An inner loop runs i times for i = 1, 2, 4, ..., n (n a power of 2). What is the total cost?::$\Theta(n)$ (The geometric sum is $2n - 1$.)
What is the solution of $T(n) = 2T(n-1) + 1$?::$\Theta(2^n)$ (The number of calls doubles at each of n levels.)
Which recurrence cannot be solved by the standard three-case master theorem?::$T(n) = 2T(n/2) + n \log n$ ($n \log n$ is larger than n, but not by a factor $n^{\varepsilon}$.)
An algorithm's worst case is $\Theta(n^2)$. What follows about its running time on every input of size n?::It is $O(n^2)$ (Other inputs may be much faster, so only the upper bound holds for all inputs.)
What is $\sum_{i=1}^{n} n/i$?::$\Theta(n \log n)$ (Take n outside, which leaves the harmonic sum.)

## Cause and effect
#flashcards/oc/ch22/cause
What does this lead to: The work per level of a recursion tree falls by a constant factor?::The root dominates and T(n) is $\Theta(f(n))$
What does this lead to: The work per level grows by a constant factor?::The leaves dominate
What does this lead to: Every level of the tree does the same work?::The total is that work times the number of levels
What does this lead to: A recursive call reduces n by 1 instead of halving it?::The depth is linear instead of logarithmic
What does this lead to: One of four half-size products is avoided?::The exponent drops from 2 to about 1.585
What does this lead to: A recurrence fits no case of the master theorem?::Use a recursion tree or substitution instead

## Common mistakes
#flashcards/oc/ch22/mistakes
What is wrong with: "$O(n^2)$ means that the algorithm takes about $n^2$ steps."::It means at most a constant times $n^2$ for large n. It may take far fewer.
What is wrong with: "$T(n) = T(n-1) + n$ is solved by the master theorem."::The theorem needs subproblems of size n/b. Unroll this one to get $\Theta(n^2)$.
What is wrong with: "$4^{\log_2 n}$ is exponential in n."::It equals $n^2$.
What is wrong with: "$T(n) = 2T(n/2) + n \log n$ is $\Theta(n \log n)$ by case 3."::$n \log n$ is not polynomially larger than n. The tree gives $\Theta(n \log^2 n)$.
What is wrong with: "In a substitution proof, ending with $cn + n$ shows that T(n) = O(n)."::The proof must end with at most $cn$ for the same c.

## Sequences
#flashcards/oc/ch22/order
Put in order: Using the master theorem::Write the recurrence as aT(n/b) + f(n) and read off a, b and f → Calculate the critical exponent, log base b of a → Compare f(n) with n to that power → Choose the case, and check regularity if it is case 3 → State the Theta result
Put in order: Proof by substitution::Guess the form of the solution → Assume the bound for all smaller inputs → Substitute the bound into the recurrence → Show that the result is at most the guess, with the same constant → Choose the constant so that the base case holds

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
