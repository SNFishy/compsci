---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 19
page: "source"
tags: ["oc/ch19", "oc/source"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 19"]]})
```

> [!tabs]
> **Source** [[19 Simple Notes|Simple]] [[19 Derivations|Proofs]] [[19 Flashcards|Flashcards]] [[19 Practice Questions|Questions]] [[19 Exam Paper|Paper]] [[19 Definitions|Defs]] [[19 Equations|Eqns]] [[18 Source Notes|◀ 18]] [[20 Source Notes|20 ▶]]

# 19 · Logic, sets and relations

> [!lede]
> The full notes for chapter 19, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 19 · Source Notes
> Written for this site from a typical UK first-year discrete mathematics course; read alongside *Mathematics for Computer Science* (Lehman, Leighton, Meyer) and *Foundations of Computer Science* (Aho, Ullman), with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 19, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 19})
```

## Contents
[[#19.1 Propositional logic|19.1]] · [[#19.2 Predicates and quantifiers|19.2]] · [[#19.3 Sets|19.3]] · [[#19.4 Relations and equivalence|19.4]] · [[#19.5 Orders and closures|19.5]] · [[#19.6 Functions and infinite sets|19.6]]

## 19.1 Propositional logic

> [!sec]- Read 19.1
> A **proposition** is a statement that is either true or false, such as "17 is prime". Propositions are joined with connectives: NOT ($\neg$), AND ($\land$), OR ($\lor$), implies ($\rightarrow$) and if and only if ($\leftrightarrow$).
>
> An **implication** $P \rightarrow Q$ is false only when $P$ is true and $Q$ is false. When $P$ is false the implication is true whatever $Q$ is, and we say it is vacuously true. This matches the way we treat promises: "if it rains I will drive you" is not broken on a dry day.
>
> | $P$ | $Q$ | $P \rightarrow Q$ | $\neg Q \rightarrow \neg P$ | $Q \rightarrow P$ |
> |---|---|---|---|---|
> | T | T | T | T | T |
> | T | F | F | F | T |
> | F | T | T | T | F |
> | F | F | T | T | T |
>
> Two formulas are **logically equivalent** if they have the same truth value in every row. The table shows that an implication is equivalent to its **contrapositive**, $\neg Q \rightarrow \neg P$, but not to its converse, $Q \rightarrow P$. Also $P \rightarrow Q \equiv \neg P \lor Q$, so $\neg(P \rightarrow Q) \equiv P \land \neg Q$.
>
> A formula that is true in every row is a **tautology**, one that is false in every row is a contradiction, and one that is true in at least one row is satisfiable. A truth table with $n$ variables has $2^n$ rows, so checking satisfiability this way takes exponential time. No polynomial-time method is known, and this is the starting point of chapter 40.
>
> ```python
> from itertools import product
> def table(f, n):
>     return [f(*row) for row in product([True, False], repeat=n)]
>
> implies = lambda p, q: (not p) or q
> print(table(implies, 2))                                   # [True, False, True, True]
> print(table(lambda p, q: implies(not q, not p), 2))        # [True, False, True, True]
> print(all(table(lambda p, q: implies(p and implies(p, q), q), 2)))   # True
> ```
>
> The last line confirms that $(P \land (P \rightarrow Q)) \rightarrow Q$, the rule called modus ponens, is a tautology.


## 19.2 Predicates and quantifiers

> [!sec]- Read 19.2
> A **predicate** is a statement with variables that becomes a proposition when values are supplied, such as $E(x)$: "$x$ is even". The variables range over a domain, which must be stated.
>
> The **universal quantifier** $\forall x\, P(x)$ says that $P(x)$ holds for every $x$ in the domain. The **existential quantifier** $\exists x\, P(x)$ says that it holds for at least one. Over an empty domain, every universal statement is true and every existential statement is false. In Python these are `all` and `any`, and `all([])` is `True` for the same reason.
>
> The order of different quantifiers matters. Over the integers, $\forall x\, \exists y\, (y > x)$ is true, because $y$ may depend on $x$. But $\exists y\, \forall x\, (y > x)$ is false, because it claims one integer larger than all of them.
>
> To negate a quantified statement, swap each quantifier and negate the inside:
> $$ \neg \forall x\, P(x) \equiv \exists x\, \neg P(x), \qquad \neg \exists x\, P(x) \equiv \forall x\, \neg P(x). $$
>
> > [!example] Negating "the array is sorted"
> > Sorted: $\forall i\, \forall j\, (i < j \rightarrow a_i \le a_j)$.
> > Swap the quantifiers: $\exists i\, \exists j\, \neg(i < j \rightarrow a_i \le a_j)$.
> > Use $\neg(P \rightarrow Q) \equiv P \land \neg Q$: $\exists i\, \exists j\, (i < j \land a_i > a_j)$.
> > In words: some earlier item is larger than some later item. One such pair is enough to show that the array is not sorted.
>
> To disprove a "for all" claim, one **counterexample** is enough: a single value for which the claim is false. To prove it, examples are never enough unless the domain is finite and every case is checked.


## 19.3 Sets

> [!sec]- Read 19.3
> A **set** is an unordered collection of distinct objects. We write $x \in A$ for "x is a member of A" and $A \subseteq B$ when every member of $A$ is in $B$. Two sets are equal when each is a subset of the other, which is the usual way to prove $A = B$.
>
> | Operation | Definition | For $A = \{1,2,3\}$, $B = \{3,4\}$ |
> |---|---|---|
> | Union $A \cup B$ | in $A$ or $B$ (or both) | $\{1,2,3,4\}$ |
> | Intersection $A \cap B$ | in both | $\{3\}$ |
> | Difference $A \setminus B$ | in $A$ but not in $B$ | $\{1,2\}$ |
> | Symmetric difference $A \mathbin{\triangle} B$ | in exactly one | $\{1,2,4\}$ |
> | Product $A \times B$ | all pairs $(a,b)$ | 6 pairs |
>
> The **power set** $\mathcal{P}(A)$ is the set of all subsets of $A$, including the empty set and $A$ itself. If $A$ has $n$ members then $\mathcal{P}(A)$ has $2^n$, because each member is either in or out of a subset. This is also why a bit string of length $n$ can represent a subset: Python programs often use an integer as a bitmask for exactly this purpose.
>
> Set identities mirror logic, with $\cup$ for OR, $\cap$ for AND and complement for NOT. **De Morgan's laws** for sets say that $\overline{A \cup B} = \overline{A} \cap \overline{B}$ and $\overline{A \cap B} = \overline{A} \cup \overline{B}$.
>
> > [!example] Proving $A \setminus (B \cup C) = (A \setminus B) \cap (A \setminus C)$
> > $x \in A \setminus (B \cup C)$ means $x \in A$ and not ($x \in B$ or $x \in C$).
> > By De Morgan this is $x \in A$ and $x \notin B$ and $x \notin C$.
> > That is the same as ($x \in A$ and $x \notin B$) and ($x \in A$ and $x \notin C$).
> > Every step is an equivalence, so both inclusions are proved at once.


## 19.4 Relations and equivalence

> [!sec]- Read 19.4
> A **binary relation** $R$ on a set $A$ is a subset of $A \times A$. We write $a\,R\,b$ when $(a,b) \in R$. A relation can be drawn as a directed graph or stored as a Boolean matrix.
>
> | Property | Condition for all $a, b, c$ in $A$ |
> |---|---|
> | Reflexive | $a\,R\,a$ |
> | Symmetric | $a\,R\,b$ implies $b\,R\,a$ |
> | Antisymmetric | $a\,R\,b$ and $b\,R\,a$ imply $a = b$ |
> | Transitive | $a\,R\,b$ and $b\,R\,c$ imply $a\,R\,c$ |
>
> Antisymmetric is not the opposite of symmetric. Equality is both, and a relation can be neither.
>
> An **equivalence relation** is reflexive, symmetric and transitive. It groups the elements of $A$ into **equivalence classes**, where $[a] = \{x \in A : x\,R\,a\}$. The classes form a partition: they are non-empty, they do not overlap, and together they cover $A$. In the other direction, any partition defines an equivalence relation, "is in the same block as".
>
> ```python
> def is_equivalence(A, R):
>     refl = all((a, a) in R for a in A)
>     sym = all((b, a) in R for (a, b) in R)
>     trans = all((a, d) in R for (a, b) in R for (c, d) in R if b == c)
>     return refl, sym, trans
>
> A = range(6)
> mod3 = {(a, b) for a in A for b in A if (a - b) % 3 == 0}
> near = {(a, b) for a in A for b in A if abs(a - b) <= 1}
> print(is_equivalence(A, mod3))   # (True, True, True)
> print(is_equivalence(A, near))   # (True, True, False)
> ```
>
> Congruence modulo 3 gives three classes: $\{0,3\}$, $\{1,4\}$ and $\{2,5\}$. "Differs by at most 1" fails transitivity, since 0 is near 1 and 1 is near 2 but 0 is not near 2. In computing, equivalence relations appear as "hashes to the same bucket" and "can reach each other in an undirected graph", whose classes are the connected components.


## 19.5 Orders and closures

> [!sec]- Read 19.5
> A **partial order** is a relation that is reflexive, antisymmetric and transitive. Examples are $\le$ on numbers, $\subseteq$ on sets, and "divides" on the positive integers. Two elements are comparable if one is related to the other. In a partial order some pairs may not be comparable: neither of 4 and 6 divides the other. If every pair is comparable, it is a **total order**.
>
> A strict order, such as $<$ or "is a prerequisite of", is irreflexive and transitive. A finite strict order can be drawn as a directed graph with no cycles, and a **topological sort** of that graph is a total order that respects it. Build tools and course planners use this. Sorting algorithms need a comparison that behaves like a total order on the keys (ties allowed), and a comparison function that is not transitive can make a sort return nonsense.
>
> A minimal element has nothing strictly below it, while a minimum is below everything. In the divisibility order on $\{2,3,4,6,12\}$, both 2 and 3 are minimal and there is no minimum, but 12 is the maximum. Every finite non-empty partial order has at least one minimal element: start anywhere and keep moving strictly down. By antisymmetry and transitivity you can never return, so on a finite set you must stop.
>
> The **transitive closure** $R^+$ of a relation is the smallest transitive relation that contains $R$. For a graph it is reachability: $a\,R^+\,b$ when there is a path of at least one edge from $a$ to $b$. Warshall's algorithm computes it in $\Theta(n^3)$ time by allowing one more intermediate vertex at a time:
>
> ```python
> def closure(n, edges):
>     r = [[(i, j) in edges for j in range(n)] for i in range(n)]
>     for k in range(n):
>         for i in range(n):
>             for j in range(n):
>                 r[i][j] = r[i][j] or (r[i][k] and r[k][j])
>     return sorted((i, j) for i in range(n) for j in range(n) if r[i][j])
>
> print(closure(4, {(0, 1), (1, 2), (2, 3)}))
> # [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
> ```


## 19.6 Functions and infinite sets

> [!sec]- Read 19.6
> A **function** $f : A \to B$ gives each element of $A$ exactly one element of $B$. $A$ is the domain and $B$ the codomain. The range is the set of values actually taken.
>
> | Property | Meaning | For finite sets it forces |
> |---|---|---|
> | Injective (one-to-one) | different inputs give different outputs | $\lvert A \rvert \le \lvert B \rvert$ |
> | Surjective (onto) | every element of $B$ is hit | $\lvert A \rvert \ge \lvert B \rvert$ |
> | Bijective | both | $\lvert A \rvert = \lvert B \rvert$ |
>
> A **bijection** has an inverse, and this is exactly the condition for being able to undo a function. An encryption function with a fixed key must be injective, or a message could not be recovered. A hash function that maps a large set to a small one cannot be injective, so collisions are certain to exist. Likewise no lossless compressor can shorten every file, since there are fewer short files than long ones.
>
> Bijections also define size for infinite sets. A set is **countably infinite** if there is a bijection between it and the natural numbers. The integers and the rationals are countable. So is the set of all Python programs, because each is a finite string over a finite alphabet and these can be listed by length.
>
> The set of all functions from $\mathbb{N}$ to $\{0,1\}$ is not countable. Suppose $f_0, f_1, f_2, \dots$ lists all of them. Define $g(n) = 1 - f_n(n)$. Then $g$ differs from every $f_n$ at input $n$, so $g$ is not in the list, a contradiction. This **diagonal argument** has a striking consequence: there are more yes/no problems about natural numbers than there are programs, so most of them cannot be solved by any program.

## Key Terms

[[19 Definitions#Proposition|proposition]], [[19 Definitions#Implication|implication]], [[19 Definitions#Contrapositive|contrapositive]], [[19 Definitions#Tautology|tautology]], [[19 Definitions#Predicate|predicate]], [[19 Definitions#Counterexample|counterexample]], [[19 Definitions#Power set|power set]], [[19 Definitions#Equivalence relation|equivalence relation]], [[19 Definitions#Equivalence class|equivalence class]], [[19 Definitions#Partial order|partial order]], [[19 Definitions#Transitive closure|transitive closure]], [[19 Definitions#Injective function|injective function]], [[19 Definitions#Surjective function|surjective function]], [[19 Definitions#Bijection|bijection]]

## Summary

The precise language of statements, collections and connections that every later proof and algorithm relies on.

---
Worked problems are in [[19 Practice Questions]] and the chapter paper is [[19 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 19})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 19, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
