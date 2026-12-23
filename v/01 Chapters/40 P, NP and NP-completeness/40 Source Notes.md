---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 40
page: "source"
tags: ["oc/ch40", "oc/source"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 40"]]})
```

> [!tabs]
> **Source** [[40 Simple Notes|Simple]] [[40 Derivations|Proofs]] [[40 Flashcards|Flashcards]] [[40 Practice Questions|Questions]] [[40 Exam Paper|Paper]] [[40 Definitions|Defs]] [[40 Equations|Eqns]] [[39 Source Notes|◀ 39]] [[41 Source Notes|41 ▶]]

# 40 · P, NP and NP-completeness

> [!lede]
> The full notes for chapter 40, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 40 · Source Notes
> Written for this site from read alongside *Algorithms* (Erickson) and *Introduction to Theory of Computation* (Maheshwari, Smid), with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 40, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 40})
```

## Contents
[[#40.1 Decision problems and the class P|40.1]] · [[#40.2 NP: easy to check|40.2]] · [[#40.3 Reductions, NP-hardness and NP-completeness|40.3]] · [[#40.4 From 3-SAT to independent set and clique|40.4]] · [[#40.5 Approximation algorithms|40.5]] · [[#40.6 Living with hard problems|40.6]]

## 40.1 Decision problems and the class P

> [!sec]- Read 40.1
> Complexity theory sorts problems by how the best possible algorithm scales. To keep this tidy we use **decision problems**, whose answer is yes or no. "What is the shortest route?" becomes "Is there a route of length at most $k$?" Little is lost. If the decision version is quick, a binary search on $k$ finds the best value, and further questions usually recover the solution itself.
>
> The class **P** contains the decision problems that can be solved in **polynomial time**: $O(n^c)$ for some constant $c$, where $n$ is the length of the input in bits. Polynomial time is a rough model of "practical". It does not depend on the type of computer within reason, and combining polynomial steps gives another polynomial.
>
> Input length matters. Testing whether $N$ is prime by trying every divisor up to $\sqrt{N}$ takes about $2^{n/2}$ steps for an $n$-bit number, which is exponential. (A cleverer method does put primality in P.) An algorithm that is polynomial in the numeric value, but not in the number of bits, is **pseudo-polynomial**. The $O(nW)$ dynamic program for knapsack is one.
>
> | $n$ | $n^2$ | $n^3$ | $2^n$ |
> |---|---|---|---|
> | 10 | 100 | 1000 | 1024 |
> | 30 | 900 | 27000 | about $10^9$ |
> | 60 | 3600 | 216000 | about $10^{18}$ |
>
> At a thousand million steps per second, $2^{60}$ steps take about 37 years.


## 40.2 NP: easy to check

> [!sec]- Read 40.2
> A problem is in **NP** if every yes-instance has a short proof that can be checked quickly. Formally, there is a polynomial-time **verifier** $V(x, c)$ such that $x$ is a yes-instance exactly when some **certificate** $c$ of polynomial length makes $V$ accept. NP stands for nondeterministic polynomial time, not "non-polynomial": a machine that could guess $c$ would solve the problem in polynomial time.
>
> For **satisfiability** (SAT), the input is a Boolean formula and the certificate is an assignment that makes it true. We write formulas in **conjunctive normal form** (CNF): an AND of **clauses**, each an OR of **literals**, where a literal is a variable or its negation. In code, 2 means $x_2$ and -2 means $\lnot x_2$.
>
> ```python
> from itertools import product
>
> def check(clauses, a):                    # the verifier: one pass over the formula
>     return all(any(a[abs(l)] == (l > 0) for l in c) for c in clauses)
>
> def solve(clauses, n):                    # brute force: up to 2**n assignments
>     for bits in product([False, True], repeat=n):
>         a = dict(enumerate(bits, 1))
>         if check(clauses, a):
>             return a
>
> print(solve([(1, 2), (-1, 3), (-2, -3)], 3))   # {1: False, 2: True, 3: False}
> print(solve([(1,), (-1, 2), (-2,)], 2))        # None
> ```
>
> Every problem in P is in NP, because the verifier can ignore the certificate and solve the problem itself. Whether P = NP is unknown. Most researchers believe the classes differ. Note the lack of symmetry: a yes answer has a short proof, but a no answer may not. Problems whose no answers have short proofs form **co-NP**.


## 40.3 Reductions, NP-hardness and NP-completeness

> [!sec]- Read 40.3
> A **polynomial-time reduction** from $A$ to $B$, written $A \le_p B$, is a polynomial-time function $f$ such that $x$ is a yes-instance of $A$ exactly when $f(x)$ is a yes-instance of $B$. So an algorithm for $B$ gives one for $A$: compute $f(x)$, then run it. $B$ is at least as hard as $A$, apart from polynomial factors.
>
> - $B$ is **NP-hard** if every problem in NP reduces to $B$.
> - $B$ is **NP-complete** if it is NP-hard and also in NP.
>
> If any NP-complete problem is in P, then P = NP. The **Cook-Levin theorem** says that SAT is NP-complete. The idea is that a verifier's run on an input of length $n$ is a table of polynomial size, and local Boolean rules can state that each row follows from the one before. The resulting formula is satisfiable exactly when some certificate is accepted.
>
> Because reductions compose, later proofs are shorter. To show that $B$ is NP-complete:
>
> 1. Show that $B$ is in NP by giving a certificate and a verifier.
> 2. Choose a known NP-complete problem $A$.
> 3. Give a polynomial-time map $f$ from instances of $A$ to instances of $B$.
> 4. Prove both directions: yes maps to yes, and if $f(x)$ is yes then $x$ was yes.
>
> > [!example] Getting the direction right
> > Suppose we show that our new problem reduces to SAT.
> > That says only that the new problem is no harder than SAT, which is true of everything in NP.
> > To prove hardness, the known hard problem must be turned into the new one: SAT $\le_p$ new problem.
>
> **3-SAT**, where every clause has three literals, is still NP-complete. A clause with $k > 3$ literals is split into $k-2$ clauses of three using $k-3$ new variables. By contrast 2-SAT is in P.


## 40.4 From 3-SAT to independent set and clique

> [!sec]- Read 40.4
> An **independent set** is a set of vertices with no edge between any two of them. The question is whether a graph has one of size $k$.
>
> Given a 3-SAT formula with $m$ clauses, build a graph. For each clause, add three vertices, one per literal, joined in a triangle. Join every pair of vertices that hold opposite literals, $x$ and $\lnot x$. Set $k = m$.
>
> If the formula is satisfiable, pick one true literal from each clause. That gives $m$ vertices, with no two in the same triangle and no two opposite. In the other direction, an independent set of size $m$ must take exactly one vertex from each triangle, and it never contains opposite literals, so setting those literals true is consistent and satisfies every clause. The graph has $3m$ vertices and can be built in $O(m^2)$ time.
>
> ```python
> from itertools import combinations
> F = [(1, 2, 3), (-1, 2, -3), (-2, 1, 3)]
>
> V = [(i, l) for i, c in enumerate(F) for l in c]
> E = {(u, v) for u, v in combinations(V, 2) if u[0] == v[0] or u[1] == -v[1]}
>
> def independent(S):
>     return not any(p in E for p in combinations(S, 2))
>
> best = next(S for S in combinations(V, len(F)) if independent(S))
> print(len(V), len(E))         # 9 15
> print([l for _, l in best])   # [1, 2, 1]
> ```
>
> Two more problems follow at once. A **clique** is a set of vertices that are all joined to each other. $S$ is an independent set in $G$ exactly when $S$ is a clique in the **complement** graph, which has an edge wherever $G$ has none. A **vertex cover** is a set that touches every edge, and $S$ is independent exactly when $V \setminus S$ is a vertex cover.
>
> > [!example] Complementary sizes
> > A graph with 12 vertices has a largest independent set of size 7.
> > The other $12 - 7 = 5$ vertices form a smallest vertex cover.


## 40.5 Approximation algorithms

> [!sec]- Read 40.5
> When finding the best answer is NP-hard, we can ask for a good one with a guarantee. An algorithm for a minimisation problem is a **ρ-approximation** if it runs in polynomial time and its cost is never more than $\rho$ times the optimum.
>
> For minimum vertex cover, repeatedly pick any edge that is not yet covered and add both of its ends:
>
> ```python
> def cover(edges):
>     C = set()
>     for u, v in edges:
>         if u not in C and v not in C:
>             C |= {u, v}
>     return C
>
> edges = [(1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (2, 5)]
> print(sorted(cover(edges)))   # [1, 2, 3, 4, 5, 6]
> ```
>
> The picked edges share no vertices, so they form a matching. Any cover must contain at least one end of each picked edge, so $OPT \ge \lvert M \rvert$. We used $2\lvert M \rvert$ vertices, so our cover is at most $2 \cdot OPT$. The proof compares the answer with a **lower bound** on the optimum, since the optimum itself is unknown. Here the output has 6 vertices, while $\{2, 3, 5\}$ covers everything, so the factor of 2 really can occur.
>
> Problems differ in how well they can be approximated. The travelling salesman problem has a simple 2-approximation when distances obey the triangle inequality: walk round a minimum spanning tree and skip repeats. Without that condition, no constant-factor approximation exists unless P = NP. For knapsack, one can get within any chosen factor $1 + \varepsilon$ in time polynomial in $n$ and $1/\varepsilon$.


## 40.6 Living with hard problems

> [!sec]- Read 40.6
> NP-hardness is a statement about the worst case over all inputs. It does not mean that your inputs are hopeless. The usual responses are:
>
> - **Special cases**: maximum independent set is easy on trees, and vertex cover is in P for bipartite graphs, where it equals the size of a maximum matching.
> - **Small parameters**: a vertex cover of size at most $k$ can be found in $O(2^k(V+E))$ time. Take any uncovered edge. One of its two ends must be chosen, so branch on both. For $k = 10$ this is quick even on a huge graph. Such algorithms are called **fixed-parameter tractable**.
> - **Better exponential search**: backtracking and branch and bound prune large parts of the search. Modern SAT solvers often handle industrial formulas with very many variables, although random hard cases of a few hundred variables can still defeat them.
> - **Approximation**, with a proven guarantee.
> - **Heuristics** such as local search and simulated annealing, with no guarantee.
>
> > [!example] Is it in P or NP-complete?
> > Shortest path: in P. Longest simple path: NP-complete as a decision problem.
> > Matching between two groups: in P. Matching between three groups: NP-complete.
> > A tour using each edge once (Euler): in P. A tour visiting each vertex once (Hamilton): NP-complete.
> > 2-colouring: in P. 3-colouring: NP-complete.
>
> Small changes of wording move a problem across the line, so check before you search for a fast exact algorithm. Factorising integers, written as a decision problem, is in NP and in co-NP, but it is not known to be in P and is not believed to be NP-complete.

## Key Terms

[[40 Definitions#Decision problem|decision problem]], [[40 Definitions#P|P]], [[40 Definitions#NP|NP]], [[40 Definitions#Certificate|certificate]], [[40 Definitions#Verifier|verifier]], [[40 Definitions#Polynomial-time reduction|polynomial-time reduction]], [[40 Definitions#NP-hard|np-hard]], [[40 Definitions#NP-complete|np-complete]], [[40 Definitions#Literal|literal]], [[40 Definitions#Independent set|independent set]], [[40 Definitions#Vertex cover|vertex cover]], [[40 Definitions#Clique|clique]], [[40 Definitions#Approximation ratio|approximation ratio]], [[40 Definitions#Pseudo-polynomial|pseudo-polynomial]]

## Summary

Some problems are easy to check but seem hard to solve, and reductions show that thousands of them stand or fall together.

---
Worked problems are in [[40 Practice Questions]] and the chapter paper is [[40 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 40})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 40, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
