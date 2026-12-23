---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 19
page: "questions"
tags: ["oc/ch19", "oc/questions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 19"]]})
```

> [!tabs]
> [[19 Source Notes|Source]] [[19 Simple Notes|Simple]] [[19 Derivations|Proofs]] [[19 Flashcards|Flashcards]] **Questions** [[19 Exam Paper|Paper]] [[19 Definitions|Defs]] [[19 Equations|Eqns]] [[18 Practice Questions|◀ 18]] [[20 Practice Questions|20 ▶]]

# 19 · Practice Questions

> [!lede]
> 26 questions for chapter 19

> [!about]- How this page works
> 16 written questions (short answers, proofs, explain-why, true or false) and 10 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 19})
```

> [!list]- Show all 26 questions as one long list (for searching or printing)
> ### Question 19-1
> Show that $P \rightarrow Q$ and $\neg P \lor Q$ are logically equivalent. [3]
>
> > [!mine]- Mark scheme
> > - list all four combinations of truth values of P and Q ✓
> > - both formulas are false only when P is true and Q is false ✓
> > - both are true in the other three rows, so they agree in every row ✓
>
>
> ### Question 19-2
> State what it means for a relation to be reflexive, symmetric and transitive. [3]
>
> > [!mine]- Mark scheme
> > - reflexive: every element is related to itself ✓
> > - symmetric: if a is related to b then b is related to a ✓
> > - transitive: if a is related to b and b to c then a is related to c ✓
>
>
> ### Question 19-3
> Compare an equivalence relation with a partial order. [3]
>
> > [!mine]- Mark scheme
> > - both are reflexive and transitive ✓
> > - an equivalence relation is symmetric and a partial order is antisymmetric ✓
> > - an equivalence relation gives a partition into classes while a partial order ranks elements ✓
>
>
> ### Question 19-4
> Explain why no lossless compression algorithm can shorten every file of n bits. [3]
>
> > [!mine]- Mark scheme
> > - there are $2^n$ files of n bits ✓
> > - there are only $2^n - 1$ shorter files, counting all lengths from 0 to n - 1 ✓
> > - the function must be injective to be reversible, so not every file can map to a shorter one ✓
>
>
> ### Question 19-5
> Why is an implication with a false hypothesis counted as true? [2]
>
> > [!mine]- Model answer
> > The implication only makes a claim about cases where the hypothesis holds. If it does not hold, the claim cannot be broken.
>
>
> ### Question 19-6
> Why does the order of quantifiers matter? [2]
>
> > [!mine]- Model answer
> > In "for every x there is a y", y may be chosen after seeing x, so it can depend on x. In "there is a y for every x", one fixed y must work for all x.
>
>
> ### Question 19-7
> Why must any hash function from a large set to a smaller set have collisions? [2]
>
> > [!mine]- Model answer
> > An injective function needs a codomain at least as large as its domain. With fewer outputs than inputs, two inputs must share an output.
>
>
> ### Question 19-8
> Why do the classes of an equivalence relation never partly overlap? [3]
>
> > [!mine]- Model answer
> > If two classes share an element, symmetry and transitivity relate every element of one to every element of the other. The two classes are then the same.
>
>
> ### Question 19-9
> Why are there problems that no program can solve? [2]
>
> > [!mine]- Model answer
> > Programs are finite strings, so there are countably many. Functions from the naturals to 0 and 1 are uncountable, so some have no program.
>
>
> ### Question 19-10
> True or false? If P is false, then P implies Q is true whatever Q is. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** It is vacuously true.
>
>
> ### Question 19-11
> True or false? A relation cannot be both symmetric and antisymmetric. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Equality is both.
>
>
> ### Question 19-12
> True or false? $\exists y\, \forall x\, (y \ge x)$ is true over the integers. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It claims a largest integer. The version with the quantifiers swapped is true.
>
>
> ### Question 19-13
> True or false? The empty set is a subset of every set. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** There is no element of the empty set that could be missing from the other set.
>
>
> ### Question 19-14
> True or false? Every total order is a partial order. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** A total order is a partial order in which every pair is comparable.
>
>
> ### Question 19-15
> True or false? A symmetric and transitive relation is always reflexive. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** The empty relation on a non-empty set is symmetric and transitive but not reflexive.
>
>
> ### Question 19-16
> True or false? There are as many even natural numbers as natural numbers. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Doubling is a bijection between them.
>
>
> ### Question 19-17
> The truth table of $R \rightarrow (P \rightarrow Q)$ has 8 rows. In how many of them is the formula true? [3]
>
> > [!mine]- Worked answer
> > $P \rightarrow Q$ is true in 3 of the 4 rows for P and Q.
> > Take R = true and R = false in turn: true rows when R is true: 3 and true rows when R is false: 4.
> > The formula is true in 7 rows.
> > **Answer: $7$**
>
>
> ### Question 19-18
> $A = \{1, 2, 5, 7, 9\}$, $B = \{3, 4, 7, 8\}$ and $C = \{2, 4, 6, 7, 10, 12\}$. List the members of $A \setminus (B \cap C)$ in ascending order. [2]
>
> > [!mine]- Worked answer
> > $B \cap C = \{4, 7\}$.
> > $A \setminus (B \cap C) = \{1, 2, 5, 9\}$.
> > **Answer: $\texttt{1,\ 2,\ 5,\ 9}$**
>
>
> ### Question 19-19
> $\lvert A \rvert = 3$ and $\lvert B \rvert = 4$. How many different functions are there from A to B? [2]
>
> > [!mine]- Worked answer
> > Each of the 3 elements of A can go to any of 4 elements of B.
> > $4^3 = 64$.
> > **Answer: $64$**
>
>
> ### Question 19-20
> On the set of integers from 0 to 24, let a R b when a - b is a multiple of 5. List the equivalence class of 16 in ascending order. [2]
>
> > [!mine]- Worked answer
> > The remainder on division by 5 is 1.
> > Start at 1 and add 5 each time.
> > The class is 1, 6, 11, 16, 21.
> > **Answer: $\texttt{1,\ 6,\ 11,\ 16,\ 21}$**
>
>
> ### Question 19-21
> R is the relation {(1, 4), (2, 4), (3, 2)} on the integers from 1 to 4. How many pairs are in its transitive closure? Count pairs such as (1, 1) if they are in it. [4]
>
> > [!mine]- Worked answer
> > (a, b) is in the closure when b can be reached from a in one or more steps.
> > From 1 you can reach 4.
> > From 2 you can reach 4.
> > From 3 you can reach 2, 4.
> > From 4 you can reach nothing.
> > There are 4 pairs.
> > **Answer: $4$**
>
>
> ### Question 19-22
> The truth table of $(P \rightarrow Q) \rightarrow R$ has 8 rows. In how many of them is the formula true? [3]
>
> > [!mine]- Worked answer
> > $P \rightarrow Q$ is true in 3 of the 4 rows for P and Q.
> > Take R = true and R = false in turn: true rows when R is true: 4 and true rows when R is false: 1.
> > The formula is true in 5 rows.
> > **Answer: $5$**
>
>
> ### Question 19-23
> $A = \{3, 6, 7, 9, 11\}$, $B = \{2, 3, 4, 5, 8, 9\}$ and $C = \{5, 6, 10, 11\}$. List the members of $(A \cup B) \setminus C$ in ascending order. [2]
>
> > [!mine]- Worked answer
> > $A \cup B = \{2, 3, 4, 5, 6, 7, 8, 9, 11\}$.
> > $(A \cup B) \setminus C = \{2, 3, 4, 7, 8, 9\}$.
> > **Answer: $\texttt{2,\ 3,\ 4,\ 7,\ 8,\ 9}$**
>
>
> ### Question 19-24
> $\lvert A \rvert = 3$ and $\lvert B \rvert = 4$. How many different functions are there from A to B? [2]
>
> > [!mine]- Worked answer
> > Each of the 3 elements of A can go to any of 4 elements of B.
> > $4^3 = 64$.
> > **Answer: $64$**
>
>
> ### Question 19-25
> On the set of integers from 0 to 17, let a R b when a - b is a multiple of 5. List the equivalence class of 7 in ascending order. [2]
>
> > [!mine]- Worked answer
> > The remainder on division by 5 is 2.
> > Start at 2 and add 5 each time.
> > The class is 2, 7, 12, 17.
> > **Answer: $\texttt{2,\ 7,\ 12,\ 17}$**
>
>
> ### Question 19-26
> R is the relation {(1, 2), (1, 5), (2, 5), (3, 4), (5, 3)} on the integers from 1 to 5. How many pairs are in its transitive closure? Count pairs such as (1, 1) if they are in it. [4]
>
> > [!mine]- Worked answer
> > (a, b) is in the closure when b can be reached from a in one or more steps.
> > From 1 you can reach 2, 3, 4, 5.
> > From 2 you can reach 3, 4, 5.
> > From 3 you can reach 4.
> > From 4 you can reach nothing.
> > From 5 you can reach 3, 4.
> > There are 10 pairs.
> > **Answer: $10$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
