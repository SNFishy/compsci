---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 30
page: "flashcards"
tags: ["oc/ch30", "oc/flashcards"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 30"]]})
```

> [!tabs]
> [[30 Source Notes|Source]] [[30 Simple Notes|Simple]] [[30 Derivations|Proofs]] **Flashcards** [[30 Practice Questions|Questions]] [[30 Exam Paper|Paper]] [[30 Definitions|Defs]] [[30 Equations|Eqns]] [[29 Flashcards|◀ 29]] [[31 Flashcards|31 ▶]]

# 30 · Flashcards

> [!lede]
> 79 flashcards for chapter 30. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch30/definitions
Define: Greedy algorithm::An algorithm that makes the locally best choice at each step and never changes it.
Define: Greedy-choice property::The property that some optimal solution contains the choice the greedy algorithm makes first.
Define: Optimal substructure::The property that an optimal solution contains optimal solutions of its smaller subproblems.
Define: Counterexample::One input on which a rule gives a wrong result, which is enough to disprove the rule.
Define: Exchange argument::A proof that changes any optimal solution into the greedy solution step by step without making it worse.
Define: Interval scheduling::The problem of choosing the largest number of requests that do not overlap in time.
Define: Prefix-free code::A code in which no code word is the beginning of another code word.
Define: Huffman's algorithm::A greedy algorithm that builds an optimal prefix-free code by repeatedly joining the two least frequent trees.
Define: Fractional knapsack::The knapsack problem in which any part of an item may be taken.
Define: 0/1 knapsack::The knapsack problem in which each item must be taken whole or left.
Define: Inversion::A pair of items that are in the opposite order to the greedy order.
Define: Approximation algorithm::An efficient algorithm whose result is guaranteed to be within a known factor of the best.

## Name the term
#flashcards/oc/ch30/terms
Which term means: An algorithm that makes the locally best choice at each step and never changes it.::Greedy algorithm
Which term means: The property that some optimal solution contains the choice the greedy algorithm makes first.::Greedy-choice property
Which term means: The property that an optimal solution contains optimal solutions of its smaller subproblems.::Optimal substructure
Which term means: One input on which a rule gives a wrong result, which is enough to disprove the rule.::Counterexample
Which term means: A proof that changes any optimal solution into the greedy solution step by step without making it worse.::Exchange argument
Which term means: The problem of choosing the largest number of requests that do not overlap in time.::Interval scheduling
Which term means: A code in which no code word is the beginning of another code word.::Prefix-free code
Which term means: A greedy algorithm that builds an optimal prefix-free code by repeatedly joining the two least frequent trees.::Huffman's algorithm
Which term means: The knapsack problem in which any part of an item may be taken.::Fractional knapsack
Which term means: The knapsack problem in which each item must be taken whole or left.::0/1 knapsack
Which term means: A pair of items that are in the opposite order to the greedy order.::Inversion
Which term means: An efficient algorithm whose result is guaranteed to be within a known factor of the best.::Approximation algorithm

## Equations
#flashcards/oc/ch30/equations
State the formula for: Cost of a prefix-free code::$B = \sum_i f_i\,\ell_i$
In $B = \sum_i f_i\,\ell_i$, what does each symbol mean?::$B$ = total bits, $f_i$ = frequency of symbol $i$, $\ell_i$ = length of its code word
When do you use: Cost of a prefix-free code?::Use when comparing codes. For a Huffman tree the same total is the sum of all merged frequencies.
State the formula for: Fractional knapsack ratio::$r_i = \frac{v_i}{w_i}$
In $r_i = \frac{v_i}{w_i}$, what does each symbol mean?::$r_i$ = value per unit of weight, $v_i$ = value of item $i$, $w_i$ = weight of item $i$
When do you use: Fractional knapsack ratio?::Use for ordering the items from the highest ratio to the lowest, only when items can be divided.
State the formula for: Greedy set cover guarantee::$g \le \lceil k \ln n \rceil$
In $g \le \lceil k \ln n \rceil$, what does each symbol mean?::$g$ = number of sets used by the greedy rule, $k$ = number of sets in the best cover, $n$ = number of elements (at least 2)
When do you use: Greedy set cover guarantee?::Use for bounding how far greedy set cover can be from the best answer.
State the formula for: Running time of sort-based greedy algorithms::$T(n) = O(n\log n) + O(n) = O(n\log n)$
In $T(n) = O(n\log n) + O(n) = O(n\log n)$, what does each symbol mean?::$n$ = number of items
When do you use: Running time of sort-based greedy algorithms?::Use when a greedy algorithm sorts its input and then scans it once.

## Key facts
#flashcards/oc/ch30/facts
What is the greedy rule for interval scheduling?::Take the compatible request with the earliest finish time.
Give a coin system and amount where greedy change-giving fails.::Coins 1, 3 and 4 with amount 6: greedy uses 3 coins but 3 + 3 uses 2.
What does an exchange argument show?::That any optimal solution can be changed into the greedy one without getting worse.
Which two trees does Huffman's algorithm join at each step?::The two with the smallest total frequencies.
What is the running time of Huffman's algorithm for n symbols with a heap?::O(n log n).
What is a prefix-free code?::One in which no code word is the start of another.
Which rule minimises the largest lateness on one machine?::Run the jobs in order of earliest deadline.
Which knapsack problem does the value-per-weight rule solve?::The fractional knapsack.
Which two properties are used to prove a greedy algorithm correct?::The greedy-choice property and optimal substructure.
How can you find the total bits of a Huffman code without the code words?::Add up the frequencies of all the merged nodes.

## Explain why
#flashcards/oc/ch30/why
Why does choosing the earliest finish time work for interval scheduling?::It leaves the resource free as early as possible, so any request that fits after another choice also fits after this one.
Why is one counterexample enough to reject a greedy rule?::The claim is that the rule is optimal for every input, so one input where it is not makes the claim false.
Why must the two rarest symbols be siblings in some optimal code tree?::Two sibling leaves are at the greatest depth. Swapping the rarest symbols into those places does not raise the cost, because rare symbols should have the longest codes.
Why does the ratio rule fail for the 0/1 knapsack?::Taking the item with the best ratio can leave space that no other item fits, and an item cannot be cut to fill it.
Why is a prefix-free code easy to decode?::As soon as the bits read match a code word, no longer word can begin with them, so the symbol is certain.

## True or false
#flashcards/oc/ch30/truefalse
True or false: A greedy algorithm may undo an earlier choice if a better one appears.::False. Choices are final. Methods that undo choices are called backtracking.
True or false: Huffman coding gives the smallest total length of any prefix-free code for the given frequencies.::True. This is proved with an exchange argument and induction.
True or false: The most frequent symbol in a Huffman code always gets a 1-bit code word.::False. With four equal frequencies, for example, every code word has 2 bits.
True or false: Largest-coin-first gives the fewest coins for every set of coins that includes 1.::False. It fails for coins 1, 3 and 4 with the amount 6.
True or false: If a greedy rule passes a thousand random tests, it is proved correct.::False. Tests can only find errors. A proof must cover every input.
True or false: Sorting by value per weight solves the fractional knapsack problem.::True. Weight can always be moved from a poorer item to a richer one.
True or false: Kruskal's algorithm is greedy.::True. It always takes the lightest edge that does not make a cycle and never removes it.

## Quick questions
#flashcards/oc/ch30/mcq
Requests are (1, 5), (2, 3), (4, 6), (6, 8). How many can be accepted if one may start when another ends?::3 (Earliest finish first takes (2, 3), then (4, 6), then (6, 8).)
Which rule is always optimal for the largest number of non-overlapping requests?::Earliest finish time first (The others all have simple counterexamples.)
Frequencies are 2, 3, 5 and 10. What is the total number of bits in a Huffman code for the message?::35 (The merges are 5, 10 and 20, which add up to 35.)
With coins 1, 5 and 8, how many coins does the largest-first rule use for 10?::3 (It takes 8, 1, 1. The best answer is 5 + 5, so greedy fails here.)
Which set of code words is prefix-free?::0, 10, 110, 111 (In each of the others, one code word is the start of another.)
What is the main reason for proving a greedy algorithm correct?::A locally best choice can lead to a worse overall result (Many natural greedy rules give wrong answers on some inputs.)
A knapsack holds 10 kg of divisible goods. Item A is worth 60 for 5 kg, B is worth 40 for 8 kg. What is the best total value?::85 (Take all of A (60), then 5 kg of B at 5 per kg (25).)
In what order should jobs with (length, deadline) (3, 9), (2, 4), (4, 6) run to minimise the largest lateness?::(2, 4), (4, 6), (3, 9) (Sort by deadline: 4, 6, 9.)

## Cause and effect
#flashcards/oc/ch30/cause
What does this lead to: Requests are taken in order of finish time?::The room is free as early as possible after each choice
What does this lead to: One code word is the start of another?::The decoder cannot be sure where a symbol ends
What does this lead to: All the symbols are equally frequent and their number is a power of 2?::Huffman coding gives code words of equal length
What does this lead to: Items can be cut?::The ratio rule gives the best knapsack
What does this lead to: An optimal order has an inversion of deadlines?::Swapping the two neighbouring jobs does not make the largest lateness worse
What does this lead to: A greedy rule has one counterexample?::The rule is not correct in general

## Common mistakes
#flashcards/oc/ch30/mistakes
What is wrong with: "A greedy algorithm finds the best overall solution because each step is the best."::The best step now can block a better total later. Correctness has to be proved.
What is wrong with: "In interval scheduling the shortest requests should be taken first."::A short request can overlap two longer ones that fit together. Use the earliest finish.
What is wrong with: "Huffman's algorithm joins the two most frequent symbols first."::It joins the two least frequent, so that rare symbols end up deepest.
What is wrong with: "Greedy and dynamic programming are the same because both use optimal substructure."::Greedy makes one choice without comparing alternatives, while dynamic programming solves the subproblem for each possible choice.
What is wrong with: "Set cover is solved exactly by always taking the largest set."::That rule is only an approximation, within a factor of about ln n.

## Sequences
#flashcards/oc/ch30/order
Put in order: Designing a greedy algorithm::State the greedy rule precisely → Try to break it with small counterexamples → Prove that some optimal solution contains the greedy choice → Show that the rest of the problem has the same form → Work out the running time
Put in order: Building a Huffman code::Count the frequency of each symbol → Put one single-node tree for each symbol in a priority queue → Remove the two trees with the lowest frequencies → Join them and insert the new tree → Repeat until one tree is left → Label the branches 0 and 1 and read off the code words

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
