---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 4
page: "questions"
tags: ["oc/ch04", "oc/questions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 4"]]})
```

> [!tabs]
> [[04 Source Notes|Source]] [[04 Simple Notes|Simple]] [[04 Derivations|Proofs]] [[04 Flashcards|Flashcards]] **Questions** [[04 Exam Paper|Paper]] [[04 Definitions|Defs]] [[04 Equations|Eqns]] [[03 Practice Questions|◀ 3]] [[05 Practice Questions|5 ▶]]

# 4 · Practice Questions

> [!lede]
> 26 questions for chapter 4

> [!about]- How this page works
> 16 written questions (short answers, proofs, explain-why, true or false) and 10 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 4})
```

> [!list]- Show all 26 questions as one long list (for searching or printing)
> ### Question 4-1
> State one example each of a syntax error, a runtime error and a logic error. [3]
>
> > [!mine]- Mark scheme
> > - Syntax: a missing bracket or colon ✓
> > - Runtime: division by zero or an index out of range ✓
> > - Logic: a wrong operator, such as < in place of <= ✓
>
>
> ### Question 4-2
> A cinema allows between 1 and 10 tickets per order. Describe suitable test data, saying what should happen for each. [4]
>
> > [!mine]- Mark scheme
> > - Normal data such as 4 should be accepted ✓
> > - Boundary data 1 and 10 should be accepted ✓
> > - Boundary data 0 and 11 should be rejected ✓
> > - Erroneous data such as "two" or 50 should be rejected ✓
>
>
> ### Question 4-3
> Compare the waterfall and agile approaches. [4]
>
> > [!mine]- Mark scheme
> > - Waterfall completes each stage in order while agile repeats short iterations ✓
> > - Waterfall fixes the requirements at the start while agile lets them change ✓
> > - Users see waterfall products late but see agile versions often ✓
> > - Waterfall produces fuller documentation than agile ✓
>
>
> ### Question 4-4
> Explain the difference between alpha testing and beta testing. [2]
>
> > [!mine]- Mark scheme
> > - Alpha testing is done in-house by the developer's own staff ✓
> > - Beta testing is done by a limited group of real users outside the company on a nearly finished version ✓
>
>
> ### Question 4-5
> Why are logic errors usually harder to find than syntax errors? [2]
>
> > [!mine]- Model answer
> > The program still runs and gives no error message, so the fault is only seen by comparing the output with what was expected.
>
>
> ### Question 4-6
> Why should boundary data be used in testing? [2]
>
> > [!mine]- Model answer
> > Errors in comparisons, such as using < instead of <=, only show up at or next to the limits.
>
>
> ### Question 4-7
> Why is the waterfall model unsuitable when requirements keep changing? [2]
>
> > [!mine]- Model answer
> > Each stage is finished before the next, so going back to change an early decision is slow and expensive.
>
>
> ### Question 4-8
> Why is beta testing useful even after thorough alpha testing? [2]
>
> > [!mine]- Model answer
> > Real users have different hardware and use the software in ways that the developers did not expect.
>
>
> ### Question 4-9
> Why can testing never prove that a program has no faults? [2]
>
> > [!mine]- Model answer
> > There are too many possible inputs and paths to try them all, so an untested one could still fail.
>
>
> ### Question 4-10
> True or false? A program with a syntax error can still run up to the end and give a wrong answer. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Code with a syntax error cannot be translated, so in Python the file does not start running at all.
>
>
> ### Question 4-11
> True or false? Boundary data should include values just inside and just outside the limits. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** This is where comparison mistakes are revealed.
>
>
> ### Question 4-12
> True or false? Black-box tests are designed from the specification. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** The tester does not need to see the code.
>
>
> ### Question 4-13
> True or false? In agile development the user sees the product only at the end. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Working versions are shown frequently.
>
>
> ### Question 4-14
> True or false? The spiral model includes risk analysis in every cycle. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** That is its main feature and suits high-risk projects.
>
>
> ### Question 4-15
> True or false? If all tests pass, the program is proved correct. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Testing covers only some inputs, so faults may remain.
>
>
> ### Question 4-16
> True or false? A trace table can be used to work out the purpose of an algorithm. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Following the variables often shows what the final result means.
>
>
> ### Question 4-17
> A program accepts a quantity as a whole number from 23 to 109 inclusive. List the four boundary test values (each limit, and the value just outside it) in ascending order, separated by commas. [2]
>
> > [!mine]- Worked answer
> > The limits 23 and 109 should be accepted.
> > The values just outside, 22 and 110, should be rejected.
> > In order: 22, 23, 109, 110.
> > **Answer: $\texttt{22,\ 23,\ 109,\ 110}$**
>
>
> ### Question 4-18
> Trace this program.
> ```python
> a = 33
> b = 2
> c = 0
> while a >= b:
>     a = a - b
>     c = c + 1
>     b = b + 1
> print(a, b, c)
> ```
>
> Give the three values output, in order, separated by commas. [4]
>
> > [!mine]- Worked answer
> > Pass 1: a = 31, b = 3, c = 1.
> > Pass 2: a = 28, b = 4, c = 2.
> > Pass 3: a = 24, b = 5, c = 3.
> > Pass 4: a = 19, b = 6, c = 4.
> > Pass 5: a = 13, b = 7, c = 5.
> > Pass 6: a = 6, b = 8, c = 6.
> > The condition is now false, so the output is 6, 8, 6.
> > **Answer: $\texttt{6,\ 8,\ 6}$**
>
>
> ### Question 4-19
> Trace this program.
> ```python
> a = [10, 36, 32, 9, 20, 3]
> m = 0
> c = 0
> for x in a:
>     if x < 12:
>         m = m + x
>         c = c + 1
> print(m, c)
> ```
>
> Give the two values output, in order, separated by a comma. [3]
>
> > [!mine]- Worked answer
> > m is the total and c the number of items below 12.
> > Work along the list, updating m and c only when the condition is true.
> > The output is 22, 3.
> > **Answer: $\texttt{22,\ 3}$**
>
>
> ### Question 4-20
> A subroutine contains 11 independent IF...ELSE statements, one after another and none nested. How many different paths are there through it? [2]
>
> > [!mine]- Worked answer
> > Each decision doubles the number of paths.
> > $2^{11} = 2048$.
> > **Answer: $2{,}048$**
>
>
> ### Question 4-21
> This program should add all the whole numbers from 3 to 15 inclusive, but it has a logic error.
> ```python
> total = 0
> i = 3
> while i < 15:
>     total = total + i
>     i = i + 1
> print(total)
> ```
>
> By how much is the output too small? [2]
>
> > [!mine]- Worked answer
> > The loop stops when i reaches 15, so 15 is never added.
> > The output is 102, but the right total is 117.
> > It is too small by 15.
> > **Answer: $15$**
>
>
> ### Question 4-22
> A program accepts a quantity as a whole number from 36 to 121 inclusive. List the four boundary test values (each limit, and the value just outside it) in ascending order, separated by commas. [2]
>
> > [!mine]- Worked answer
> > The limits 36 and 121 should be accepted.
> > The values just outside, 35 and 122, should be rejected.
> > In order: 35, 36, 121, 122.
> > **Answer: $\texttt{35,\ 36,\ 121,\ 122}$**
>
>
> ### Question 4-23
> Trace this program.
> ```python
> a = 54
> b = 2
> c = 0
> while a >= b:
>     a = a - b
>     c = c + 1
>     b = b + 1
> print(a, b, c)
> ```
>
> Give the three values output, in order, separated by commas. [4]
>
> > [!mine]- Worked answer
> > Pass 1: a = 52, b = 3, c = 1.
> > Pass 2: a = 49, b = 4, c = 2.
> > Pass 3: a = 45, b = 5, c = 3.
> > Pass 4: a = 40, b = 6, c = 4.
> > Pass 5: a = 34, b = 7, c = 5.
> > Pass 6: a = 27, b = 8, c = 6.
> > Pass 7: a = 19, b = 9, c = 7.
> > Pass 8: a = 10, b = 10, c = 8.
> > Pass 9: a = 0, b = 11, c = 9.
> > The condition is now false, so the output is 0, 11, 9.
> > **Answer: $\texttt{0,\ 11,\ 9}$**
>
>
> ### Question 4-24
> Trace this program.
> ```python
> a = [13, 1, 29, 5, 11, 30]
> m = a[0]
> c = 0
> for x in a:
>     if x > m:
>         m = x
>         c = c + 1
> print(m, c)
> ```
>
> Give the two values output, in order, separated by a comma. [3]
>
> > [!mine]- Worked answer
> > m is the largest item so far and c counts how many times it is replaced.
> > Work along the list, updating m and c only when the condition is true.
> > The output is 30, 2.
> > **Answer: $\texttt{30,\ 2}$**
>
>
> ### Question 4-25
> A subroutine asks 7 independent yes/no questions one after another. Testing one path takes 8 seconds. How many seconds would it take to test every path once? [2]
>
> > [!mine]- Worked answer
> > There are $2^{7} = 128$ paths.
> > $128 \times 8 = 1024$ seconds.
> > **Answer: $1{,}024$**
>
>
> ### Question 4-26
> This program should add all the whole numbers from 2 to 16 inclusive, but it has a logic error.
> ```python
> total = 0
> i = 2
> while i < 16:
>     total = total + i
>     i = i + 1
> print(total)
> ```
>
> By how much is the output too small? [2]
>
> > [!mine]- Worked answer
> > The loop stops when i reaches 16, so 16 is never added.
> > The output is 119, but the right total is 135.
> > It is too small by 16.
> > **Answer: $16$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
