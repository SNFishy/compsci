---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 17
page: "questions"
tags: ["oc/ch17", "oc/questions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 17"]]})
```

> [!tabs]
> [[17 Source Notes|Source]] [[17 Simple Notes|Simple]] [[17 Derivations|Proofs]] [[17 Flashcards|Flashcards]] **Questions** [[17 Exam Paper|Paper]] [[17 Definitions|Defs]] [[17 Equations|Eqns]] [[16 Practice Questions|◀ 16]] [[18 Practice Questions|18 ▶]]

# 17 · Practice Questions

> [!lede]
> 26 questions for chapter 17

> [!about]- How this page works
> 16 written questions (short answers, proofs, explain-why, true or false) and 10 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 17})
```

> [!list]- Show all 26 questions as one long list (for searching or printing)
> ### Question 17-1
> State the components of a Turing machine. [4]
>
> > [!mine]- Mark scheme
> > - a finite set of states ✓
> > - a finite alphabet of symbols ✓
> > - an infinite tape divided into cells ✓
> > - a read/write head that can move along the tape ✓
>
>
> ### Question 17-2
> Explain what a universal Turing machine is and why it matters. [3]
>
> > [!mine]- Mark scheme
> > - it can simulate any other Turing machine ✓
> > - it reads the description of the machine and its input from the tape ✓
> > - it shows that programs can be treated as data, as in a stored program computer ✓
>
>
> ### Question 17-3
> Compare a regular expression with BNF. [3]
>
> > [!mine]- Mark scheme
> > - both describe the valid strings of a language ✓
> > - a regular expression describes only regular languages ✓
> > - BNF can use recursion, so it can also describe nested structures ✓
>
>
> ### Question 17-4
> Describe the set of strings matched by (10)+1? and give one example. [3]
>
> > [!mine]- Mark scheme
> > - one or more copies of 10 ✓
> > - then an optional single 1 ✓
> > - a correct example such as 10 or 1011 or 101 ✓
>
>
> ### Question 17-5
> Explain what is meant by the halting problem being undecidable. [2]
>
> > [!mine]- Mark scheme
> > - the problem asks whether a given program with a given input will stop ✓
> > - no algorithm can give the correct answer for all programs and inputs ✓
>
>
> ### Question 17-6
> Why can no finite state machine check that a string has equal numbers of a's and b's? [2]
>
> > [!mine]- Model answer
> > It would have to remember a count that can grow without limit. It has only a fixed number of states, so it can remember only a limited amount.
>
>
> ### Question 17-7
> Why is a Turing machine more powerful than a finite state machine? [2]
>
> > [!mine]- Model answer
> > It can write to its tape and move back to read it again. The tape gives it unlimited memory.
>
>
> ### Question 17-8
> Why is the universal Turing machine important? [2]
>
> > [!mine]- Model answer
> > It shows that one general machine can carry out any algorithm if it is given a description of it as data. This is the idea behind the stored program computer.
>
>
> ### Question 17-9
> Why does the halting problem matter to programmers? [2]
>
> > [!mine]- Model answer
> > It proves that no tool can check every program for endless loops. More generally, it shows that some problems have no algorithm.
>
>
> ### Question 17-10
> True or false? The regular expression `ab*` matches the string a. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** The star allows zero copies of b.
>
>
> ### Question 17-11
> True or false? A finite state machine can be in two states at the same time in these models. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It is always in exactly one state.
>
>
> ### Question 17-12
> True or false? Every regular language can be described in BNF. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Regular languages are a subset of the context-free languages.
>
>
> ### Question 17-13
> True or false? The halting problem can be solved for some particular programs. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** It is only a single method for all programs that is impossible.
>
>
> ### Question 17-14
> True or false? A Turing machine can do more than any real computer program can, because it is faster. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Speed is not part of the model. Its power comes from unlimited memory, and it can compute what any program can compute.
>
>
> ### Question 17-15
> True or false? Intractable and undecidable mean the same thing. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Intractable problems can be solved but take too long. Undecidable problems have no algorithm at all.
>
>
> ### Question 17-16
> True or false? A Mealy machine must have an accepting state. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Its result is its output, so it does not accept or reject.
>
>
> ### Question 17-17
> A finite state machine starts in S0.
> ```text
> State transitions
> State  Input  Next
> S0     0      S2
> S0     1      S3
> S1     0      S2
> S1     1      S3
> S2     0      S0
> S2     1      S1
> S3     0      S2
> S3     1      S2
> ```
> In which state is it after it has read the input 010000 from left to right? [3]
>
> > [!mine]- Worked answer
> > S0 reads 0: go to S2.
> > S2 reads 1: go to S1.
> > S1 reads 0: go to S2.
> > S2 reads 0: go to S0.
> > S0 reads 0: go to S2.
> > S2 reads 0: go to S0.
> > It ends in S0.
> > **Answer: $\texttt{S0}$**
>
>
> ### Question 17-18
> A Mealy machine starts in S0.
> ```text
> State transitions
> State  Input  Next  Output
> S0     0      S1    0
> S0     1      S1    0
> S1     0      S0    1
> S1     1      S0    0
> ```
> What output does it give for the input 11110? [3]
>
> > [!mine]- Worked answer
> > S0 reads 1: output 0, go to S1.
> > S1 reads 1: output 0, go to S0.
> > S0 reads 1: output 0, go to S1.
> > S1 reads 1: output 0, go to S0.
> > S0 reads 0: output 0, go to S1.
> > The output is 00000.
> > **Answer: $\texttt{00000}$**
>
>
> ### Question 17-19
> A Turing machine starts in state S0 with its head on the leftmost symbol. B means a blank cell, and it stops in state Halt.
> ```text
> Rules
> State  Read  New   Write  Move
> S0     0     S0    0      R
> S0     1     S0    1      R
> S0     B     S1    B      L
> S1     1     S1    0      L
> S1     0     Halt  1      L
> ```
> The tape holds 0110 with blanks on both sides. What is on the tape when the machine stops? Leave out the blanks. [4]
>
> > [!mine]- Worked answer
> > S0 reads 0: write 0, move right, go to S0.
> > S0 reads 1: write 1, move right, go to S0.
> > S0 reads 1: write 1, move right, go to S0.
> > S0 reads 0: write 0, move right, go to S0.
> > S0 reads B: write B, move left, go to S1.
> > S1 reads 0: write 1, move left, go to Halt.
> > The tape holds 0111.
> > **Answer: $\texttt{0111}$**
>
>
> ### Question 17-20
> How many of these strings are matched in full by the regular expression `(aa|b)*`? aaba, abb, bab, aba, aaaa, abba, abbb, bbaa [2]
>
> > [!mine]- Worked answer
> > `*` means zero or more, `+` means one or more, `?` means zero or one, and a bar means either side.
> > The matching strings are aaaa, bbaa.
> > The number of matches is 2.
> > **Answer: $2$**
>
>
> ### Question 17-21
> A finite state machine has 6 states and an alphabet of 4 symbols. How many rows does its complete state transition table need, with one row for each pair of state and input symbol? [1]
>
> > [!mine]- Worked answer
> > Every state needs a transition for every symbol.
> > 6 × 4 = 24 rows.
> > **Answer: $24$**
>
>
> ### Question 17-22
> A finite state machine starts in S0.
> ```text
> State transitions
> State  Input  Next
> S0     0      S1
> S0     1      S0
> S1     0      S0
> S1     1      S2
> S2     0      S1
> S2     1      S0
> ```
> In which state is it after it has read the input 110010 from left to right? [3]
>
> > [!mine]- Worked answer
> > S0 reads 1: go to S0.
> > S0 reads 1: go to S0.
> > S0 reads 0: go to S1.
> > S1 reads 0: go to S0.
> > S0 reads 1: go to S0.
> > S0 reads 0: go to S1.
> > It ends in S1.
> > **Answer: $\texttt{S1}$**
>
>
> ### Question 17-23
> A Mealy machine starts in S0.
> ```text
> State transitions
> State  Input  Next  Output
> S0     0      S1    1
> S0     1      S1    0
> S1     0      S1    0
> S1     1      S0    1
> ```
> What output does it give for the input 11001? [3]
>
> > [!mine]- Worked answer
> > S0 reads 1: output 0, go to S1.
> > S1 reads 1: output 1, go to S0.
> > S0 reads 0: output 1, go to S1.
> > S1 reads 0: output 0, go to S1.
> > S1 reads 1: output 1, go to S0.
> > The output is 01101.
> > **Answer: $\texttt{01101}$**
>
>
> ### Question 17-24
> A Turing machine starts in state S0 with its head on the leftmost symbol. B means a blank cell, and it stops in state Halt.
> ```text
> Rules
> State  Read  New   Write  Move
> S0     0     S0    0      R
> S0     1     S0    1      R
> S0     B     S1    B      L
> S1     1     S1    0      L
> S1     0     Halt  1      L
> ```
> The tape holds 0011 with blanks on both sides. What is on the tape when the machine stops? Leave out the blanks. [4]
>
> > [!mine]- Worked answer
> > S0 reads 0: write 0, move right, go to S0.
> > S0 reads 0: write 0, move right, go to S0.
> > S0 reads 1: write 1, move right, go to S0.
> > S0 reads 1: write 1, move right, go to S0.
> > S0 reads B: write B, move left, go to S1.
> > S1 reads 1: write 0, move left, go to S1.
> > S1 reads 1: write 0, move left, go to S1.
> > S1 reads 0: write 1, move left, go to Halt.
> > The tape holds 0100.
> > **Answer: $\texttt{0100}$**
>
>
> ### Question 17-25
> How many of these strings are matched in full by the regular expression `(xx|y)*`? xyxx, xyyx, yyxy, xxxy, xyyy, xx, xy, yxyy [2]
>
> > [!mine]- Worked answer
> > `*` means zero or more, `+` means one or more, `?` means zero or one, and a bar means either side.
> > The matching strings are xx.
> > The number of matches is 1.
> > **Answer: $1$**
>
>
> ### Question 17-26
> An alphabet has 4 symbols. How many different strings of length exactly 5 can be given to a machine with this alphabet? [2]
>
> > [!mine]- Worked answer
> > There are 4 choices for each of the 5 positions.
> > $4^5 = 1024$ strings.
> > **Answer: $1{,}024$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
