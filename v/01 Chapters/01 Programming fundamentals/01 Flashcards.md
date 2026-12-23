---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 1
page: "flashcards"
tags: ["oc/ch01", "oc/flashcards"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 1"]]})
```

> [!tabs]
> [[01 Source Notes|Source]] [[01 Simple Notes|Simple]] [[01 Derivations|Proofs]] **Flashcards** [[01 Practice Questions|Questions]] [[01 Exam Paper|Paper]] [[01 Definitions|Defs]] [[01 Equations|Eqns]] [[02 Flashcards|2 ▶]]

# 1 · Flashcards

> [!lede]
> 83 flashcards for chapter 1. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch01/definitions
Define: Variable::A named location in memory whose value can change while the program runs.
Define: Constant::A named value that is set when the program is written and does not change during execution.
Define: Data type::The kind of data a value is, which decides how it is stored and which operations can be used on it.
Define: Casting::Converting a value from one data type to another, for example from string to integer.
Define: Integer division::Division that gives only the whole-number quotient, written DIV or `//`.
Define: Modulus::An operation that gives the remainder after integer division, written MOD or `%`.
Define: Selection::Choosing which block of code to run depending on whether a condition is true.
Define: Definite iteration::Repeating a block of code a number of times that is known before the loop starts.
Define: Indefinite iteration::Repeating a block of code until a condition changes, with the number of repeats not known in advance.
Define: Array::A collection of items of the same type stored under one name and accessed by index.
Define: Concatenation::Joining two strings end to end to make a new string.
Define: Validation::An automatic check that input data is sensible and follows given rules.
Define: Verification::A check that data has been entered or copied accurately.
Define: Exception::An event during execution that interrupts the normal flow of a program, such as division by zero.

## Name the term
#flashcards/oc/ch01/terms
Which term means: A named location in memory whose value can change while the program runs.::Variable
Which term means: A named value that is set when the program is written and does not change during execution.::Constant
Which term means: The kind of data a value is, which decides how it is stored and which operations can be used on it.::Data type
Which term means: Converting a value from one data type to another, for example from string to integer.::Casting
Which term means: Division that gives only the whole-number quotient, written DIV or `//`.::Integer division
Which term means: An operation that gives the remainder after integer division, written MOD or `%`.::Modulus
Which term means: Choosing which block of code to run depending on whether a condition is true.::Selection
Which term means: Repeating a block of code a number of times that is known before the loop starts.::Definite iteration
Which term means: Repeating a block of code until a condition changes, with the number of repeats not known in advance.::Indefinite iteration
Which term means: A collection of items of the same type stored under one name and accessed by index.::Array
Which term means: Joining two strings end to end to make a new string.::Concatenation
Which term means: An automatic check that input data is sensible and follows given rules.::Validation
Which term means: A check that data has been entered or copied accurately.::Verification
Which term means: An event during execution that interrupts the normal flow of a program, such as division by zero.::Exception

## Equations
#flashcards/oc/ch01/equations
State the formula for: Quotient and remainder::$a = (a \operatorname{DIV} b) \times b + (a \operatorname{MOD} b)$
In $a = (a \operatorname{DIV} b) \times b + (a \operatorname{MOD} b)$, what does each symbol mean?::$a$ = number being divided, $b$ = positive whole number you divide by
When do you use: Quotient and remainder?::Use when splitting an amount into units, or to check a DIV and MOD answer.
State the formula for: Values in a range::$N = \left\lceil \frac{b - a}{s} \right\rceil$
In $N = \left\lceil \frac{b - a}{s} \right\rceil$, what does each symbol mean?::$N$ = number of values in `range(a, b, s)`, $a$ = start, $b$ = stop (not included), $s$ = positive step
When do you use: Values in a range?::Use when counting how many times a loop runs, provided the stop is at least the start.
State the formula for: Passes of nested loops::$T = r \times c$
In $T = r \times c$, what does each symbol mean?::$T$ = times the inner body runs, $r$ = passes of the outer loop, $c$ = passes of the inner loop each time
When do you use: Passes of nested loops?::Use for loops where the inner count does not depend on the outer variable.
State the formula for: A triangular nested loop::$\sum_{i=0}^{n-1} i = \frac{n(n-1)}{2}$
In $\sum_{i=0}^{n-1} i = \frac{n(n-1)}{2}$, what does each symbol mean?::$n$ = passes of the outer loop, $i$ = outer loop variable and also the number of inner passes
When do you use: A triangular nested loop?::Use when the inner loop is `for j in range(i)`.

## Key facts
#flashcards/oc/ch01/facts
What does `17 // 5` give?::3, because 5 goes into 17 three whole times.
What does `17 % 5` give?::2, the remainder after taking away 15.
What type does `input()` return in Python?::Always a string.
What are the three basic programming constructs?::Sequence, selection and iteration.
Which values does `range(2, 6)` produce?::2, 3, 4 and 5: the stop value is not included.
What is the index of the last character of a string `s`?::`len(s) - 1`, because indexing starts at 0.
How do you get the last digit of a positive integer n?::`n % 10`.
What is the difference between validation and verification?::Validation checks data is sensible; verification checks it was entered or copied accurately.
What does `int(7.9)` return?::7: the fractional part is removed, not rounded.
What does opening a file in mode `"w"` do to existing content?::It wipes the file; use `"a"` to add to the end.
What is short-circuit evaluation?::Not evaluating the second operand of `and` or `or` when the first already decides the result.

## Explain why
#flashcards/oc/ch01/why
Why should a named constant be used instead of writing the value throughout the code?::The name explains what the value means, and if the value changes it only has to be edited in one place, which reduces errors.
Why must a number typed by the user be cast before it is used in a calculation?::`input()` returns a string, so arithmetic would fail or would join the text together instead of adding.
Why should a running maximum start at the first item of the list rather than at 0?::If every item is negative, no item is larger than 0, so the program would wrongly report 0.
Why does the order of branches in an if-elif chain matter?::Only the first true branch is run, so a wide condition placed first can catch values that were meant for a later branch.

## True or false
#flashcards/oc/ch01/truefalse
True or false: In Python, `6 / 3` gives the float `2.0`.::True. `/` always gives a float; use `//` for an integer result.
True or false: A `while` loop always runs its body at least once.::False. The condition is tested first, so the body may run zero times.
True or false: Validation proves that the data entered is correct.::False. It only shows the data is sensible. A wrong but reasonable age still passes.
True or false: Strings in Python can be changed one character at a time by assignment.::False. Strings are immutable, so a new string has to be built.
True or false: `range(5)` produces five values.::True. The values are 0, 1, 2, 3 and 4.
True or false: If `x` is 0, evaluating `x != 0 and 10 / x > 1` causes a division error.::False. The first part is False, so short-circuit evaluation skips the division.
True or false: A nested loop with 4 outer passes and 5 inner passes runs the inner body 20 times.::True. The inner loop runs in full on every outer pass: $4 \times 5 = 20$.

## Quick questions
#flashcards/oc/ch01/mcq
What is the value of `29 % 6`?::5 ($29 = 4 \times 6 + 5$, so the remainder is 5 and the quotient is 4.)
How many times does the body of `for i in range(3, 11):` run?::8 (The values are 3 to 10, which is $11 - 3 = 8$ values.)
Which loop is guaranteed to run its body at least once?::REPEAT ... UNTIL (The condition is tested at the end, after the body has run.)
What does `"NETWORK"[2:5]` give?::TWO (Index 2 is T, 3 is W and 4 is O. Index 5 is not included.)
Which data type is most suitable for a UK telephone number?::String (A leading 0 would be lost in an integer, and no arithmetic is ever done on it.)
What does `print("4" + "3")` output?::43 (Both values are strings, so `+` concatenates them.)
A program asks for a month and rejects anything outside 1 to 12. What is this?::A range check (A range check tests that a value lies between a lower and an upper limit.)
What is the value of `not (3 > 2) or 5 == 5`?::True (`not True` is False, and `False or True` is True.)

## Cause and effect
#flashcards/oc/ch01/cause
What does this lead to: The variable in a `while` condition is never changed inside the loop?::The condition stays true and the loop never ends.
What does this lead to: An index equal to the length of the list is used?::A runtime error occurs because the last valid index is one less than the length.
What does this lead to: A file is opened in write mode instead of append mode?::The existing contents are lost.
What does this lead to: Two numbers typed by the user are added without casting?::The strings are joined, so 2 and 3 give 23.
What does this lead to: A running product starts at 0?::The product stays 0 whatever values are multiplied in.
What does this lead to: The widest condition is tested first in an if-elif chain?::The more specific branches after it are never reached.

## Common mistakes
#flashcards/oc/ch01/mistakes
What is wrong with: "`17 % 5` is 3.4."::`%` gives the remainder, which is 2. The value 3.4 comes from `/`.
What is wrong with: "`range(1, 10)` includes 10."::The stop value is left out, so the last value is 9.
What is wrong with: "`int(4.9)` rounds to 5."::`int` cuts off the fraction, giving 4. Use `round` for the nearest integer.
What is wrong with: "`if x == 1 or 2:` tests whether x is 1 or 2."::It is always true because 2 counts as true. Write `x == 1 or x == 2`.
What is wrong with: "The first character of a string has index 1."::In Python, and in most exam pseudocode, the first index is 0.

## Sequences
#flashcards/oc/ch01/order
Put in order: Reading a file safely::Open the file in read mode → Read one line → Remove the line break and cast the text to the type needed → Process the value → Repeat until there are no lines left → Close the file
Put in order: Finding the largest item in a list::Set the best value to the first item → Move to the next item in the list → Compare that item with the best value → If it is larger, replace the best value with it → Repeat until every item has been checked → Output the best value

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
