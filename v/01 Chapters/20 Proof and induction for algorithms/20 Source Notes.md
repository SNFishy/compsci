---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 20
page: "source"
tags: ["oc/ch20", "oc/source"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 20"]]})
```

> [!tabs]
> **Source** [[20 Simple Notes|Simple]] [[20 Derivations|Proofs]] [[20 Flashcards|Flashcards]] [[20 Practice Questions|Questions]] [[20 Exam Paper|Paper]] [[20 Definitions|Defs]] [[20 Equations|Eqns]] [[19 Source Notes|◀ 19]] [[21 Source Notes|21 ▶]]

# 20 · Proof and induction for algorithms

> [!lede]
> The full notes for chapter 20, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 20 · Source Notes
> Written for this site from a typical UK first-year discrete mathematics and algorithms course; read alongside *Mathematics for Computer Science* (Lehman, Leighton, Meyer) and *Algorithms* (Erickson), with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 20, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 20})
```

## Contents
[[#20.1 Direct proof, contrapositive and contradiction|20.1]] · [[#20.2 Mathematical induction|20.2]] · [[#20.3 Strong and structural induction|20.3]] · [[#20.4 Loop invariants|20.4]] · [[#20.5 Proving that an algorithm stops|20.5]] · [[#20.6 Proving recursive algorithms correct|20.6]]

## 20.1 Direct proof, contrapositive and contradiction

> [!sec]- Read 20.1
> A **proof** is a chain of statements, each following from the ones before or from known facts, that ends in the claim. Testing can show that a program is wrong, but only a proof covers every input.
>
> A **direct proof** of "if $P$ then $Q$" assumes $P$ and works towards $Q$. For example, if $m$ and $n$ are odd then $mn$ is odd: write $m = 2a + 1$ and $n = 2b + 1$, so $mn = 2(2ab + a + b) + 1$.
>
> A **proof by contrapositive** proves "if not $Q$ then not $P$" instead, which is equivalent. To show "if $n^2$ is even then $n$ is even", prove "if $n$ is odd then $n^2$ is odd", which is the result above with $m = n$.
>
> A **proof by contradiction** assumes that the claim is false and derives something impossible.
>
> > [!example] $\sqrt{2}$ is irrational
> > Assume $\sqrt{2} = a/b$ in lowest terms.
> > Then $a^2 = 2b^2$, so $a^2$ is even and therefore $a$ is even. Write $a = 2c$.
> > Then $4c^2 = 2b^2$, so $b^2 = 2c^2$ and $b$ is even too.
> > Now 2 divides both $a$ and $b$, which contradicts "lowest terms". So the assumption was false.
>
> A **proof by cases** splits the possibilities into a list that covers everything and proves each one. An existence claim can be proved by giving an example (a constructive proof), while a claim about every value needs an argument about an arbitrary value. Common errors are assuming what you want to prove, and proving the converse by mistake.


## 20.2 Mathematical induction

> [!sec]- Read 20.2
> **Mathematical induction** proves a statement $P(n)$ for every natural number $n \ge n_0$ in two parts:
>
> 1. **Base case**: prove $P(n_0)$.
> 2. **Inductive step**: prove that for every $k \ge n_0$, if $P(k)$ is true then $P(k+1)$ is true. The assumption $P(k)$ is the inductive hypothesis.
>
> It is like a line of dominoes: the first falls, and each one knocks over the next. Both parts are needed. "$n = n + 1$" satisfies the inductive step, since adding 1 to both sides keeps it true, but it has no base case.
>
> > [!example] $1 + 2 + \dots + n = n(n+1)/2$ for all $n \ge 1$
> > Base case: for $n = 1$ the left side is 1 and the right side is $1 \times 2 / 2 = 1$.
> > Inductive step: assume $1 + \dots + k = k(k+1)/2$. Add $k + 1$ to both sides.
> > The right side becomes $k(k+1)/2 + (k+1) = (k+1)(k+2)/2$.
> > That is the formula with $n = k + 1$, so the result holds for all $n \ge 1$.
>
> Induction suits claims about loops and recursion because it copies their shape: the base case is the point where the program stops, and the step is one more iteration or call. The result above is the number of comparisons in the worst case of insertion sort with $n + 1$ items.
>
> A famous false proof says that all horses are the same colour. Its inductive step takes $k + 1$ horses, removes one, and then removes a different one, and claims that the two groups of $k$ overlap. For $k = 1$ they do not overlap, so the step fails from 1 to 2. The step must work for every $k$ from the base case onwards.


## 20.3 Strong and structural induction

> [!sec]- Read 20.3
> **Strong induction** lets the inductive step assume $P(n_0), P(n_0 + 1), \dots, P(k)$, not only $P(k)$. It proves the same things as ordinary induction but is easier when the problem of size $k + 1$ depends on much smaller ones, as in merge sort.
>
> > [!example] Every integer $n \ge 2$ is a product of primes
> > Assume the claim for every integer from 2 to $n - 1$, where $n \ge 2$.
> > If $n$ is prime, it is a product of one prime, and we are done. This covers $n = 2$.
> > Otherwise $n = ab$ with $2 \le a, b \le n - 1$.
> > By the hypothesis both $a$ and $b$ are products of primes, so $n$ is too.
>
> If the step uses $P(k)$ and $P(k-1)$, as with Fibonacci numbers, two base cases are needed.
>
> **Structural induction** is used for objects that are defined recursively, such as lists, trees and expressions. Prove the claim for each basic object, then show that each rule that builds a larger object keeps the claim true.
>
> For example, define a full binary tree as either a single leaf, or a root with two full binary trees as children. Claim: it has one more leaf than it has internal nodes. A single leaf has 1 leaf and 0 internal nodes, so the claim holds. If the left tree has $i_1$ internal nodes and $i_1 + 1$ leaves, and the right has $i_2$ and $i_2 + 1$, then the whole has $i_1 + i_2 + 1$ internal nodes and $i_1 + i_2 + 2$ leaves. The claim still holds. This fact explains why a knockout tournament with $n$ players has $n - 1$ matches.


## 20.4 Loop invariants

> [!sec]- Read 20.4
> An algorithm is **partially correct** if whenever it stops its answer is right. It is **totally correct** if it also always stops.
>
> A **loop invariant** is a statement about the variables that is true every time the loop condition is about to be tested. To use one, prove three things:
>
> 1. **Initialisation**: it is true before the first iteration.
> 2. **Maintenance**: if it is true before an iteration, it is true after it.
> 3. **Termination**: when the loop stops, the invariant together with the reason for stopping gives the result you want.
>
> The first two parts are an induction on the number of iterations.
>
> ```python
> def power(x, n):
>     result, base, e = 1, x, n
>     while e > 0:
>         assert result * base ** e == x ** n   # the invariant
>         if e % 2 == 1:
>             result *= base
>         base *= base
>         e //= 2
>     return result
>
> print(power(3, 13))   # 1594323
> ```
>
> > [!example] Proving that power is correct
> > Invariant: `result` × `base`$^e$ = $x^n$.
> > Initialisation: $1 \cdot x^n = x^n$.
> > Maintenance, $e$ even: $\text{base}^{e} = (\text{base}^2)^{e/2}$, so the product is unchanged.
> > Maintenance, $e$ odd: $\text{base}^{e} = \text{base} \cdot (\text{base}^2)^{(e-1)/2}$. One factor moves into `result`.
> > Termination: the loop ends with $e = 0$, so `result` $\cdot 1 = x^n$.
>
> Finding the invariant is the creative part. A good way is to ask what has been achieved after some number of iterations. It must be strong enough to give the result at the end, and weak enough to be true at the start.


## 20.5 Proving that an algorithm stops

> [!sec]- Read 20.5
> To prove termination, find a **variant** (or potential function): an expression whose value is a natural number and gets strictly smaller on every iteration or recursive call. A natural number cannot decrease for ever, so the loop must stop. This rests on the **well-ordering principle**: every non-empty set of natural numbers has a smallest member. The principle is equivalent to induction.
>
> In `power` the variant is $e$, because $\lfloor e/2 \rfloor < e$ whenever $e > 0$. In binary search it is `hi - lo + 1`, the number of items left. If the code sets `lo = mid` instead of `lo = mid + 1`, this number can stay the same when two items are left, and the loop never ends. The failed proof points straight at the bug.
>
> ```python
> def gcd(a, b):
>     while b != 0:          # variant: b
>         a, b = b, a % b    # invariant: gcd(a, b) never changes
>     return a
>
> print(gcd(252, 105))   # 21
> ```
>
> Here $0 \le a \bmod b < b$, so $b$ strictly decreases. The invariant holds because $a \bmod b = a - qb$, so any number that divides $a$ and $b$ also divides $b$ and $a \bmod b$, and the other way round. When $b = 0$, $\gcd(a, 0) = a$ is the answer. Euclid's algorithm is therefore totally correct.
>
> Not every loop has a known variant. For the **Collatz process** (halve an even number, replace an odd $n$ by $3n + 1$), nobody has proved that every positive start reaches 1. And because the halting problem is undecidable, no automatic method can decide termination for all programs.


## 20.6 Proving recursive algorithms correct

> [!sec]- Read 20.6
> To prove a recursive algorithm correct, use strong induction on the size of the input. Check the base cases, then assume that every recursive call returns the right answer (allowed because its input is smaller) and show that the way the answers are combined is right.
>
> ```python
> def merge(xs, ys):
>     if not xs: return ys
>     if not ys: return xs
>     if xs[0] <= ys[0]:
>         return [xs[0]] + merge(xs[1:], ys)
>     return [ys[0]] + merge(xs, ys[1:])
>
> def msort(a):
>     if len(a) <= 1: return a
>     m = len(a) // 2
>     return merge(msort(a[:m]), msort(a[m:]))
>
> print(msort([5, 2, 8, 2]))   # [2, 2, 5, 8]
> ```
>
> **Correctness of merge.** Claim: if `xs` and `ys` are sorted, `merge(xs, ys)` is a sorted list with exactly the items of both. Use induction on the total length. If one list is empty, the other is the answer. Otherwise the smaller front item, say `xs[0]`, is no larger than anything in either list, because both are sorted. By the hypothesis the recursive call returns the remaining items in sorted order, and putting `xs[0]` first keeps the list sorted.
>
> **Correctness of msort.** Lists of length 0 or 1 are already sorted. For length $n \ge 2$, both halves are shorter than $n$, since $1 \le \lfloor n/2 \rfloor < n$. By the hypothesis both calls return sorted versions of the halves, and `merge` combines them correctly.
>
> Notice that a sorting proof has two claims: the output is in order, and it is a **permutation** of the input. A function that returns `[]` satisfies the first but not the second. A good **specification** states both, together with the **precondition** (what the input must satisfy) and the **postcondition** (what the output guarantees).

## Key Terms

[[20 Definitions#Direct proof|direct proof]], [[20 Definitions#Proof by contrapositive|proof by contrapositive]], [[20 Definitions#Proof by contradiction|proof by contradiction]], [[20 Definitions#Mathematical induction|mathematical induction]], [[20 Definitions#Base case|base case]], [[20 Definitions#Inductive step|inductive step]], [[20 Definitions#Strong induction|strong induction]], [[20 Definitions#Structural induction|structural induction]], [[20 Definitions#Loop invariant|loop invariant]], [[20 Definitions#Variant|variant]], [[20 Definitions#Partial correctness|partial correctness]], [[20 Definitions#Total correctness|total correctness]], [[20 Definitions#Precondition|precondition]], [[20 Definitions#Postcondition|postcondition]]

## Summary

How to be certain that a statement is true for every case, and that a program is correct for every input.

---
Worked problems are in [[20 Practice Questions]] and the chapter paper is [[20 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 20})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 20, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
