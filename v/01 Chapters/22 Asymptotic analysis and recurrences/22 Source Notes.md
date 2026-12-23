---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 22
page: "source"
tags: ["oc/ch22", "oc/source"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 22"]]})
```

> [!tabs]
> **Source** [[22 Simple Notes|Simple]] [[22 Derivations|Proofs]] [[22 Flashcards|Flashcards]] [[22 Practice Questions|Questions]] [[22 Exam Paper|Paper]] [[22 Definitions|Defs]] [[22 Equations|Eqns]] [[21 Source Notes|◀ 21]] [[23 Source Notes|23 ▶]]

# 22 · Asymptotic analysis and recurrences

> [!lede]
> The full notes for chapter 22, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 22 · Source Notes
> Written for this site from a typical UK first-year algorithms course; read alongside *Algorithms* (Erickson) and *Mathematics for Computer Science* (Lehman, Leighton, Meyer), with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 22, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 22})
```

## Contents
[[#22.1 O, Omega and Theta defined|22.1]] · [[#22.2 Comparing growth rates|22.2]] · [[#22.3 Analysing loops|22.3]] · [[#22.4 Recurrences and the recursion tree|22.4]] · [[#22.5 The master theorem|22.5]] · [[#22.6 Substitution and other recurrences|22.6]]

## 22.1 O, Omega and Theta defined

> [!sec]- Read 22.1
> Let $f$ and $g$ be functions from the natural numbers to the non-negative reals.
>
> - **Big-O** (upper bound): $f(n) = O(g(n))$ if there are constants $c > 0$ and $n_0$ such that $f(n) \le c\,g(n)$ for all $n \ge n_0$.
> - **Big-Omega** (lower bound): $f(n) = \Omega(g(n))$ if there are constants $c > 0$ and $n_0$ such that $f(n) \ge c\,g(n)$ for all $n \ge n_0$.
> - **Big-Theta** (tight bound): $f(n) = \Theta(g(n))$ if both hold.
>
> The constant $c$ removes the effect of machine speed. The threshold $n_0$ removes the effect of small inputs. The pair $(c, n_0)$ is called a **witness**, and any valid pair will do.
>
> > [!example] Showing that $3n^2 + 10n + 5 = \Theta(n^2)$
> > Upper bound: for $n \ge 1$, $10n \le 10n^2$ and $5 \le 5n^2$. So $3n^2 + 10n + 5 \le 18n^2$, with $c = 18$ and $n_0 = 1$.
> > Lower bound: every term is non-negative, so $3n^2 + 10n + 5 \ge 3n^2$, with $c = 3$ and $n_0 = 1$.
> > Both bounds hold, so it is $\Theta(n^2)$.
>
> To show that $f$ is not $O(g)$, show that no constant works. If $n^2 \le cn$ for all large $n$, then $n \le c$ for all large $n$, which is impossible. So $n^2$ is not $O(n)$.
>
> The strict versions are **little-o** and little-omega. $f = o(g)$ means that $f(n)/g(n) \to 0$, so $f$ grows strictly more slowly.
>
> The equals sign is traditional but it really means "is a member of": $n = O(n^2)$ is true and $O(n^2) = n$ is meaningless. Note also that $O$ is not another word for worst case. The **worst-case cost** is a function of $n$, and each of $O$, $\Omega$ and $\Theta$ can be used to describe it. Insertion sort, for example, has worst case $\Theta(n^2)$ and best case $\Theta(n)$.


## 22.2 Comparing growth rates

> [!sec]- Read 22.2
> When the limit exists, the **limit test** settles most comparisons:
>
> | $\lim_{n\to\infty} f(n)/g(n)$ | Conclusion |
> |---|---|
> | 0 | $f = o(g)$, so $f = O(g)$ but not $\Theta(g)$ |
> | a constant $L$ with $0 < L < \infty$ | $f = \Theta(g)$ |
> | $\infty$ | $f = \omega(g)$, so $g = O(f)$ but $f$ is not $O(g)$ |
>
> The standard order of growth, slowest first, for constants $0 < a < b$ and $1 < r < s$, is
> $$ 1 \ll \log\log n \ll \log n \ll n^a \ll n^b \ll r^n \ll s^n \ll n! \ll n^n. $$
>
> Three rules save a lot of time.
>
> **Rule for logs.** $\log_a n = \log_b n / \log_b a$, so changing the base changes only the constant. We write $\log n$ with no base inside $O$. But a base matters in an exponent: $2^n$ and $3^n$ are in different classes, and so are $n^{\log_2 3}$ and $n^{\log_4 3}$.
>
> **Rule for sums.** $f + g = \Theta(\max(f, g))$. Only the largest term of a fixed number of terms matters.
>
> **Rule for products.** If $f_1 = O(g_1)$ and $f_2 = O(g_2)$ then $f_1 f_2 = O(g_1 g_2)$.
>
> > [!example] Ordering $4^{\log_2 n}$, $n \log n$, $2^{\sqrt{\log_2 n}}$ and $\log(n!)$
> > $4^{\log_2 n} = 2^{2\log_2 n} = n^2$.
> > $\log(n!) = \Theta(n \log n)$, so it ties with $n \log n$. (Upper: $n! \le n^n$. Lower: the largest $n/2$ factors are each at least $n/2$.)
> > $\sqrt{\log_2 n}$ is much smaller than $\log_2 n$, so $2^{\sqrt{\log_2 n}} = o(2^{a \log_2 n}) = o(n^a)$ for every $a > 0$.
> > Order: $2^{\sqrt{\log_2 n}}$, then $n \log n$ and $\log(n!)$ together, then $n^2$.
>
> A **polylogarithmic** function such as $(\log n)^{10}$ is still $o(n^{0.01})$, although $n$ must be enormous before this shows. Asymptotics describe the limit, not the machine on your desk.


## 22.3 Analysing loops

> [!sec]- Read 22.3
> To analyse a loop, write its cost as a sum and evaluate or bound it. Useful sums:
>
> $$ \sum_{i=1}^{n} i = \Theta(n^2), \qquad \sum_{i=1}^{n} \frac{1}{i} = \Theta(\log n), \qquad \sum_{i=0}^{n} r^i = \Theta(r^n)\ \ (r > 1), \qquad \sum_{i=0}^{\infty} r^i = \frac{1}{1-r}\ \ (0 < r < 1). $$
>
> The second is the **harmonic sum**, which is within 1 of $\ln n$. The last two say that a **geometric series** is dominated by its largest term, up to a constant.
>
> ```python
> def count(n):
>     ops = 0
>     for i in range(1, n + 1):
>         for j in range(0, n, i):     # about n / i iterations
>             ops += 1
>     return ops
>
> print([count(n) for n in (10, 100, 1000)])   # [33, 573, 8053]
> ```
>
> The inner loop runs $\lceil n/i \rceil$ times, so the total is about $n \sum 1/i = \Theta(n \log n)$. Two nested loops do not always mean $n^2$. The same sum gives the cost of the sieve that marks every multiple of every $i$.
>
> > [!example] A dependent pair of loops
> > For `i` = 1, 2, 4, 8, ... up to `n`, the inner loop runs `i` times.
> > The total is $1 + 2 + 4 + \dots + 2^{\lfloor \log_2 n \rfloor}$.
> > This is a geometric series with a last term of at most $n$, so the total is less than $2n$.
> > The cost is $\Theta(n)$, not $\Theta(n \log n)$. The bound "$\log n$ rounds times at most $n$" is true but not tight.
>
> An upper bound that is easy to see may be loose. A $\Theta$ claim needs a matching lower bound, which often comes from counting only the largest half of the terms.


## 22.4 Recurrences and the recursion tree

> [!sec]- Read 22.4
> A **recurrence** defines a function in terms of its value on smaller inputs. Merge sort gives $T(n) = 2T(n/2) + \Theta(n)$ with $T(1) = \Theta(1)$: two calls on half the data, plus linear work to split and merge. We ignore floors and ceilings, because they do not change the result for recurrences of this kind.
>
> A **recursion tree** draws one node for each call, labelled with the work done in that call outside its own recursive calls. The total cost is the sum of the labels, and it is found level by level. For $T(n) = aT(n/b) + f(n)$:
>
> | Level | Number of nodes | Size of each | Work on the level |
> |---|---|---|---|
> | 0 | 1 | $n$ | $f(n)$ |
> | 1 | $a$ | $n/b$ | $a f(n/b)$ |
> | $i$ | $a^i$ | $n/b^i$ | $a^i f(n/b^i)$ |
> | $\log_b n$ | $a^{\log_b n} = n^{\log_b a}$ | 1 | $\Theta(n^{\log_b a})$ |
>
> > [!example] The tree for $T(n) = 3T(n/4) + n^2$
> > Level $i$ has $3^i$ nodes, each doing $(n/4^i)^2$ work.
> > The work on level $i$ is $3^i n^2 / 16^i = (3/16)^i n^2$.
> > This falls geometrically, so the total is less than $n^2 \cdot \frac{1}{1 - 3/16} = \frac{16}{13} n^2$.
> > The root alone costs $n^2$, so $T(n) = \Theta(n^2)$.
>
> The method also handles uneven splits. For $T(n) = T(n/3) + T(2n/3) + n$, every full level adds up to $n$. The shortest branch has length $\log_3 n$ and the longest $\log_{3/2} n$. Both are $\Theta(\log n)$, so $T(n) = \Theta(n \log n)$. This is why quicksort stays fast even when each split is 1 to 2, or indeed 1 to 99.


## 22.5 The master theorem

> [!sec]- Read 22.5
> The **master theorem** sums the tree once and for all. Let $T(n) = aT(n/b) + f(n)$ with constants $a \ge 1$ and $b > 1$. The function to compare with is the number of leaves, $n^{\log_b a}$, whose exponent is called the **critical exponent**.
>
> | Case | Condition | Result |
> |---|---|---|
> | 1. Leaves dominate | $f(n) = O(n^{\log_b a - \varepsilon})$ for some $\varepsilon > 0$ | $T(n) = \Theta(n^{\log_b a})$ |
> | 2. All levels equal | $f(n) = \Theta(n^{\log_b a})$ | $T(n) = \Theta(n^{\log_b a} \log n)$ |
> | 3. Root dominates | $f(n) = \Omega(n^{\log_b a + \varepsilon})$ for some $\varepsilon > 0$, and $a f(n/b) \le k f(n)$ for some $k < 1$ and all large $n$ | $T(n) = \Theta(f(n))$ |
>
> The extra test in case 3 is the regularity condition. It always holds when $f(n) = n^c$ with $c$ above the critical exponent.
>
> | Recurrence | $n^{\log_b a}$ | Case | Solution |
> |---|---|---|---|
> | $T(n) = T(n/2) + 1$ (binary search) | $1$ | 2 | $\Theta(\log n)$ |
> | $T(n) = 2T(n/2) + n$ (merge sort) | $n$ | 2 | $\Theta(n \log n)$ |
> | $T(n) = 3T(n/2) + n$ (Karatsuba) | $n^{1.585}$ | 1 | $\Theta(n^{\log_2 3})$ |
> | $T(n) = 7T(n/2) + n^2$ (Strassen) | $n^{2.807}$ | 1 | $\Theta(n^{\log_2 7})$ |
> | $T(n) = 2T(n/2) + n^2$ | $n$ | 3 | $\Theta(n^2)$ |
>
> The cases leave gaps. For $T(n) = 2T(n/2) + n \log n$, $f$ is larger than $n$ but not by a factor $n^{\varepsilon}$, so this form of the theorem does not apply. The tree does: level $i$ costs $n \log(n/2^i)$, and the sum over the levels is $\Theta(n \log^2 n)$. The theorem also says nothing about $T(n) = T(n-1) + n$, which does not divide the input.


## 22.6 Substitution and other recurrences

> [!sec]- Read 22.6
> The **substitution method** proves a guessed bound by induction. To show that $T(n) = 2T(n/2) + n$ is $O(n \log n)$, guess $T(n) \le c\,n \log_2 n$ and assume it for $n/2$:
> $$ T(n) \le 2 \cdot c\tfrac{n}{2}\log_2\tfrac{n}{2} + n = c\,n\log_2 n - cn + n \le c\,n\log_2 n \quad \text{if } c \ge 1. $$
> The base case starts from $n = 2$, since $\log_2 1 = 0$, with $c$ large enough to cover it.
>
> The induction must prove the exact form of the guess, with the same $c$. A common false proof claims $T(n) = O(n)$ from $T(n) \le 2 \cdot c(n/2) + n = cn + n = O(n)$. The step needed was $\le cn$, and $cn + n$ is not that. When a true bound fails by a small term, strengthen the guess: for $T(n) = 2T(n/2) + 1$, try $T(n) \le cn - 1$.
>
> **Unrolling** works for recurrences that subtract a constant:
>
> | Recurrence | Unrolled | Solution |
> |---|---|---|
> | $T(n) = T(n-1) + 1$ | $1 + 1 + \dots$ | $\Theta(n)$ |
> | $T(n) = T(n-1) + n$ | $n + (n-1) + \dots$ | $\Theta(n^2)$ |
> | $T(n) = 2T(n-1) + 1$ | $1 + 2 + 4 + \dots$ | $\Theta(2^n)$ |
> | $T(n) = T(n-1) + T(n-2) + 1$ | Fibonacci tree | $\Theta(\varphi^n)$, $\varphi \approx 1.618$ |
>
> ```python
> from functools import lru_cache
>
> @lru_cache(None)
> def T(n):                       # merge sort recurrence, n a power of 2
>     return 1 if n == 1 else 2 * T(n // 2) + n
>
> for k in (4, 8, 12):
>     n = 2 ** k
>     print(n, T(n), round(T(n) / (n * k), 3))
> # 16 80 1.25
> # 256 2304 1.125
> # 4096 53248 1.083
> ```
>
> Computing a recurrence like this is a good check on an answer. Here $T(2^k) = 2^k(k + 1)$ exactly, so the ratio $T(n)/(n \log_2 n) = 1 + 1/k$ settles towards 1, as a $\Theta(n \log n)$ solution should.

## Key Terms

[[22 Definitions#Big-O|big-o]], [[22 Definitions#Big-Omega|big-omega]], [[22 Definitions#Big-Theta|big-theta]], [[22 Definitions#Little-o|little-o]], [[22 Definitions#Witness|witness]], [[22 Definitions#Worst-case cost|worst-case cost]], [[22 Definitions#Harmonic sum|harmonic sum]], [[22 Definitions#Recurrence|recurrence]], [[22 Definitions#Recursion tree|recursion tree]], [[22 Definitions#Master theorem|master theorem]], [[22 Definitions#Critical exponent|critical exponent]], [[22 Definitions#Regularity condition|regularity condition]], [[22 Definitions#Substitution method|substitution method]]

## Summary

Exact definitions of Big-O, Omega and Theta, and the methods for finding the cost of loops and recursive algorithms.

---
Worked problems are in [[22 Practice Questions]] and the chapter paper is [[22 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 22})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 22, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
