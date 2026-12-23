---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 1
page: "questions"
tags: ["oc/ch01", "oc/questions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 1"]]})
```

> [!tabs]
> [[01 Source Notes|Source]] [[01 Simple Notes|Simple]] [[01 Derivations|Proofs]] [[01 Flashcards|Flashcards]] **Questions** [[01 Exam Paper|Paper]] [[01 Definitions|Defs]] [[01 Equations|Eqns]] [[02 Practice Questions|2 ▶]]

# 1 · Practice Questions

> [!lede]
> 29 questions for chapter 1

> [!about]- How this page works
> 15 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 1})
```

> [!list]- Show all 29 questions as one long list (for searching or printing)
> ### Question 1-1
> State the most suitable data type for each of: the number of goals scored, whether a door is locked, the mean height of a class. [3]
>
> > [!mine]- Mark scheme
> > - Goals: integer ✓
> > - Door locked: Boolean ✓
> > - Mean height: real (float) ✓
>
>
> ### Question 1-2
> Compare definite and indefinite iteration. [3]
>
> > [!mine]- Mark scheme
> > - Definite iteration repeats a number of times known before the loop starts ✓
> > - Indefinite iteration repeats until a condition changes, so the count is not known in advance ✓
> > - Definite uses a FOR loop while indefinite uses a WHILE or REPEAT loop ✓
>
>
> ### Question 1-3
> Explain the difference between validation and verification, giving an example of each. [4]
>
> > [!mine]- Mark scheme
> > - Validation checks that data is sensible or follows rules ✓
> > - Example: a range check on an age ✓
> > - Verification checks that data has been entered or copied accurately ✓
> > - Example: typing a new password twice ✓
>
>
> ### Question 1-4
> Describe what happens when Python evaluates `int("12a")` inside a `try` block that has a matching `except ValueError`. [2]
>
> > [!mine]- Mark scheme
> > - The cast fails and a ValueError exception is raised ✓
> > - Control passes to the except block, so the program carries on instead of crashing ✓
>
>
> ### Question 1-5
> Why should a named constant be used instead of writing the value throughout the code? [2]
>
> > [!mine]- Model answer
> > The name explains what the value means, and if the value changes it only has to be edited in one place, which reduces errors.
>
>
> ### Question 1-6
> Why must a number typed by the user be cast before it is used in a calculation? [2]
>
> > [!mine]- Model answer
> > `input()` returns a string, so arithmetic would fail or would join the text together instead of adding.
>
>
> ### Question 1-7
> Why should a running maximum start at the first item of the list rather than at 0? [2]
>
> > [!mine]- Model answer
> > If every item is negative, no item is larger than 0, so the program would wrongly report 0.
>
>
> ### Question 1-8
> Why does the order of branches in an if-elif chain matter? [2]
>
> > [!mine]- Model answer
> > Only the first true branch is run, so a wide condition placed first can catch values that were meant for a later branch.
>
>
> ### Question 1-9
> True or false? In Python, `6 / 3` gives the float `2.0`. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** `/` always gives a float; use `//` for an integer result.
>
>
> ### Question 1-10
> True or false? A `while` loop always runs its body at least once. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** The condition is tested first, so the body may run zero times.
>
>
> ### Question 1-11
> True or false? Validation proves that the data entered is correct. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It only shows the data is sensible. A wrong but reasonable age still passes.
>
>
> ### Question 1-12
> True or false? Strings in Python can be changed one character at a time by assignment. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Strings are immutable, so a new string has to be built.
>
>
> ### Question 1-13
> True or false? `range(5)` produces five values. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** The values are 0, 1, 2, 3 and 4.
>
>
> ### Question 1-14
> True or false? If `x` is 0, evaluating `x != 0 and 10 / x > 1` causes a division error. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** The first part is False, so short-circuit evaluation skips the division.
>
>
> ### Question 1-15
> True or false? A nested loop with 4 outer passes and 5 inner passes runs the inner body 20 times. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** The inner loop runs in full on every outer pass: $4 \times 5 = 20$.
>
>
> ### Question 1-16
> A journey is recorded as 432 minutes. Using DIV and MOD with 60, give the number of whole hours and the minutes left over, in that order, separated by a comma. [2]
>
> > [!mine]- Worked answer
> > $432 \operatorname{DIV} 60 = 7$, because $7 \times 60 = 420$.
> > $432 \operatorname{MOD} 60 = 432 - 420 = 12$.
> > The answer is 7, 12.
> > **Answer: $\texttt{7,\ 12}$**
>
>
> ### Question 1-17
>
> ```python
> n = 8364
> print(n // 10 % 10)
> ```
>
> What is output? [2]
>
> > [!mine]- Worked answer
> > `//` gives the whole-number quotient and `%` gives the remainder.
> > The expression removes the units digit, then takes the next one.
> > The output is 6.
> > **Answer: $6$**
>
>
> ### Question 1-18
>
> ```python
> total = 0
> for i in range(1, 4, 1):
>     total = total + 10 - i
> print(total)
> ```
>
> What is output? [3]
>
> > [!mine]- Worked answer
> > `i` takes the values 1, 2, 3.
> > The amounts added are 9, 8, 7.
> > The output is 24.
> > **Answer: $24$**
>
>
> ### Question 1-19
>
> ```python
> x = 1
> n = 0
> while x < 272:
>     x = x * 2 + 4
>     n = n + 1
> print(n, x)
> ```
>
> Give the two values output, in order, separated by a comma. [3]
>
> > [!mine]- Worked answer
> > The loop runs while x is less than 272.
> > x takes the values 1, 6, 16, 36, 76, 156, 316.
> > There were 6 passes, so the output is 6, 316.
> > **Answer: $\texttt{6,\ 316}$**
>
>
> ### Question 1-20
>
> ```python
> c = 0
> for i in range(7):
>     for j in range(2):
>         c = c + 1
> print(c)
> ```
>
> What is output? [2]
>
> > [!mine]- Worked answer
> > The output is the number of times the inner body runs.
> > The inner loop makes 2, 2, 2, 2, 2, 2, 2 passes for i = 0 to 6.
> > The total is 14.
> > **Answer: $14$**
>
>
> ### Question 1-21
>
> ```python
> w = "PROTOCOL"
> print(w[2:6] + w[3])
> ```
>
> What is output? [2]
>
> > [!mine]- Worked answer
> > Indexing starts at 0, and a slice stops before its second number.
> > `w[2:6]` is `OTOC`.
> > `w[3]` is `T`.
> > The output is `OTOCT`.
> > **Answer: $\texttt{OTOCT}$**
>
>
> ### Question 1-22
>
> ```python
> a, b, c = 3, 13, 5
> if a > b and b > c:
>     print(a - c)
> elif a + b > 20:
>     print(a + b)
> elif c > a or c > b:
>     print(c * 2)
> else:
>     print(0)
> ```
>
> What is output? [2]
>
> > [!mine]- Worked answer
> > `a > b and b > c` is False.
> > `a + b > 20` is False, as a + b = 16.
> > `c > a or c > b` is True.
> > Only the first true branch runs.
> > The output is 10.
> > **Answer: $10$**
>
>
> ### Question 1-23
> x = 4 and y = 6. Is this expression True or False?
>
> `(x + y == 11 or x != y) and y <= 3` [2]
>
> > [!mine]- Worked answer
> > `x + y == 11` is False.
> > `x != y` is True.
> > `y <= 3` is False.
> > Applying brackets, then not, and, or gives False.
> > **Answer: $\texttt{False}$**
>
>
> ### Question 1-24
> A plank is recorded as 58 inches. Using DIV and MOD with 12, give the number of whole feet and the inches left over, in that order, separated by a comma. [2]
>
> > [!mine]- Worked answer
> > $58 \operatorname{DIV} 12 = 4$, because $4 \times 12 = 48$.
> > $58 \operatorname{MOD} 12 = 58 - 48 = 10$.
> > The answer is 4, 10.
> > **Answer: $\texttt{4,\ 10}$**
>
>
> ### Question 1-25
>
> ```python
> n = 4656
> print(n // 100 % 10)
> ```
>
> What is output? [2]
>
> > [!mine]- Worked answer
> > `//` gives the whole-number quotient and `%` gives the remainder.
> > The expression removes two digits, then takes the next one.
> > The output is 6.
> > **Answer: $6$**
>
>
> ### Question 1-26
>
> ```python
> total = 0
> for i in range(4, 16, 3):
>     total = total + i
> print(total)
> ```
>
> What is output? [3]
>
> > [!mine]- Worked answer
> > `i` takes the values 4, 7, 10, 13.
> > The amounts added are 4, 7, 10, 13.
> > The output is 34.
> > **Answer: $34$**
>
>
> ### Question 1-27
>
> ```python
> x = 3
> n = 0
> while x < 121:
>     x = x * 2 + 1
>     n = n + 1
> print(n, x)
> ```
>
> Give the two values output, in order, separated by a comma. [3]
>
> > [!mine]- Worked answer
> > The loop runs while x is less than 121.
> > x takes the values 3, 7, 15, 31, 63, 127.
> > There were 5 passes, so the output is 5, 127.
> > **Answer: $\texttt{5,\ 127}$**
>
>
> ### Question 1-28
>
> ```python
> c = 0
> for i in range(5):
>     for j in range(i + 1):
>         c = c + 1
> print(c)
> ```
>
> What is output? [2]
>
> > [!mine]- Worked answer
> > The output is the number of times the inner body runs.
> > The inner loop makes 1, 2, 3, 4, 5 passes for i = 0 to 4.
> > The total is 15.
> > **Answer: $15$**
>
>
> ### Question 1-29
>
> ```python
> w = "COMPILER"
> print(w[1:6] + w[0])
> ```
>
> What is output? [2]
>
> > [!mine]- Worked answer
> > Indexing starts at 0, and a slice stops before its second number.
> > `w[1:6]` is `OMPIL`.
> > `w[0]` is `C`.
> > The output is `OMPILC`.
> > **Answer: $\texttt{OMPILC}$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
