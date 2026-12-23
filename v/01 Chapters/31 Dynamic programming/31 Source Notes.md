---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 31
page: "source"
tags: ["oc/ch31", "oc/source"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 31"]]})
```

> [!tabs]
> **Source** [[31 Simple Notes|Simple]] [[31 Derivations|Proofs]] [[31 Flashcards|Flashcards]] [[31 Practice Questions|Questions]] [[31 Exam Paper|Paper]] [[31 Definitions|Defs]] [[31 Equations|Eqns]] [[30 Source Notes|◀ 30]] [[32 Source Notes|32 ▶]]

# 31 · Dynamic programming

> [!lede]
> The full notes for chapter 31, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 31 · Source Notes
> Written for this site from read alongside *Algorithms* (Erickson) and *Algorithmic Problem Solving with Python* (Schneider, Broschat, Dahmen), with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 31, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 31})
```

## Contents
[[#31.1 Overlapping subproblems|31.1]] · [[#31.2 A method for designing dynamic programs|31.2]] · [[#31.3 Longest common subsequence|31.3]] · [[#31.4 Edit distance|31.4]] · [[#31.5 The 0/1 knapsack|31.5]] · [[#31.6 More patterns and pitfalls|31.6]]

## 31.1 Overlapping subproblems

> [!sec]- Read 31.1
> A robot climbs stairs taking 1 or 2 steps at a time. In how many ways can it climb $n$ stairs? The last move was 1 or 2 steps, so $W(n) = W(n-1)+W(n-2)$ with $W(0)=W(1)=1$. Written as plain recursion this takes exponential time, because the same values are worked out again and again. This repetition is called **overlapping subproblems**.
>
> **Dynamic programming** (DP) solves each different subproblem once and stores the answer. There are two styles:
>
> - **memoisation**, or top-down: keep the recursive function, but look in a table before calculating;
> - **tabulation**, or bottom-up: fill the table in an order in which every value needed is already there.
>
> ```python
> from functools import lru_cache
> calls = 0
> def slow(n):
>     global calls
>     calls += 1
>     return 1 if n < 2 else slow(n - 1) + slow(n - 2)
>
> @lru_cache(maxsize=None)
> def memo(n): return 1 if n < 2 else memo(n - 1) + memo(n - 2)
>
> def table(n):
>     w = [1, 1]
>     for i in range(2, n + 1): w.append(w[i - 1] + w[i - 2])
>     return w[n]
>
> print(slow(20), calls)                                # 10946 21891
> print(memo(20), memo.cache_info().misses, table(20))  # 10946 21 10946
> ```
>
> The plain version makes 21,891 calls, and the memoised one calculates only 21 values.
>
> Memoisation solves only the subproblems that are really needed and stays close to the recurrence. Tabulation avoids deep recursion and function-call overhead, and it often allows old rows of the table to be thrown away. Both have the same asymptotic running time: the number of subproblems times the work for each one.


## 31.2 A method for designing dynamic programs

> [!sec]- Read 31.2
> DP is mostly about finding the right recurrence. Work through these steps.
>
> 1. **Define the subproblem** in words. Say exactly what `T[i]` or `T[i][j]` means. If you cannot write this sentence, stop.
> 2. Find the **recurrence relation**. Ask "what could the last decision be?", list the options, and express each with smaller subproblems.
> 3. Give the **base cases**.
> 4. Choose an order in which dependencies come first.
> 5. Say where the final answer is, and work out time and space.
> 6. If the solution itself is needed, not just its value, trace back through the choices.
>
> The method needs optimal substructure: an optimal solution must be made of optimal solutions to subproblems. This normally follows from a **cut-and-paste argument**. If a part were not optimal, we could replace it by a better one and improve the whole, which is a contradiction. The property can fail. The longest simple path in a graph does not have it, because the two halves may need the same vertices.
>
> > [!example] Largest sum with no two neighbours
> > Choose numbers from a list so that no two are next to each other and the sum is as large as possible.
> > Subproblem: $B(i)$ is the best sum using only the first $i$ numbers.
> > Last decision: skip number $i$, giving $B(i-1)$, or take it, giving $B(i-2)+a_i$.
> > Recurrence: $B(i)=\max(B(i-1),\,B(i-2)+a_i)$ with $B(0)=0$ and $B(1)=\max(0,a_1)$.
> > For the list 5, 1, 2, 9 the values from $B(0)$ to $B(4)$ are 0, 5, 5, 7, 14. The best is 5 + 9 = 14.
> > There are $n$ subproblems with constant work each, so the time is $O(n)$.
>
> The subproblems and their dependencies form a DAG. A dynamic program is a walk through that DAG in topological order.


## 31.3 Longest common subsequence

> [!sec]- Read 31.3
> A **subsequence** of a string is made by deleting zero or more characters without changing the order of the rest. The **longest common subsequence** (LCS) of two strings is the basis of file comparison tools and of some measures of similarity between DNA strings.
>
> Let $L(i,j)$ be the length of the LCS of the first $i$ characters of $X$ and the first $j$ characters of $Y$. Look at the last characters.
>
> - If $x_i = y_j$, some LCS uses this pair, so $L(i,j)=L(i-1,j-1)+1$.
> - If not, at least one of the two is unused, so $L(i,j)=\max(L(i-1,j),\,L(i,j-1))$.
> - If $i=0$ or $j=0$, then $L(i,j)=0$.
>
> ```python
> def lcs(x, y):
>     m, n = len(x), len(y)
>     L = [[0] * (n + 1) for _ in range(m + 1)]
>     for i in range(1, m + 1):
>         for j in range(1, n + 1):
>             if x[i - 1] == y[j - 1]: L[i][j] = L[i - 1][j - 1] + 1
>             else: L[i][j] = max(L[i - 1][j], L[i][j - 1])
>     out, i, j = "", m, n                     # trace back
>     while i and j:
>         if x[i - 1] == y[j - 1]: out = x[i - 1] + out; i -= 1; j -= 1
>         elif L[i - 1][j] >= L[i][j - 1]: i -= 1
>         else: j -= 1
>     return L[m][n], out
>
> print(lcs("ABCBDAB", "BDCABA"))     # (4, 'BCBA')
> ```
>
> The table has $(m+1)(n+1)$ cells and each takes constant time, so the cost is $\Theta(mn)$ in time and space. The length alone needs only the last two rows, which is $O(\min(m,n))$ space, but then the simple trace back is no longer possible. Trying all subsequences would take at least $2^m$ steps.
>
> There may be several longest subsequences. The tie-breaking rule in the trace back decides which one is found, but the length is always the same.


## 31.4 Edit distance

> [!sec]- Read 31.4
> The **edit distance** (or Levenshtein distance) between two strings is the fewest single-character insertions, deletions and substitutions that turn one into the other. Spelling checkers and search engines use it.
>
> Let $D(i,j)$ be the edit distance between the first $i$ characters of $X$ and the first $j$ of $Y$. To make an empty string into $j$ characters takes $j$ insertions, so $D(0,j)=j$, and in the same way $D(i,0)=i$. Otherwise the last step is one of three:
> $$D(i,j)=\min\begin{cases} D(i-1,j)+1 & \text{delete } x_i\\ D(i,j-1)+1 & \text{insert } y_j\\ D(i-1,j-1)+c & c=0 \text{ if } x_i=y_j,\text{ else } 1\end{cases}$$
>
> ```python
> def edit(x, y):
>     prev = list(range(len(y) + 1))
>     for i, a in enumerate(x, 1):
>         row = [i]
>         for j, b in enumerate(y, 1):
>             row.append(min(prev[j] + 1, row[j - 1] + 1, prev[j - 1] + (a != b)))
>         prev = row
>     return prev[-1]
>
> print(edit("kitten", "sitting"), edit("flaw", "lawn"))     # 3 2
> ```
>
> This version keeps only two rows, so it uses $O(n)$ space and $\Theta(mn)$ time.
>
> > [!example] Filling the table for CAT and CUT
> > The top row is 0, 1, 2, 3 and the left column is 0, 1, 2, 3.
> > Row C: C matches C, so $D(1,1)=0$. Then $D(1,2)=1$ and $D(1,3)=2$ by insertions.
> > Row A: $D(2,1)=1$. A and U differ, so $D(2,2)=\min(1+1,\,1+1,\,0+1)=1$. $D(2,3)=2$.
> > Row T: $D(3,1)=2$, $D(3,2)=2$. T matches T, so $D(3,3)=D(2,2)+0=1$.
> > The distance is 1: substitute U for A.


## 31.5 The 0/1 knapsack

> [!sec]- Read 31.5
> There are $n$ items with whole-number weights $w_i$ and values $v_i$, and a bag that can carry $W$. Each item can be used at most once. Greedy fails here (chapter 30), but the last decision is simple: is item $i$ in the bag or not?
>
> Let $K(i,c)$ be the best value using the first $i$ items with **capacity** $c$. Then
> $$K(i,c)=\begin{cases}K(i-1,c) & w_i>c\\ \max\big(K(i-1,c),\;K(i-1,c-w_i)+v_i\big) & w_i\le c\end{cases}$$
> with $K(0,c)=0$. There are about $nW$ subproblems with constant work, so the time is $\Theta(nW)$.
>
> One row is enough if the capacities are visited from high to low. Then `best[c - w]` still holds the value from before item $i$ was considered.
>
> ```python
> def knapsack(items, W):
>     best = [0] * (W + 1)
>     for v, w in items:
>         for c in range(W, w - 1, -1):          # high to low
>             best[c] = max(best[c], best[c - w] + v)
>     return best[W]
>
> print(knapsack([(60, 6), (50, 5), (50, 5)], 10))      # 100
> print(knapsack([(6, 1), (10, 2), (12, 3)], 5))        # 22
> ```
>
> If the inner loop ran from low to high, an item could be used many times. That solves a different problem, the unbounded knapsack.
>
> Is $\Theta(nW)$ polynomial? Not in the size of the input. Writing down $W$ takes only about $\log_2 W$ bits, so adding one bit to $W$ can double the running time. Such an algorithm is called **pseudo-polynomial**. The 0/1 knapsack problem is NP-hard, and nobody knows a method that is polynomial in the number of bits.


## 31.6 More patterns and pitfalls

> [!sec]- Read 31.6
> Many problems follow a few standard shapes.
>
> | Problem | Subproblem | Time |
> |---|---|---|
> | Stairs, neighbours | first $i$ items | $O(n)$ |
> | Fewest coins | amount $a$ | $O(kA)$ for $k$ coins, amount $A$ |
> | LCS, edit distance | two prefixes $(i,j)$ | $O(mn)$ |
> | Knapsack | items and capacity | $O(nW)$ |
> | Weighted intervals | first $i$ intervals by finish | $O(n\log n)$ |
> | Matrix chain | interval from $i$ to $j$ | $O(n^3)$ |
> | Floyd-Warshall | pair and allowed vertices | $O(V^3)$ |
>
> In **weighted interval scheduling** each request has a value. Sort by finish time and let $p(i)$ be the number of earlier requests that finish by the start of request $i$. Then $B(i)=\max(B(i-1),\,v_i+B(p(i)))$. Binary search finds each $p(i)$, so the total is $O(n\log n)$.
>
> In an **interval DP**, a subproblem is a whole stretch from $i$ to $j$, and the last decision is where to split it. The table must be filled in order of increasing length, not row by row from the top.
>
> Three mistakes are common. The first is to memoise a function whose result depends on something that is not in its parameters. The second is a state that leaves out needed information, for example forgetting whether the previous item was used. The third is to use DP where a safe greedy choice exists, which gives a right answer but wastes time and memory.
>
> To check a DP, compare it with a **brute-force solution** on many small random inputs. This catches most errors in base cases and index limits.

## Key Terms

[[31 Definitions#Dynamic programming|dynamic programming]], [[31 Definitions#Overlapping subproblems|overlapping subproblems]], [[31 Definitions#Memoisation|memoisation]], [[31 Definitions#Tabulation|tabulation]], [[31 Definitions#Recurrence relation|recurrence relation]], [[31 Definitions#Base case|base case]], [[31 Definitions#Subsequence|subsequence]], [[31 Definitions#Longest common subsequence|longest common subsequence]], [[31 Definitions#Edit distance|edit distance]], [[31 Definitions#Trace back|trace back]], [[31 Definitions#Pseudo-polynomial|pseudo-polynomial]], [[31 Definitions#Interval DP|interval dp]]

## Summary

If a recursive solution keeps solving the same small problems, solve each one once and store the answer.

---
Worked problems are in [[31 Practice Questions]] and the chapter paper is [[31 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 31})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 31, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
