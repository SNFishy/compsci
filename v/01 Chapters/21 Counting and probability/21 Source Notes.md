---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 21
page: "source"
tags: ["oc/ch21", "oc/source"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 21"]]})
```

> [!tabs]
> **Source** [[21 Simple Notes|Simple]] [[21 Derivations|Proofs]] [[21 Flashcards|Flashcards]] [[21 Practice Questions|Questions]] [[21 Exam Paper|Paper]] [[21 Definitions|Defs]] [[21 Equations|Eqns]] [[20 Source Notes|◀ 20]] [[22 Source Notes|22 ▶]]

# 21 · Counting and probability

> [!lede]
> The full notes for chapter 21, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 21 · Source Notes
> Written for this site from a typical UK first-year discrete mathematics course; read alongside *Mathematics for Computer Science* (Lehman, Leighton, Meyer) and *Foundations of Computer Science* (Aho, Ullman), with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 21, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 21})
```

## Contents
[[#21.1 The basic counting rules|21.1]] · [[#21.2 Permutations and combinations|21.2]] · [[#21.3 The pigeonhole principle|21.3]] · [[#21.4 Probability and conditional probability|21.4]] · [[#21.5 Random variables and expectation|21.5]] · [[#21.6 Probability in algorithms|21.6]]

## 21.1 The basic counting rules

> [!sec]- Read 21.1
> The **product rule** says that if a choice is made in stages, with $a$ options for the first and $b$ for the second whatever was chosen first, there are $a \times b$ results. The **sum rule** says that if the options split into groups that do not overlap, the total is the sum of the group sizes.
>
> So there are $2^n$ bit strings of length $n$, and $26^3 \times 10^2$ codes with three letters followed by two digits.
>
> **Inclusion-exclusion** corrects for overlap: $\lvert A \cup B \rvert = \lvert A \rvert + \lvert B \rvert - \lvert A \cap B \rvert$. For three sets, add the singles, subtract the pairs, and add back the triple. It is often easier to count the **complement**: all the results minus the ones you do not want.
>
> > [!example] Counting 8-character passwords
> > Passwords use lower-case letters and digits, 36 symbols, and must contain at least one digit.
> > All strings: $36^8 = 2{,}821{,}109{,}907{,}456$.
> > Strings with no digit: $26^8 = 208{,}827{,}064{,}576$.
> > At least one digit: $36^8 - 26^8 = 2{,}612{,}282{,}842{,}880$.
>
> ```python
> from itertools import product
> symbols = "ab01"
> words = ["".join(w) for w in product(symbols, repeat=3)]
> with_digit = [w for w in words if any(c in "01" for c in w)]
> print(len(words), len(with_digit), 4**3 - 2**3)   # 64 56 56
> ```
>
> A brute-force check on a small case, like this one, is a very good way to test a counting argument before you trust it on a large one.


## 21.2 Permutations and combinations

> [!sec]- Read 21.2
> A **permutation** is an arrangement in which order matters. A **combination** is a selection in which it does not. Before counting, ask two questions: does order matter, and can an item be used more than once?
>
> | Choose $k$ from $n$ | Order matters | Order does not matter |
> |---|---|---|
> | No repeats | $\dfrac{n!}{(n-k)!}$ | $\dbinom{n}{k} = \dfrac{n!}{k!(n-k)!}$ |
> | Repeats allowed | $n^k$ | $\dbinom{n+k-1}{k}$ |
>
> The combination formula follows from the ordered one: each selection of $k$ items has been counted $k!$ times, once for each order, so divide by $k!$. The last entry is explained by **stars and bars**: write $k$ stars for the items and $n - 1$ bars to separate the types, and choose which of the $n + k - 1$ positions hold stars.
>
> > [!example] Arranging the letters of LEVEL
> > There are 5 letters, with L twice and E twice.
> > If all were different there would be $5! = 120$ orders.
> > Swapping the two Ls, or the two Es, changes nothing, so divide by $2! \times 2!$.
> > $120 / 4 = 30$ arrangements.
>
> The numbers $\binom{n}{k}$ are the **binomial coefficients**, because $(x + y)^n = \sum_{k} \binom{n}{k} x^k y^{n-k}$. Setting $x = y = 1$ gives $\sum_k \binom{n}{k} = 2^n$: counting subsets by size gives all subsets. Pascal's rule, $\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k}$, comes from asking whether one particular item is chosen. It gives a way to compute the numbers with additions only.
>
> These counts explain why brute force fails. Trying every order of 20 cities means $20!$, about $2.4 \times 10^{18}$, cases.


## 21.3 The pigeonhole principle

> [!sec]- Read 21.3
> The **pigeonhole principle** says that if more than $n$ items are put into $n$ boxes, some box holds at least two. In general, $m$ items in $n$ boxes force some box to hold at least $\lceil m/n \rceil$ items. If every box held fewer, there would be fewer than $m$ items altogether.
>
> The skill is in choosing the boxes:
>
> - Among 367 people two share a birthday (366 possible days).
> - In any list of $n + 1$ integers, two have the same remainder on division by $n$, so their difference is a multiple of $n$.
> - A hash table with 100 slots and 350 keys has a slot with at least 4 keys, whatever the hash function.
> - A finite state machine with $n$ states must repeat a state while reading $n$ symbols, since it visits $n + 1$ states in all. This idea is the basis of the pumping lemma in chapter 41.
>
> > [!example] Two people with the same number of friends
> > In a group of $n \ge 2$ people, friendship goes both ways. Show that two people have the same number of friends in the group.
> > Each person has between 0 and $n - 1$ friends, which is $n$ possible values.
> > But 0 and $n - 1$ cannot both occur: someone who is friends with everybody would be a friend of the person with none.
> > So at most $n - 1$ values occur among $n$ people, and two people share a value.
>
> The principle proves that something exists without finding it. It shows that every compression program has a file it cannot shrink, but it does not tell you which.


## 21.4 Probability and conditional probability

> [!sec]- Read 21.4
> A **sample space** $S$ is the set of all possible outcomes, each with a probability, and the probabilities add to 1. An **event** is a subset of $S$, and its probability is the sum over its outcomes. When all outcomes are equally likely, $\Pr(A) = \lvert A \rvert / \lvert S \rvert$, so probability turns into counting.
>
> The **conditional probability** of $A$ given $B$ is
> $$ \Pr(A \mid B) = \frac{\Pr(A \cap B)}{\Pr(B)}, \qquad \Pr(B) > 0. $$
>
> Events are **independent** if $\Pr(A \cap B) = \Pr(A)\Pr(B)$, which means that knowing one does not change the chance of the other. This is not the same as disjoint: two disjoint events that both have positive probability are never independent.
>
> **Bayes' theorem** reverses a conditional probability:
> $$ \Pr(A \mid B) = \frac{\Pr(B \mid A)\Pr(A)}{\Pr(B)}. $$
>
> > [!example] How good is a spam alarm?
> > 1% of messages are malicious. A filter flags 95% of malicious messages and 2% of safe ones. A message is flagged. How likely is it to be malicious?
> > $\Pr(\text{flag}) = 0.01 \times 0.95 + 0.99 \times 0.02 = 0.0095 + 0.0198 = 0.0293$.
> > $\Pr(\text{malicious} \mid \text{flag}) = 0.0095 / 0.0293 \approx 0.324$.
> > Two out of three alarms are false, because safe messages are so much more common.
>
> Ignoring how rare the event is to begin with is called the base rate fallacy, and it is a real problem for intrusion detection systems.


## 21.5 Random variables and expectation

> [!sec]- Read 21.5
> A **random variable** $X$ gives a number to each outcome. Its **expected value** is the average weighted by probability, $E[X] = \sum_x x \Pr(X = x)$. Two standard results:
>
> | Situation | Expected value |
> |---|---|
> | Number of successes in $n$ trials, each with chance $p$ (binomial) | $np$ |
> | Number of independent trials up to and including the first success (geometric) | $1/p$ |
>
> The most useful fact is **linearity of expectation**: $E[X + Y] = E[X] + E[Y]$ always, even when $X$ and $Y$ are not independent. It works well with **indicator variables**, which are 1 if an event happens and 0 if not, so that $E[I_A] = \Pr(A)$.
>
> > [!example] Expected number of inversions in a random list
> > An inversion is a pair of positions $i < j$ with $a_i > a_j$. The list is a random order of $n$ different items.
> > Let $I_{ij}$ be 1 if positions $i$ and $j$ form an inversion. By symmetry $\Pr(I_{ij} = 1) = 1/2$.
> > There are $\binom{n}{2}$ pairs, so the expected number of inversions is $\frac{1}{2}\binom{n}{2} = \frac{n(n-1)}{4}$.
> > Insertion sort shifts an item once for each inversion, so its average number of shifts is $n(n-1)/4$, which is $\Theta(n^2)$.
>
> The indicators here are not independent, and linearity does not care.
>
> The **variance** measures spread: $\text{Var}(X) = E[X^2] - E[X]^2$. For independent variables, variances add. A binomial variable has variance $np(1-p)$.


## 21.6 Probability in algorithms

> [!sec]- Read 21.6
> **The birthday problem.** Put $k$ keys into $m$ equally likely slots at random. The chance of no collision is
> $$ \prod_{i=0}^{k-1}\left(1 - \frac{i}{m}\right) \approx e^{-k(k-1)/(2m)}. $$
>
> A collision becomes more likely than not when $k$ is about $1.18\sqrt{m}$. With 365 days, 23 people are enough. For a hash of $b$ bits, a collision is expected after about $2^{b/2}$ random inputs, which is why a 128-bit hash gives only about 64 bits of protection against collisions.
>
> ```python
> def no_collision(k, m):
>     p = 1.0
>     for i in range(k):
>         p *= 1 - i / m
>     return p
>
> print(round(1 - no_collision(23, 365), 3))   # 0.507
> print(round(1 - no_collision(50, 365), 3))   # 0.97
> ```
>
> **The union bound.** $\Pr(A_1 \cup \dots \cup A_n) \le \sum_i \Pr(A_i)$, with no need for independence. If each of 1000 servers fails today with probability at most 0.0001, the chance that any fails is at most 0.1.
>
> **Markov's inequality.** If $X \ge 0$ and $a > 0$, then $\Pr(X \ge a) \le E[X]/a$. A program with an average time of 2 seconds takes 20 seconds or more on at most 10% of runs.
>
> **Repeating a test.** Suppose a randomised check never rejects a correct item and misses a wrong one with probability at most $1/2$. After $t$ independent runs, the chance of missing a wrong one is at most $2^{-t}$. Twenty runs bring it below one in a million. Primality tests used in cryptography work in this way.

## Key Terms

[[21 Definitions#Product rule|product rule]], [[21 Definitions#Permutation|permutation]], [[21 Definitions#Combination|combination]], [[21 Definitions#Pigeonhole principle|pigeonhole principle]], [[21 Definitions#Sample space|sample space]], [[21 Definitions#Event|event]], [[21 Definitions#Conditional probability|conditional probability]], [[21 Definitions#Independent events|independent events]], [[21 Definitions#Bayes' theorem|bayes' theorem]], [[21 Definitions#Random variable|random variable]], [[21 Definitions#Expected value|expected value]], [[21 Definitions#Indicator variable|indicator variable]], [[21 Definitions#Variance|variance]], [[21 Definitions#Union bound|union bound]]

## Summary

How to count possibilities without listing them, and how to reason about chance in algorithms and systems.

---
Worked problems are in [[21 Practice Questions]] and the chapter paper is [[21 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 21})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 21, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
