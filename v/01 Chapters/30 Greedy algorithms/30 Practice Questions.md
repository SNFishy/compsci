---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 30
page: "questions"
tags: ["oc/ch30", "oc/questions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 30"]]})
```

> [!tabs]
> [[30 Source Notes|Source]] [[30 Simple Notes|Simple]] [[30 Derivations|Proofs]] [[30 Flashcards|Flashcards]] **Questions** [[30 Exam Paper|Paper]] [[30 Definitions|Defs]] [[30 Equations|Eqns]] [[29 Practice Questions|◀ 29]] [[31 Practice Questions|31 ▶]]

# 30 · Practice Questions

> [!lede]
> 28 questions for chapter 30

> [!about]- How this page works
> 16 written questions (short answers, proofs, explain-why, true or false) and 12 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 30})
```

> [!list]- Show all 28 questions as one long list (for searching or printing)
> ### Question 30-1
> Explain, with an example, why a greedy algorithm may fail to find the best solution. [3]
>
> > [!mine]- Mark scheme
> > - It takes the locally best choice without looking ahead ✓
> > - It cannot change that choice later ✓
> > - For example, with coins 1, 3 and 4 it makes 6 from 4 + 1 + 1 when 3 + 3 uses fewer coins ✓
>
>
> ### Question 30-2
> Describe how Huffman's algorithm builds a code tree. [4]
>
> > [!mine]- Mark scheme
> > - Make a one-node tree for each symbol with its frequency ✓
> > - Remove the two trees with the smallest frequencies ✓
> > - Join them under a new node whose frequency is their sum and put it back ✓
> > - Repeat until one tree remains, then read codes from the branches ✓
>
>
> ### Question 30-3
> Compare the fractional and 0/1 knapsack problems. [3]
>
> > [!mine]- Mark scheme
> > - In the fractional problem items may be divided but in the 0/1 problem they must be taken whole ✓
> > - The ratio rule is optimal for the fractional problem ✓
> > - The 0/1 problem needs another method such as dynamic programming ✓
>
>
> ### Question 30-4
> State the earliest-finish-time algorithm for interval scheduling and its running time. [3]
>
> > [!mine]- Mark scheme
> > - Sort the requests by finish time ✓
> > - Go through them and accept each one that starts no earlier than the last accepted finish ✓
> > - It takes O(n log n) time because of the sort ✓
>
>
> ### Question 30-5
> Why does choosing the earliest finish time work for interval scheduling? [2]
>
> > [!mine]- Model answer
> > It leaves the resource free as early as possible, so any request that fits after another choice also fits after this one.
>
>
> ### Question 30-6
> Why is one counterexample enough to reject a greedy rule? [2]
>
> > [!mine]- Model answer
> > The claim is that the rule is optimal for every input, so one input where it is not makes the claim false.
>
>
> ### Question 30-7
> Why must the two rarest symbols be siblings in some optimal code tree? [3]
>
> > [!mine]- Model answer
> > Two sibling leaves are at the greatest depth. Swapping the rarest symbols into those places does not raise the cost, because rare symbols should have the longest codes.
>
>
> ### Question 30-8
> Why does the ratio rule fail for the 0/1 knapsack? [2]
>
> > [!mine]- Model answer
> > Taking the item with the best ratio can leave space that no other item fits, and an item cannot be cut to fill it.
>
>
> ### Question 30-9
> Why is a prefix-free code easy to decode? [2]
>
> > [!mine]- Model answer
> > As soon as the bits read match a code word, no longer word can begin with them, so the symbol is certain.
>
>
> ### Question 30-10
> True or false? A greedy algorithm may undo an earlier choice if a better one appears. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Choices are final. Methods that undo choices are called backtracking.
>
>
> ### Question 30-11
> True or false? Huffman coding gives the smallest total length of any prefix-free code for the given frequencies. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** This is proved with an exchange argument and induction.
>
>
> ### Question 30-12
> True or false? The most frequent symbol in a Huffman code always gets a 1-bit code word. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** With four equal frequencies, for example, every code word has 2 bits.
>
>
> ### Question 30-13
> True or false? Largest-coin-first gives the fewest coins for every set of coins that includes 1. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It fails for coins 1, 3 and 4 with the amount 6.
>
>
> ### Question 30-14
> True or false? If a greedy rule passes a thousand random tests, it is proved correct. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Tests can only find errors. A proof must cover every input.
>
>
> ### Question 30-15
> True or false? Sorting by value per weight solves the fractional knapsack problem. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Weight can always be moved from a poorer item to a richer one.
>
>
> ### Question 30-16
> True or false? Kruskal's algorithm is greedy. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** It always takes the lightest edge that does not make a cycle and never removes it.
>
>
> ### Question 30-17
> Requests for a room are given as (start, finish): (13, 20), (16, 22), (3, 9), (4, 8), (11, 18), (5, 12). A request may start exactly when another ends. The earliest-finish-time algorithm is used. Give the finish times of the accepted requests in order, separated by commas. [3]
>
> > [!mine]- Worked answer
> > Consider the requests in order of finish time.
> > Accept (4, 8).
> > Reject (3, 9), which starts before 8.
> > Reject (5, 12), which starts before 8.
> > Accept (11, 18).
> > Reject (13, 20), which starts before 18.
> > Reject (16, 22), which starts before 18.
> > The finish times are 8, 18.
> > **Answer: $\texttt{8,\ 18}$**
>
>
> ### Question 30-18
> The symbols A, B, C, D, E, F occur 18, 28, 17, 5, 14, 8 times in a message (in that order). How many bits does the message need with a Huffman code (not counting the code table)? [4]
>
> > [!mine]- Worked answer
> > Join 5 and 8 to get 13.
> > Join 13 and 14 to get 27.
> > Join 17 and 18 to get 35.
> > Join 27 and 28 to get 55.
> > Join 35 and 55 to get 90.
> > The total is the sum of the merged frequencies, 220 bits.
> > **Answer: $220$**
>
>
> ### Question 30-19
> A machine has coins of 1, 7, 13. It pays 38 by always using the largest coin that fits. How many more coins does it use than the best possible payment? (Answer 0 if it is already the best.) [4]
>
> > [!mine]- Worked answer
> > Largest first gives 13, 13, 7, 1, 1, 1, 1, 1, which is 8 coins.
> > The best possible payment uses 8 coins.
> > The difference is 0.
> > **Answer: $0$**
>
>
> ### Question 30-20
> A bag holds 8 kg. The goods can be divided: A has 7 kg worth 56 in total, B has 2 kg worth 18 in total, C has 8 kg worth 80 in total. What is the greatest total value that fits? [4]
>
> > [!mine]- Worked answer
> > Take items in decreasing order of value per kilogram: C 10, B 9, A 8.
> > Take 8 kg of C, worth 80.
> > The total value is 80.
> > **Answer: $80$**
>
>
> ### Question 30-21
> One machine runs these jobs from time 0 without gaps, given as (length, deadline): (4, 13), (6, 16), (6, 17), (3, 6). The lateness of a job is its finish time minus its deadline, or 0 if it is not late. What is the smallest possible value of the largest lateness? [4]
>
> > [!mine]- Worked answer
> > Run the jobs in order of deadline.
> > The job with deadline 6 finishes at 3, so its lateness is 0.
> > The job with deadline 13 finishes at 7, so its lateness is 0.
> > The job with deadline 16 finishes at 13, so its lateness is 0.
> > The job with deadline 17 finishes at 19, so its lateness is 2.
> > The largest lateness is 2.
> > **Answer: $2$**
>
>
> ### Question 30-22
> Requests for a room are given as (start, finish): (6, 11), (10, 17), (3, 10), (13, 19), (6, 7), (9, 14), (11, 18), (14, 15). A request may start exactly when another ends. The earliest-finish-time algorithm is used. Give the finish times of the accepted requests in order, separated by commas. [3]
>
> > [!mine]- Worked answer
> > Consider the requests in order of finish time.
> > Accept (6, 7).
> > Reject (3, 10), which starts before 7.
> > Reject (6, 11), which starts before 7.
> > Accept (9, 14).
> > Accept (14, 15).
> > Reject (10, 17), which starts before 15.
> > Reject (11, 18), which starts before 15.
> > Reject (13, 19), which starts before 15.
> > The finish times are 7, 14, 15.
> > **Answer: $\texttt{7,\ 14,\ 15}$**
>
>
> ### Question 30-23
> The symbols A, B, C, D occur 1, 1, 18, 15 times in a message (in that order). How many bits does the message need with a Huffman code (not counting the code table)? [4]
>
> > [!mine]- Worked answer
> > Join 1 and 1 to get 2.
> > Join 2 and 15 to get 17.
> > Join 17 and 18 to get 35.
> > The total is the sum of the merged frequencies, 54 bits.
> > **Answer: $54$**
>
>
> ### Question 30-24
> A machine has coins of 1, 5, 12. It pays 31 by always using the largest coin that fits. How many more coins does it use than the best possible payment? (Answer 0 if it is already the best.) [4]
>
> > [!mine]- Worked answer
> > Largest first gives 12, 12, 5, 1, 1, which is 5 coins.
> > The best possible payment uses 5 coins.
> > The difference is 0.
> > **Answer: $0$**
>
>
> ### Question 30-25
> A bag holds 25 kg. The goods can be divided: A has 4 kg worth 16 in total, B has 10 kg worth 70 in total, C has 11 kg worth 88 in total, D has 2 kg worth 22 in total. What is the greatest total value that fits? [4]
>
> > [!mine]- Worked answer
> > Take items in decreasing order of value per kilogram: D 11, C 8, B 7, A 4.
> > Take 2 kg of D, worth 22.
> > Take 11 kg of C, worth 88.
> > Take 10 kg of B, worth 70.
> > Take 2 kg of A, worth 8.
> > The total value is 188.
> > **Answer: $188$**
>
>
> ### Question 30-26
> One machine runs these jobs from time 0 without gaps, given as (length, deadline): (5, 9), (6, 12), (5, 4), (6, 16), (4, 7). The lateness of a job is its finish time minus its deadline, or 0 if it is not late. What is the smallest possible value of the largest lateness? [4]
>
> > [!mine]- Worked answer
> > Run the jobs in order of deadline.
> > The job with deadline 4 finishes at 5, so its lateness is 1.
> > The job with deadline 7 finishes at 9, so its lateness is 2.
> > The job with deadline 9 finishes at 14, so its lateness is 5.
> > The job with deadline 12 finishes at 20, so its lateness is 8.
> > The job with deadline 16 finishes at 26, so its lateness is 10.
> > The largest lateness is 10.
> > **Answer: $10$**
>
>
> ### Question 30-27
> Requests for a room are given as (start, finish): (1, 5), (3, 7), (11, 12), (2, 9), (5, 10), (13, 19). A request may start exactly when another ends. The earliest-finish-time algorithm is used. Give the finish times of the accepted requests in order, separated by commas. [3]
>
> > [!mine]- Worked answer
> > Consider the requests in order of finish time.
> > Accept (1, 5).
> > Reject (3, 7), which starts before 5.
> > Reject (2, 9), which starts before 5.
> > Accept (5, 10).
> > Accept (11, 12).
> > Accept (13, 19).
> > The finish times are 5, 10, 12, 19.
> > **Answer: $\texttt{5,\ 10,\ 12,\ 19}$**
>
>
> ### Question 30-28
> The symbols A, B, C, D occur 15, 5, 13, 29 times in a message (in that order). How many bits does the message need with a Huffman code (not counting the code table)? [4]
>
> > [!mine]- Worked answer
> > Join 5 and 13 to get 18.
> > Join 15 and 18 to get 33.
> > Join 29 and 33 to get 62.
> > The total is the sum of the merged frequencies, 113 bits.
> > **Answer: $113$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
