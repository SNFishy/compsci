---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 30
page: "source"
tags: ["oc/ch30", "oc/source"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 30"]]})
```

> [!tabs]
> **Source** [[30 Simple Notes|Simple]] [[30 Derivations|Proofs]] [[30 Flashcards|Flashcards]] [[30 Practice Questions|Questions]] [[30 Exam Paper|Paper]] [[30 Definitions|Defs]] [[30 Equations|Eqns]] [[29 Source Notes|◀ 29]] [[31 Source Notes|31 ▶]]

# 30 · Greedy algorithms

> [!lede]
> The full notes for chapter 30, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 30 · Source Notes
> Written for this site from read alongside *Algorithms* (Erickson) and *Mathematics for Computer Science* (Lehman, Leighton, Meyer), with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 30, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 30})
```

## Contents
[[#30.1 What makes an algorithm greedy|30.1]] · [[#30.2 Interval scheduling|30.2]] · [[#30.3 Exchange arguments|30.3]] · [[#30.4 Huffman coding|30.4]] · [[#30.5 Fractional knapsack and other greedy successes|30.5]] · [[#30.6 When greedy is not optimal|30.6]]

## 30.1 What makes an algorithm greedy

> [!sec]- Read 30.1
> An optimisation problem asks for the best of many possible solutions. A **greedy algorithm** builds a solution one step at a time. At each step it makes the choice that looks best at that moment and never goes back on it. This usually gives short code and a fast running time, often dominated by one sort.
>
> The danger is that most greedy ideas are wrong. Take change-giving: always use the largest coin that fits. With UK coins (1, 2, 5, 10, 20, 50) this gives the fewest coins. With coins of 1, 3 and 4 it fails for the amount 6: greedy gives 4 + 1 + 1, but 3 + 3 is better.
>
> ```python
> def greedy_change(coins, amount):
>     used = []
>     for c in sorted(coins, reverse=True):
>         while amount >= c:
>             used.append(c)
>             amount -= c
>     return used
>
> print(greedy_change([1, 2, 5, 10, 20, 50], 68))   # [50, 10, 5, 2, 1]
> print(greedy_change([1, 3, 4], 6))                # [4, 1, 1]
> ```
>
> A single **counterexample** is enough to show that a greedy rule is wrong. Showing that it is right needs a proof, and testing on a few inputs is not one. Two properties are usually needed. The **greedy-choice property** says that some optimal solution contains the first greedy choice. **Optimal substructure** says that after making the choice, the best way to finish is an optimal solution of the smaller problem that remains. With both, induction shows that the whole greedy solution is optimal.


## 30.2 Interval scheduling

> [!sec]- Read 30.2
> You have a room and a list of requests, each with a start time $s_i$ and a finish time $f_i$. Two requests conflict if they overlap. The **interval scheduling** problem is to accept as many requests as possible.
>
> Several rules sound sensible and fail:
>
> - earliest start first: one very long early request can block everything;
> - shortest first: a short request can overlap two others that do not overlap each other;
> - fewest conflicts first: this also has counterexamples, though larger ones.
>
> The correct rule is **earliest finish time** first. Sort by finish time, go through the list, and accept a request if it starts no earlier than the finish of the last accepted one. We assume that a request may start exactly when another ends. The cost is $O(n\log n)$ for sorting, then $O(n)$.
>
> ```python
> def schedule(requests):
>     chosen, free_from = [], 0
>     for s, f in sorted(requests, key=lambda r: r[1]):
>         if s >= free_from:
>             chosen.append((s, f))
>             free_from = f
>     return chosen
>
> print(schedule([(1, 4), (3, 5), (0, 6), (5, 7), (3, 9), (5, 9), (6, 10), (8, 11)]))
> # [(1, 4), (5, 7), (8, 11)]
> ```
>
> The intuition is that finishing early leaves the most room for the rest. The next section makes this into a proof.
>
> Weighted requests are different. If each request has a value and we want the largest total value, no simple greedy rule works, and we need dynamic programming (chapter 31).


## 30.3 Exchange arguments

> [!sec]- Read 30.3
> An **exchange argument** takes any optimal solution and changes it step by step into the greedy one, without ever making it worse. The greedy solution must then be optimal too.
>
> For interval scheduling, let $g_1, g_2, \dots, g_k$ be the greedy choices and $o_1, o_2, \dots, o_m$ an optimal set, both in order of time. Request $g_1$ has the earliest finish of all, so $f(g_1) \le f(o_1)$. Swapping $o_1$ for $g_1$ cannot cause a conflict with $o_2$, so the set is still valid and has the same size.
>
> Continue in the same way. If the first $r-1$ choices already agree, then $o_r$ was available when greedy chose $g_r$, and greedy took the earliest finish among those available, so $f(g_r)\le f(o_r)$ and we can swap again. After $k$ swaps the optimal set starts with all of the greedy choices. If $m > k$, there would be another request $o_{k+1}$ that starts after $g_k$ finishes, but then greedy would not have stopped. So $m=k$. This style of proof is also called "**greedy stays ahead**", because after each step greedy has finished at least as early.
>
> > [!example] Minimising the largest lateness
> > One machine must run $n$ jobs with lengths $t_i$ and deadlines $d_i$. The lateness of a job is its finish time minus its deadline, and 0 if it is early.
> > Rule: run jobs in order of **earliest deadline**, with no gaps.
> > If another order is optimal, it has two neighbouring jobs $i$ then $j$ with $d_i > d_j$. This pair is an inversion.
> > Swap them. Job $j$ now finishes earlier, so its lateness does not grow.
> > Job $i$ now finishes when $j$ used to. Its deadline is later than $d_j$, so it is less late than $j$ was.
> > So the largest lateness does not grow. Removing all inversions one by one gives the greedy order.


## 30.4 Huffman coding

> [!sec]- Read 30.4
> A **prefix-free code** gives each symbol a string of bits so that no code word is the start of another. A decoder can then read the bits from left to right without separators. Such a code is a binary tree with the symbols at its leaves: 0 means left, 1 means right. If symbol $i$ occurs $f_i$ times and its leaf has depth $\ell_i$, the message takes $\sum f_i\,\ell_i$ bits.
>
> **Huffman's algorithm** builds the best such tree from the bottom up. Repeatedly remove the two trees with the smallest total frequency and join them under a new node, whose frequency is their sum. With a priority queue this takes $O(n\log n)$ time for $n$ symbols.
>
> ```python
> import heapq
>
> def huffman(freq):
>     heap = [(f, i, {s: ""}) for i, (s, f) in enumerate(sorted(freq.items()))]
>     heapq.heapify(heap)
>     n = len(heap)
>     while len(heap) > 1:
>         f1, _, a = heapq.heappop(heap)
>         f2, _, b = heapq.heappop(heap)
>         joined = {s: "0" + c for s, c in a.items()}
>         joined.update({s: "1" + c for s, c in b.items()})
>         heapq.heappush(heap, (f1 + f2, n, joined))
>         n += 1
>     return heap[0][2]
>
> freq = {"a": 45, "b": 13, "c": 12, "d": 16, "e": 9, "f": 5}
> code = huffman(freq)
> print(code)
> # {'a': '0', 'c': '100', 'b': '101', 'f': '1100', 'e': '1101', 'd': '111'}
> print(sum(freq[s] * len(code[s]) for s in freq))     # 224
> ```
>
> A fixed-length code for 6 symbols needs 3 bits each, so 300 bits for these 100 symbols. Huffman's code uses 224.
>
> > [!example] The total cost without the codes
> > Every merge adds one bit to each symbol below the new node, so the total number of bits is the sum of the merged frequencies.
> > For 5, 9, 12, 13, 16 and 45 the merges are $5+9=14$, $12+13=25$, $14+16=30$, $25+30=55$ and $45+55=100$.
> > The total is $14+25+30+55+100 = 224$ bits, which agrees with the program.
>
> The proof is an exchange argument. In an optimal tree, some two sibling leaves are at the greatest depth. Swapping the two least frequent symbols into those places cannot raise the cost, so some optimal tree has them as siblings. Joining them gives a smaller problem of the same kind, and induction finishes the proof.


## 30.5 Fractional knapsack and other greedy successes

> [!sec]- Read 30.5
> A knapsack can carry a weight of $W$. Item $i$ has value $v_i$ and weight $w_i$. In the **fractional knapsack** problem you may take part of an item, as with sand or oil. The greedy rule is to take items in decreasing order of value per unit of weight, $v_i/w_i$, and cut the last one to fit. An exchange argument proves it: moving a little weight from a poorer item to a richer one never lowers the total value.
>
> In the **0/1 knapsack** each item is all or nothing, and the same rule fails. With $W=10$ and items of (value, weight) (60, 6), (50, 5) and (50, 5), the ratios are all 10 and greedy may take the first item for a total of 60, while the other two give 100. Even with a clear ratio order it can fail, because an early choice can leave space that nothing fits.
>
> Many graph algorithms are greedy. Kruskal and Prim take the lightest safe edge, and the cut property (chapter 29) is an exchange argument. Dijkstra fixes the nearest unfinished vertex, which is safe only when weights are not negative.
>
> There is a general theory behind some of these results. A **matroid** is a family of "independent" sets with two rules: every subset of an independent set is independent, and if one independent set is smaller than another, some element of the larger can be added to the smaller. Sets of edges without a cycle in a graph form a matroid. For any matroid, sorting by weight and taking each element that keeps the set independent gives an optimal result. Kruskal's algorithm is this rule applied to edges.


## 30.6 When greedy is not optimal

> [!sec]- Read 30.6
> A greedy algorithm that is not optimal may still be useful, if we can bound how bad it is. This is an **approximation algorithm**.
>
> In the **set cover** problem we have a universe of $n$ elements and a collection of sets, and we want the fewest sets that together contain everything. The greedy rule takes the set that covers the most elements not yet covered. It is not always optimal, but if the best solution uses $k$ sets, greedy uses at most about $k\ln n$. After each step the number of uncovered elements falls by a factor of at least $(1-1/k)$, because $k$ sets cover whatever remains, so one of them covers at least $1/k$ of it. Finding the true optimum is NP-hard (chapter 40), so this guarantee is valuable.
>
> When you design a greedy algorithm, work in this order:
>
> 1. State the rule precisely, including how ties are broken.
> 2. Attack it with small, awkward examples.
> 3. If it survives, prove the greedy-choice property, normally by an exchange argument.
> 4. Give the running time, including the sort or the heap.
> 5. If it fails, consider dynamic programming, or a bound on the error.
>
> Greedy and dynamic programming both use optimal substructure. The difference is that dynamic programming compares all the possible first choices, while greedy knows in advance which one is safe.

## Key Terms

[[30 Definitions#Greedy algorithm|greedy algorithm]], [[30 Definitions#Greedy-choice property|greedy-choice property]], [[30 Definitions#Optimal substructure|optimal substructure]], [[30 Definitions#Counterexample|counterexample]], [[30 Definitions#Exchange argument|exchange argument]], [[30 Definitions#Interval scheduling|interval scheduling]], [[30 Definitions#Prefix-free code|prefix-free code]], [[30 Definitions#Huffman's algorithm|huffman's algorithm]], [[30 Definitions#Fractional knapsack|fractional knapsack]], [[30 Definitions#0/1 knapsack|0/1 knapsack]], [[30 Definitions#Inversion|inversion]], [[30 Definitions#Approximation algorithm|approximation algorithm]]

## Summary

A greedy algorithm always takes the choice that looks best now, which is fast but correct only when you can prove that it never needs to change its mind.

---
Worked problems are in [[30 Practice Questions]] and the chapter paper is [[30 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 30})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 30, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
