---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 31
page: "flashcards"
tags: ["oc/ch31", "oc/flashcards"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 31"]]})
```

> [!tabs]
> [[31 Source Notes|Source]] [[31 Simple Notes|Simple]] [[31 Derivations|Proofs]] **Flashcards** [[31 Practice Questions|Questions]] [[31 Exam Paper|Paper]] [[31 Definitions|Defs]] [[31 Equations|Eqns]] [[30 Flashcards|◀ 30]] [[32 Flashcards|32 ▶]]

# 31 · Flashcards

> [!lede]
> 79 flashcards for chapter 31. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch31/definitions
Define: Dynamic programming::A method that solves a problem by solving each of its overlapping subproblems once and storing the results.
Define: Overlapping subproblems::The property that a recursive solution meets the same smaller problems many times.
Define: Memoisation::Storing the results of a recursive function so that each set of arguments is calculated only once.
Define: Tabulation::Filling a table of subproblem answers from the smallest upwards, without recursion.
Define: Recurrence relation::An equation that gives the answer to a problem in terms of answers to smaller ones.
Define: Base case::A subproblem small enough to be answered directly.
Define: Subsequence::The characters left after deleting zero or more characters of a string without changing the order.
Define: Longest common subsequence::The longest string that is a subsequence of both of two given strings.
Define: Edit distance::The fewest insertions, deletions and substitutions of single characters that turn one string into another.
Define: Trace back::Following the stored choices from the final table entry to recover an optimal solution.
Define: Pseudo-polynomial::Having a running time that is polynomial in the value of a number in the input but not in its number of bits.
Define: Interval DP::Dynamic programming in which each subproblem is a contiguous stretch of the input.

## Name the term
#flashcards/oc/ch31/terms
Which term means: A method that solves a problem by solving each of its overlapping subproblems once and storing the results.::Dynamic programming
Which term means: The property that a recursive solution meets the same smaller problems many times.::Overlapping subproblems
Which term means: Storing the results of a recursive function so that each set of arguments is calculated only once.::Memoisation
Which term means: Filling a table of subproblem answers from the smallest upwards, without recursion.::Tabulation
Which term means: An equation that gives the answer to a problem in terms of answers to smaller ones.::Recurrence relation
Which term means: A subproblem small enough to be answered directly.::Base case
Which term means: The characters left after deleting zero or more characters of a string without changing the order.::Subsequence
Which term means: The longest string that is a subsequence of both of two given strings.::Longest common subsequence
Which term means: The fewest insertions, deletions and substitutions of single characters that turn one string into another.::Edit distance
Which term means: Following the stored choices from the final table entry to recover an optimal solution.::Trace back
Which term means: Having a running time that is polynomial in the value of a number in the input but not in its number of bits.::Pseudo-polynomial
Which term means: Dynamic programming in which each subproblem is a contiguous stretch of the input.::Interval DP

## Equations
#flashcards/oc/ch31/equations
State the formula for: Running time of a dynamic program::$T = S \times W$
In $T = S \times W$, what does each symbol mean?::$T$ = running time, $S$ = number of different subproblems, $W$ = work for each subproblem not counting the smaller ones
When do you use: Running time of a dynamic program?::Use for estimating the cost of any memoised or tabulated solution.
State the formula for: Longest common subsequence::$L(i,j)=\begin{cases}0 & i=0 \text{ or } j=0\\ L(i-1,j-1)+1 & x_i=y_j\\ \max(L(i-1,j),\,L(i,j-1)) & x_i\ne y_j\end{cases}$
In $L(i,j)=\begin{cases}0 & i=0 \text{ or } j=0\\ L(i-1,j-1)+1 & x_i=y_j\\ \max(L(i-1,j),\,L(i,j-1)) & x_i\ne y_j\end{cases}$, what does each symbol mean?::$L(i,j)$ = length for the first $i$ characters of $X$ and first $j$ of $Y$
When do you use: Longest common subsequence?::Use for comparing two sequences where gaps are allowed. It takes $\Theta(mn)$ time.
State the formula for: Edit distance::$D(i,j)=\min\big(D(i-1,j)+1,\;D(i,j-1)+1,\;D(i-1,j-1)+c\big)$
In $D(i,j)=\min\big(D(i-1,j)+1,\;D(i,j-1)+1,\;D(i-1,j-1)+c\big)$, what does each symbol mean?::$D(i,j)$ = distance between prefixes of lengths $i$ and $j$, $c$ = 0 if the last characters match and 1 if they do not
When do you use: Edit distance?::Use for the fewest edits between two strings, with $D(i,0)=i$ and $D(0,j)=j$.
State the formula for: 0/1 knapsack::$K(i,c)=\max\big(K(i-1,c),\;K(i-1,c-w_i)+v_i\big)$
In $K(i,c)=\max\big(K(i-1,c),\;K(i-1,c-w_i)+v_i\big)$, what does each symbol mean?::$K(i,c)$ = best value from the first $i$ items with capacity $c$, $w_i$ = weight of item $i$, $v_i$ = value of item $i$
When do you use: 0/1 knapsack?::Use when each item is taken whole at most once. The second option is allowed only if $w_i \le c$.

## Key facts
#flashcards/oc/ch31/facts
What two properties suggest dynamic programming?::Overlapping subproblems and optimal substructure.
What is the difference between memoisation and tabulation?::Memoisation is recursive and stores answers as they are needed. Tabulation fills a table in order from the smallest problems.
How do you estimate the running time of a dynamic program?::Multiply the number of subproblems by the work done for each one.
What is the LCS recurrence when the last characters match?::L(i, j) = L(i-1, j-1) + 1.
What is the edit distance between an empty string and a string of length n?::n, because n insertions are needed.
What is the running time of the 0/1 knapsack DP?::Theta(nW) for n items and capacity W.
Why does the one-row 0/1 knapsack visit capacities from high to low?::So that each item is used at most once.
What does pseudo-polynomial mean?::Polynomial in the value of an input number but exponential in its number of bits.
How do you recover the solution and not just its value?::Trace back from the final entry, following the choice that gave each value.
In which order is an interval DP filled in?::By increasing length of the interval.

## Explain why
#flashcards/oc/ch31/why
Why does memoisation turn the stairs problem from exponential into linear time?::There are only n + 1 different subproblems. Each is calculated once with constant work, and every later request is a table lookup.
Why does the longest simple path not have optimal substructure?::The best paths for the two parts may share vertices, so joining them does not give a simple path.
Why is the 0/1 knapsack algorithm not considered polynomial?::Its time depends on the value W, and W is written with only about log W bits. One more bit can double the time.
Why is a table with an extra row and column used for the LCS?::The extra row and column stand for the empty prefix, which is the base case, so no special checks are needed.
Why must a memoised function depend only on its parameters?::A stored answer is used again whenever the parameters match. If something else affects the result, the stored value can be wrong.

## True or false
#flashcards/oc/ch31/truefalse
True or false: Top-down and bottom-up versions of the same recurrence have the same asymptotic running time in the worst case.::True. Both solve each needed subproblem once with the same work.
True or false: A common subsequence must be made of neighbouring characters.::False. That would be a common substring. A subsequence may have gaps.
True or false: Edit distance is symmetric: the distance from X to Y equals the distance from Y to X.::True. Each insertion one way is a deletion the other way, and substitutions can be reversed.
True or false: Dynamic programming always gives a polynomial-time algorithm.::False. There may be exponentially many subproblems, or the size may depend on a number's value, as in the knapsack.
True or false: The longest common subsequence of two strings is always unique.::False. ABD and ACD are both longest for ABCD and ACBD. Only the length is unique.
True or false: Bellman-Ford can be seen as dynamic programming.::True. Its subproblems are the shortest paths with at most i edges.
True or false: The answer to a memoised problem changes if the calls are made in another order.::False. Each subproblem has one correct value, whichever call calculates it first.

## Quick questions
#flashcards/oc/ch31/mcq
What is the length of the longest common subsequence of ABCD and ACBD?::3 (ABD and ACD both have length 3, and the strings are not equal, so 4 is impossible.)
What is the edit distance between CAT and CARTS?::2 (Insert R and insert S. The lengths differ by 2, so fewer edits are impossible.)
A dynamic program has a table of n by n entries, and each entry needs a scan of up to n others. What is its running time?::O(n cubed) (There are n squared subproblems with O(n) work each.)
Which change turns the one-row 0/1 knapsack into the unbounded knapsack?::Visiting the capacities from low to high (Low to high lets an entry use the same item again.)
Coins are 1, 3 and 4. Let F(a) be the fewest coins for amount a. What is F(6)?::2 (F(6) = 1 + min(F(5), F(3), F(2)) = 1 + min(2, 1, 2) = 2.)
What is stored in the table entry D(0, 4) when computing edit distance?::4 (Four insertions turn the empty string into four characters.)
Which problem should not be solved with dynamic programming because a simple greedy method is enough?::Choosing the largest number of non-overlapping requests (Earliest finish first solves the unweighted version. The weighted one needs dynamic programming.)
How much memory is needed to find only the length of the LCS of strings of lengths m and n?::O(min(m, n)) (Each row depends only on the row above, so two rows along the shorter string are enough.)

## Cause and effect
#flashcards/oc/ch31/cause
What does this lead to: The same subproblem is met many times?::Storing its answer saves a large amount of time
What does this lead to: The last characters of two strings match?::The LCS entry is the diagonal entry plus 1
What does this lead to: An item is heavier than the remaining capacity?::The value without that item is copied
What does this lead to: The one-row 0/1 knapsack loop runs from low to high?::Items can be used more than once
What does this lead to: Only two rows of the table are kept?::The value is found, but the simple trace back is not possible
What does this lead to: The capacity W gets one more bit?::The knapsack running time can double

## Common mistakes
#flashcards/oc/ch31/mistakes
What is wrong with: "Dynamic programming is just recursion."::Recursion alone may repeat work. Dynamic programming stores each answer and uses it again.
What is wrong with: "The LCS of ABCDE and ACE is A because only one character lines up."::Characters may be skipped, so the LCS is ACE with length 3.
What is wrong with: "The knapsack algorithm runs in polynomial time because it is O(nW)."::W is a value, not a length. The time is exponential in the number of bits of W.
What is wrong with: "The first row of an edit distance table is all zeros."::It is 0, 1, 2, 3 and so on, because each character must be inserted.
What is wrong with: "Any problem with a recurrence has optimal substructure."::The recurrence must combine optimal answers to subproblems that are independent. The longest simple path does not allow this.

## Sequences
#flashcards/oc/ch31/order
Put in order: Designing a dynamic program::Define in words what each table entry means → Write a recurrence by considering the last decision → Give the base cases → Choose an order in which dependencies come first → Fill the table and read the answer → Trace back if the solution itself is needed
Put in order: Bottom-up edit distance::Make a table with one extra row and column for the empty strings → Fill the first row and column with 0, 1, 2 and so on → For each cell find the cost of deleting, inserting and substituting → Store the smallest of the three costs → Read the answer from the bottom right cell

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
