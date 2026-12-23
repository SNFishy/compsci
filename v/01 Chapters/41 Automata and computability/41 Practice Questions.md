---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 41
page: "questions"
tags: ["oc/ch41", "oc/questions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 41"]]})
```

> [!tabs]
> [[41 Source Notes|Source]] [[41 Simple Notes|Simple]] [[41 Derivations|Proofs]] [[41 Flashcards|Flashcards]] **Questions** [[41 Exam Paper|Paper]] [[41 Definitions|Defs]] [[41 Equations|Eqns]] [[40 Practice Questions|◀ 40]] [[42 Practice Questions|42 ▶]]

# 41 · Practice Questions

> [!lede]
> 26 questions for chapter 41

> [!about]- How this page works
> 16 written questions (short answers, proofs, explain-why, true or false) and 10 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 41})
```

> [!list]- Show all 26 questions as one long list (for searching or printing)
> ### Question 41-1
> Describe how a DFA for binary numbers divisible by 5 works. [3]
>
> > [!mine]- Mark scheme
> > - there is one state for each remainder from 0 to 4 ✓
> > - on reading bit b, state r moves to (2r + b) mod 5 ✓
> > - state 0 is both the start and the only accepting state ✓
>
>
> ### Question 41-2
> Compare DFAs and NFAs. [3]
>
> > [!mine]- Mark scheme
> > - a DFA has exactly one move for each state and symbol, while an NFA may have several or none ✓
> > - an NFA accepts if any path accepts ✓
> > - they recognise the same languages, but a DFA may need exponentially more states ✓
>
>
> ### Question 41-3
> Prove that the language of n zeros followed by n ones is not regular. [4]
>
> > [!mine]- Mark scheme
> > - assume it is regular with pumping length p and take p zeros followed by p ones ✓
> > - since xy has length at most p, y is made only of zeros ✓
> > - y has length at least 1, so pumping it changes the number of zeros but not the number of ones ✓
> > - the new string is not in the language, which is a contradiction ✓
>
>
> ### Question 41-4
> State the difference between a decidable and a recognisable language. [2]
>
> > [!mine]- Mark scheme
> > - for a decidable language a machine always halts with yes or no ✓
> > - for a recognisable language a machine accepts the members but may run for ever on other strings ✓
>
>
> ### Question 41-5
> Why can no DFA recognise the strings with equal numbers of 0s followed by 1s? [3]
>
> > [!mine]- Model answer
> > It has a fixed number of states, so two different counts of 0s must lead to the same state, and it cannot then tell them apart.
>
>
> ### Question 41-6
> Why does swapping accepting states fail for an NFA? [2]
>
> > [!mine]- Model answer
> > An NFA accepts if any path accepts. After the swap, a string with both an accepting and a rejecting path is accepted by both machines.
>
>
> ### Question 41-7
> Why is the halting problem undecidable? [3]
>
> > [!mine]- Model answer
> > A decider could be used to build a program that does the opposite of the decider's prediction about itself, which is a contradiction.
>
>
> ### Question 41-8
> Why is an ambiguous grammar a problem for a compiler? [2]
>
> > [!mine]- Model answer
> > One expression could have two parse trees with different meanings, so the compiler would not know which result was intended.
>
>
> ### Question 41-9
> Why can no tool find every bug without false alarms? [3]
>
> > [!mine]- Model answer
> > Rice's theorem says that non-trivial facts about program behaviour are undecidable, so a tool must miss some errors or reject some good programs.
>
>
> ### Question 41-10
> True or false? NFAs can recognise languages that DFAs cannot. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** The subset construction turns any NFA into an equivalent DFA.
>
>
> ### Question 41-11
> True or false? Every finite language is regular. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** It is a union of finitely many single strings.
>
>
> ### Question 41-12
> True or false? If a language satisfies the pumping lemma, it is regular. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** The lemma is a necessary condition, not a sufficient one.
>
>
> ### Question 41-13
> True or false? The intersection of two regular languages is regular. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** The product automaton recognises it.
>
>
> ### Question 41-14
> True or false? The intersection of two context-free languages is always context-free. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It can be the language with equal numbers of a, b and c, which is not context-free.
>
>
> ### Question 41-15
> True or false? Every decidable language is recognisable. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** A decider is a recogniser that always halts.
>
>
> ### Question 41-16
> True or false? A subset of a regular language is always regular. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** The set of all strings is regular, and every language is a subset of it.
>
>
> ### Question 41-17
> A DFA has start state 0 and these moves: from 0: on 0 to 2, on 1 to 0; from 1: on 0 to 0, on 1 to 3; from 2: on 0 to 2, on 1 to 3; from 3: on 0 to 1, on 1 to 2. List the states it visits on input 1100001, including the start state. [3]
>
> > [!mine]- Worked answer
> > Start in state 0.
> > Read 1: go to 0.
> > Read 1: go to 0.
> > Read 0: go to 2.
> > Read 0: go to 2.
> > Read 0: go to 2.
> > Read 0: go to 2.
> > Read 1: go to 3.
> > States: 0, 0, 0, 2, 2, 2, 2, 3.
> > **Answer: $\texttt{0,\ 0,\ 0,\ 2,\ 2,\ 2,\ 2,\ 3}$**
>
>
> ### Question 41-18
> A DFA reads a binary number, most significant bit first. Its state is the remainder modulo 11, starting at 0. List the states it visits on input 10111, including the start state. [3]
>
> > [!mine]- Worked answer
> > On bit b, state r goes to (2r + b) mod 11.
> > States: 0, 1, 2, 5, 0, 1.
> > **Answer: $\texttt{0,\ 1,\ 2,\ 5,\ 0,\ 1}$**
>
>
> ### Question 41-19
> An NFA has start state A and these moves: A on 0 to C; A on 1 to A or C; B on 0 to B or C; B on 1 to B; C on 0 to C; C on 1 to B. List, in alphabetical order, all the states it could be in after reading 11101. [3]
>
> > [!mine]- Worked answer
> > Start with the set {A}.
> > After 1: {A, C}.
> > After 11: {A, B, C}.
> > After 111: {A, B, C}.
> > After 1110: {B, C}.
> > After 11101: {B}.
> > Possible states: B.
> > **Answer: $\texttt{B}$**
>
>
> ### Question 41-20
> An NFA has start state A and these moves: A on 0 to B; A on 1 to A; B on 0 to nowhere; B on 1 to C; C on 0 to B or C; C on 1 to C. The subset construction is applied, starting from {A}. How many states can be reached in the DFA? Count the empty set if it is reached. [4]
>
> > [!mine]- Worked answer
> > From each set, collect the moves on 0 and on 1.
> > Sets reached: {A}; {B}; the empty set; {C}; {B, C}.
> > That is 5 states.
> > **Answer: $5$**
>
>
> ### Question 41-21
> How many binary strings of length 3 contain 00? [2]
>
> > [!mine]- Worked answer
> > There are $2^{3}$ = 8 strings of length 3.
> > Examples that fit: 000, 001, 100.
> > Counting them all gives 3.
> > **Answer: $3$**
>
>
> ### Question 41-22
> A DFA has start state 0 and these moves: from 0: on 0 to 2, on 1 to 0; from 1: on 0 to 0, on 1 to 2; from 2: on 0 to 3, on 1 to 1; from 3: on 0 to 0, on 1 to 3. List the states it visits on input 000000, including the start state. [3]
>
> > [!mine]- Worked answer
> > Start in state 0.
> > Read 0: go to 2.
> > Read 0: go to 3.
> > Read 0: go to 0.
> > Read 0: go to 2.
> > Read 0: go to 3.
> > Read 0: go to 0.
> > States: 0, 2, 3, 0, 2, 3, 0.
> > **Answer: $\texttt{0,\ 2,\ 3,\ 0,\ 2,\ 3,\ 0}$**
>
>
> ### Question 41-23
> A DFA reads a binary number, most significant bit first. Its state is the remainder modulo 7, starting at 0. List the states it visits on input 1100010, including the start state. [3]
>
> > [!mine]- Worked answer
> > On bit b, state r goes to (2r + b) mod 7.
> > States: 0, 1, 3, 6, 5, 3, 0, 0.
> > **Answer: $\texttt{0,\ 1,\ 3,\ 6,\ 5,\ 3,\ 0,\ 0}$**
>
>
> ### Question 41-24
> An NFA has start state A and these moves: A on 0 to C; A on 1 to C; B on 0 to A or B; B on 1 to C; C on 0 to A; C on 1 to B. List, in alphabetical order, all the states it could be in after reading 00110. [3]
>
> > [!mine]- Worked answer
> > Start with the set {A}.
> > After 0: {C}.
> > After 00: {A}.
> > After 001: {C}.
> > After 0011: {B}.
> > After 00110: {A, B}.
> > Possible states: A, B.
> > **Answer: $\texttt{A,\ B}$**
>
>
> ### Question 41-25
> An NFA has start state A and these moves: A on 0 to C; A on 1 to C; B on 0 to C; B on 1 to A or C; C on 0 to nowhere; C on 1 to A or B. The subset construction is applied, starting from {A}. How many states can be reached in the DFA? Count the empty set if it is reached. [4]
>
> > [!mine]- Worked answer
> > From each set, collect the moves on 0 and on 1.
> > Sets reached: {A}; {C}; the empty set; {A, B}; {A, C}; {A, B, C}.
> > That is 6 states.
> > **Answer: $6$**
>
>
> ### Question 41-26
> How many binary strings of length 5 start and end with the same symbol? [2]
>
> > [!mine]- Worked answer
> > There are $2^{5}$ = 32 strings of length 5.
> > Examples that fit: 00000, 00010, 00100, 00110 and so on.
> > Counting them all gives 16.
> > **Answer: $16$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
