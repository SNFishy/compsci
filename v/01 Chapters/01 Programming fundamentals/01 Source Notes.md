---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 1
page: "source"
tags: ["oc/ch01", "oc/source"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 1"]]})
```

> [!tabs]
> **Source** [[01 Simple Notes|Simple]] [[01 Derivations|Proofs]] [[01 Flashcards|Flashcards]] [[01 Practice Questions|Questions]] [[01 Exam Paper|Paper]] [[01 Definitions|Defs]] [[01 Equations|Eqns]] [[02 Source Notes|2 ▶]]

# 1 · Programming fundamentals

> [!lede]
> The full notes for chapter 1, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 1 · Source Notes
> Written for this site from the AQA and OCR A-level Computer Science specifications; read alongside *Algorithmic Problem Solving with Python* (Schneider, Broschat, Dahmen) and Isaac Computer Science, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 1, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 1})
```

## Contents
[[#1.1 Variables, constants and data types|1.1]] · [[#1.2 Operators and expressions|1.2]] · [[#1.3 Sequence and selection|1.3]] · [[#1.4 Iteration|1.4]] · [[#1.5 Strings and arrays|1.5]] · [[#1.6 Input, files and exceptions|1.6]]

## 1.1 Variables, constants and data types

> [!sec]- Read 1.1
> A **variable** is a named location in memory whose value can change while the program runs. A **constant** is a named value that is fixed when the program is written and does not change during execution. Constants make code easier to read, and a value such as a tax rate then needs changing in only one place.
>
> Every value has a **data type**, which decides how its bits are interpreted and which operations make sense. The types that both AQA and OCR expect are:
>
> | Type | Python | Example | Typical use |
> |---|---|---|---|
> | Integer | `int` | `-42` | counting, indexing |
> | Real / float | `float` | `3.75` | measurements |
> | Boolean | `bool` | `True` | flags, conditions |
> | Character | `str` of length 1 | `"A"` | single symbols |
> | String | `str` | `"A-level"` | text |
>
> A **casting** function converts a value from one type to another, such as `int("42")` or `str(3.5)`. This matters because `input()` always returns a string, so a number typed by the user must be cast before any arithmetic. `int(3.9)` gives `3`: the fraction is cut off, not rounded.
>
> Python uses **dynamic typing**, which means that the type belongs to the value and is checked while the program runs. Languages such as C# and Java use **static typing**, where each variable is declared with a type that the compiler checks. Python has no true constants either: writing the name in capitals, `VAT_RATE = 0.2`, is a convention that tells other programmers not to change it.


## 1.2 Operators and expressions

> [!sec]- Read 1.2
> Arithmetic uses `+`, `-`, `*`, `/` and `**` for powers. Division needs care, because there are two kinds. In Python `/` always gives a float, so `8 / 2` is `4.0`.
>
> **Integer division** gives the whole number of times that one number goes into another, written DIV in pseudocode and `//` in Python. The **modulus** operator gives the remainder after integer division, written MOD in pseudocode and `%` in Python. Together they split amounts into units, test divisibility and pick out digits.
>
> > [!example] Splitting seconds into minutes and seconds
> > 500 seconds in minutes and seconds:
> > `500 // 60 = 8`, because $8 \times 60 = 480$.
> > `500 % 60 = 20`, because $500 - 480 = 20$.
> > So 500 s is 8 min 20 s.
>
> Comparison operators (`==`, `!=`, `<`, `<=`, `>`, `>=`) produce Booleans. The logical operators `not`, `and` and `or` combine them, and are applied in that order of precedence. Python uses **short-circuit evaluation**, so the right-hand side of `and` is skipped when the left-hand side is already False. That makes `n != 0 and 10 / n > 2` safe when `n` is 0.
>
> ```python
> n = 4729
> units = n % 10
> tens = n // 10 % 10
> print(units, tens, n // 1000)   # 9 2 4
> print(8 / 2, 7 // 2, 2 ** 5)    # 4.0 3 32
> print(not True or True)         # True
> ```
>
> Rounding is different from truncation. **Truncation** simply removes the digits after a chosen point, while rounding moves to the nearest available value.


## 1.3 Sequence and selection

> [!sec]- Read 1.3
> Every algorithm can be written using three constructs. **Sequence** means that statements are carried out one after another in the order written. **Selection** means that a condition decides which block of code is run. The third, iteration, is covered in 1.4.
>
> In Python selection uses `if`, `elif` and `else`. The conditions are tested from the top and only the first true branch runs, so the order matters:
>
> ```python
> def grade(mark):
>     if mark >= 70:
>         return "A"
>     elif mark >= 60:
>         return "B"
>     elif mark >= 50:
>         return "C"
>     else:
>         return "U"
>
> print(grade(65), grade(70), grade(12))   # B A U
> ```
>
> If the first test were `mark >= 50`, a mark of 85 would be given a C, because the later branches would never be reached. That is a logic error: the program runs but gives a wrong result.
>
> **Nested selection** places one selection statement inside another, so the inner condition is only tested when the outer condition allows it. Deep nesting is hard to read, and can often be replaced by one condition using `and`, or by returning early.
>
> Many languages also have a `switch` or `case` statement for choosing between several fixed values of one variable. Python 3.10 added `match` for this. In exam pseudocode, follow the board's own style: OCR uses `if ... then ... elseif ... else ... endif`, and AQA uses `IF ... THEN ... ELSE ... ENDIF` with `←` for assignment.


## 1.4 Iteration

> [!sec]- Read 1.4
> **Iteration** means repeating a block of code. **Definite iteration** repeats a known number of times, and is written with a `for` loop. **Indefinite iteration** repeats until a condition changes, so the number of repeats is not known before the loop starts, and is written with a `while` loop.
>
> Exam pseudocode also has a loop with the condition at the end (REPEAT ... UNTIL or do ... until). Its body always runs at least once, while a `while` loop may run zero times. Python has no such loop, so it is imitated with `while True` and `break`.
>
> `range(a, b)` gives the integers from `a` up to but not including `b`, which is $b - a$ values. OCR and AQA pseudocode loops such as `for i = 0 to 9` **do** include the end value.
>
> > [!example] Counting passes of nested loops
> > `for i in range(4):` contains `for j in range(i):`. How many times does the inner body run?
> > When `i` is 0, 1, 2, 3 the inner loop runs 0, 1, 2, 3 times.
> > Total $= 0 + 1 + 2 + 3 = 6$.
>
> **Nested iteration** places one loop inside another, and the inner loop runs in full for every single pass of the outer loop. Nested loops are the natural way to process a two-dimensional array: the outer loop picks the row and the inner loop picks the column.
>
> A common design is the **accumulator** pattern, in which a variable is set to a starting value before the loop and updated on every pass. Totals start at 0, products start at 1, and a running maximum should start at the first item rather than 0, or it fails on lists of negative numbers.


## 1.5 Strings and arrays

> [!sec]- Read 1.5
> A **string** is a sequence of characters. Characters are numbered from 0, so the last one has index `len(s) - 1`. A slice `s[a:b]` takes the characters from index `a` up to but not including index `b`. **Concatenation** joins two strings end to end using the `+` operator, as in `"net" + "work"`.
>
> `ord("A")` returns the character code 65 and `chr(65)` returns `"A"`. This allows arithmetic on letters: `chr(ord("C") + 2)` is `"E"`.
>
> An **array** is a fixed-size collection of items of the same type, stored under one name and reached by index. Python's built-in structure is a list, which can grow and can hold mixed types, but exam questions treat it as an array. A two-dimensional array needs two indices, normally `grid[row][column]`.
>
> ```python
> word = "COMPUTER"
> print(len(word), word[0], word[3:6])   # 8 C PUT
> grid = [[1, 2, 3], [4, 5, 6]]
> print(grid[1][2])                       # 6
> backwards = ""
> for ch in word:
>     backwards = ch + backwards
> print(backwards)                        # RETUPMOC
> ```
>
> Strings in Python are **immutable**, which means they cannot be changed after they are created, so `word[0] = "X"` is an error. Methods such as `upper()` return a new string and leave the old one alone. Accessing an index outside the range causes a runtime error (an `IndexError`).


## 1.6 Input, files and exceptions

> [!sec]- Read 1.6
> Data that must survive after the program ends is stored in a file. The usual pattern is open, read or write, then close. In Python a `with` block closes the file automatically, even when something goes wrong. Mode `"r"` reads, `"w"` writes and wipes any existing content, and `"a"` appends to the end. A **text file** holds characters arranged in lines, while a binary file holds raw bytes that need a program that knows the format.
>
> **Validation** checks that data entered is sensible and follows given rules, but it cannot show that the data is correct. Common checks are range, length, presence, type, format and look-up. **Verification** checks that data has been copied or entered accurately, for example by typing it twice.
>
> An **exception** is an event during execution that disrupts the normal flow, such as dividing by zero or casting `"abc"` to an integer. Catching it lets the program recover:
>
> ```python
> def read_age(text):
>     try:
>         age = int(text)
>     except ValueError:
>         return "not a whole number"
>     if 0 <= age <= 120:
>         return age
>     return "out of range"
>
> print(read_age("17"))     # 17
> print(read_age("abc"))    # not a whole number
> print(read_age("300"))    # out of range
> ```
>
> Only put the risky statement inside `try`, and name the exception you expect. A bare `except` hides every error, including your own mistakes.

## Key Terms

[[01 Definitions#Variable|variable]], [[01 Definitions#Constant|constant]], [[01 Definitions#Data type|data type]], [[01 Definitions#Casting|casting]], [[01 Definitions#Integer division|integer division]], [[01 Definitions#Modulus|modulus]], [[01 Definitions#Selection|selection]], [[01 Definitions#Definite iteration|definite iteration]], [[01 Definitions#Indefinite iteration|indefinite iteration]], [[01 Definitions#Array|array]], [[01 Definitions#Concatenation|concatenation]], [[01 Definitions#Validation|validation]], [[01 Definitions#Verification|verification]], [[01 Definitions#Exception|exception]]

## Summary

Programs store data in typed variables and are built from just three structures: sequence, selection and iteration.

---
Worked problems are in [[01 Practice Questions]] and the chapter paper is [[01 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 1})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 1, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
