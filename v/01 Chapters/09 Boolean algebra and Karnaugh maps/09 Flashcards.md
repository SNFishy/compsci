---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 9
page: "flashcards"
tags: ["oc/ch09", "oc/flashcards"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 9"]]})
```

> [!tabs]
> [[09 Source Notes|Source]] [[09 Simple Notes|Simple]] [[09 Derivations|Proofs]] **Flashcards** [[09 Practice Questions|Questions]] [[09 Exam Paper|Paper]] [[09 Definitions|Defs]] [[09 Equations|Eqns]] [[08 Flashcards|◀ 8]] [[10 Flashcards|10 ▶]]

# 9 · Flashcards

> [!lede]
> 82 flashcards for chapter 9. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch09/definitions
Define: Boolean variable::A variable that can take only the values 0 (false) and 1 (true).
Define: Boolean identity::An equation between Boolean expressions that is true for every value of the variables.
Define: De Morgan's laws::The rules that NOT of an OR is the AND of the NOTs, and NOT of an AND is the OR of the NOTs.
Define: Absorption law::The identity in which a term absorbs any longer term containing it, so A + AB = A.
Define: Distributive law::The identity that lets a factor be multiplied into a bracket, so A(B + C) = AB + AC.
Define: Complement law::The identity that a variable OR its inverse is 1, and a variable AND its inverse is 0.
Define: Principle of duality::Swapping AND with OR and 0 with 1 in a true identity gives another true identity.
Define: Karnaugh map::A truth table arranged as a grid so that neighbouring cells differ in one variable only.
Define: Gray code::An ordering of bit patterns in which neighbours differ in exactly one bit.
Define: Don't care condition::An input combination that never occurs, so its output may be treated as 0 or 1.
Define: Equivalent expressions::Expressions that give the same output for every combination of inputs.
Define: Tautology::An expression whose value is always 1.

## Name the term
#flashcards/oc/ch09/terms
Which term means: A variable that can take only the values 0 (false) and 1 (true).::Boolean variable
Which term means: An equation between Boolean expressions that is true for every value of the variables.::Boolean identity
Which term means: The rules that NOT of an OR is the AND of the NOTs, and NOT of an AND is the OR of the NOTs.::De Morgan's laws
Which term means: The identity in which a term absorbs any longer term containing it, so A + AB = A.::Absorption law
Which term means: The identity that lets a factor be multiplied into a bracket, so A(B + C) = AB + AC.::Distributive law
Which term means: The identity that a variable OR its inverse is 1, and a variable AND its inverse is 0.::Complement law
Which term means: Swapping AND with OR and 0 with 1 in a true identity gives another true identity.::Principle of duality
Which term means: A truth table arranged as a grid so that neighbouring cells differ in one variable only.::Karnaugh map
Which term means: An ordering of bit patterns in which neighbours differ in exactly one bit.::Gray code
Which term means: An input combination that never occurs, so its output may be treated as 0 or 1.::Don't care condition
Which term means: Expressions that give the same output for every combination of inputs.::Equivalent expressions
Which term means: An expression whose value is always 1.::Tautology

## Equations
#flashcards/oc/ch09/equations
State the formula for: De Morgan's laws::$\overline{A + B} = \overline{A} \cdot \overline{B} \qquad \overline{A \cdot B} = \overline{A} + \overline{B}$
In $\overline{A + B} = \overline{A} \cdot \overline{B} \qquad \overline{A \cdot B} = \overline{A} + \overline{B}$, what does each symbol mean?::$A$ = any Boolean expression, $B$ = any Boolean expression
When do you use: De Morgan's laws?::Use whenever a bar covers more than one variable.
State the formula for: Absorption::$A + A \cdot B = A \qquad A \cdot (A + B) = A$
In $A + A \cdot B = A \qquad A \cdot (A + B) = A$, what does each symbol mean?::$A$ = any Boolean expression, $B$ = any Boolean expression
When do you use: Absorption?::Use to delete a term that contains the whole of another term.
State the formula for: Removing an extra complement::$A + \overline{A} \cdot B = A + B$
In $A + \overline{A} \cdot B = A + B$, what does each symbol mean?::$A$ = any Boolean expression, $B$ = any Boolean expression
When do you use: Removing an extra complement?::Use when one term contains the inverse of another term.
State the formula for: Exclusive OR::$A \oplus B = A \cdot \overline{B} + \overline{A} \cdot B$
In $A \oplus B = A \cdot \overline{B} + \overline{A} \cdot B$, what does each symbol mean?::$A$ = first input, $B$ = second input
When do you use: Exclusive OR?::Use to change between the XOR symbol and AND, OR and NOT.
State the formula for: Size of a Karnaugh group::$v = n - k$
In $v = n - k$, what does each symbol mean?::$v$ = letters left in the term, $n$ = number of variables in the map, $k$ = power of 2 giving the group size $2^k$
When do you use: Size of a Karnaugh group?::Use to check a reading. A group of 4 on a four-variable map leaves 2 letters.

## Key facts
#flashcards/oc/ch09/facts
What is $A + 1$?::1, because "A or true" is always true.
What is $A \cdot \overline{A}$?::0, because a variable and its inverse are never both 1.
What does $\overline{A + B}$ become by De Morgan?::$\overline{A} \cdot \overline{B}$.
What does $\overline{A \cdot B}$ become by De Morgan?::$\overline{A} + \overline{B}$.
Simplify $A + AB$.::$A$, by absorption.
Simplify $A + \overline{A}B$.::$A + B$.
In what order are Karnaugh map columns labelled?::00, 01, 11, 10 (Gray code).
Which group sizes are allowed on a Karnaugh map?::Powers of 2: 1, 2, 4, 8 and 16.
How do you read the term for a group?::Keep the variables that do not change within the group, with a bar if the value is 0.
What does an X on a Karnaugh map mean?::A don't care condition, which may be used as 0 or 1.
Is $A \oplus B$ the same as $A + B$?::No, they differ when both A and B are 1.

## Explain why
#flashcards/oc/ch09/why
Why are the columns of a Karnaugh map in the order 00, 01, 11, 10?::Only one variable changes between neighbours, so two adjacent 1s can be combined and that variable removed.
Why should groups on a Karnaugh map be as large as possible?::A larger group removes more variables, giving a shorter term and a circuit with fewer gates.
Why is a truth table a complete proof that two expressions are equivalent?::There are only finitely many input combinations and the table checks every one of them.
Why is De Morgan's law useful to circuit designers?::It changes AND into OR with inverted signals, so a circuit can be built using only NAND or only NOR gates.

## True or false
#flashcards/oc/ch09/truefalse
True or false: $A \cdot A = A$ for every Boolean value of A.::True. Both 0 and 1 satisfy it: this is the idempotent law.
True or false: $\overline{A \cdot B} = \overline{A} \cdot \overline{B}$.::False. The sign must change too, so the right-hand side should be $\overline{A} + \overline{B}$.
True or false: Groups on a Karnaugh map may overlap.::True. Overlapping is allowed and often gives larger groups.
True or false: A Karnaugh map group may contain 6 cells.::False. Sizes must be powers of 2.
True or false: $A + BC$ equals $(A + B)(A + C)$.::True. This is the second distributive law, and a truth table confirms it.
True or false: Every simplified expression is unique.::False. There can be more than one simplest form with the same number of terms.
True or false: A don't care cell must always be included in a group.::False. It is used only if it helps to make a group larger.

## Quick questions
#flashcards/oc/ch09/mcq
Which expression equals $\overline{\overline{A} \cdot B}$?::$A + \overline{B}$ (Break the bar and change the sign: $\overline{\overline{A}} + \overline{B} = A + \overline{B}$.)
What does $B \cdot (A + \overline{A})$ simplify to?::$B$ ($A + \overline{A} = 1$ and $B \cdot 1 = B$.)
A group on a four-variable map covers 8 cells. How many letters are in its term?::1 ($8 = 2^3$, so 3 variables are removed and $4 - 3 = 1$ is left.)
Which law gives $A + BC = (A + B)(A + C)$?::Distributive (It is the second distributive law, with OR distributed over AND.)
Simplify $(A + B) \cdot \overline{A}$.::$\overline{A} \cdot B$ (Expanding gives $A\overline{A} + \overline{A}B = 0 + \overline{A}B$.)
Which cells are neighbours on a Karnaugh map with columns 00, 01, 11, 10?::The cells in columns 00 and 10 (The map wraps round, and 00 and 10 differ in only one bit.)
What is `not (x < 3 or y == 7)` equal to?::`x >= 3 and y != 7` (By De Morgan, invert both conditions and change `or` to `and`.)
Which of these is always 1?::$\overline{A} + A + B$ ($\overline{A} + A = 1$, and 1 OR anything is 1.)

## Cause and effect
#flashcards/oc/ch09/cause
What does this lead to: The bar over $A \cdot B$ is split?::The AND must change to OR.
What does this lead to: A Karnaugh group is doubled in size?::One more variable is removed from its term.
What does this lead to: The columns of a map are labelled 00, 01, 10, 11?::Neighbouring cells may differ in two variables, so grouping gives wrong answers.
What does this lead to: A term contains the whole of another term?::It can be removed by absorption.
What does this lead to: An input combination can never happen?::Its cell can be marked X and used as 0 or 1.
What does this lead to: Two adjacent 1s differ only in C?::C does not affect the output for that pair and is dropped from the term.

## Common mistakes
#flashcards/oc/ch09/mistakes
What is wrong with: "$A + AB = AB$."::The shorter term absorbs the longer one, so the answer is $A$.
What is wrong with: "$\overline{A + B} = \overline{A} + \overline{B}$."::Change the sign as well: it is $\overline{A} \cdot \overline{B}$.
What is wrong with: "$A + A = 2A$."::Boolean values are only 0 and 1, so $A + A = A$.
What is wrong with: "Two groups of 2 are as good as one group of 4 covering the same cells."::The group of 4 gives one shorter term, so it is simpler.
What is wrong with: "$\overline{AB + C} = \overline{A} + \overline{B} \cdot \overline{C}$."::The brackets are missing. It should be $(\overline{A} + \overline{B}) \cdot \overline{C}$.

## Sequences
#flashcards/oc/ch09/order
Put in order: Simplifying with a Karnaugh map::Write the truth table → Draw the grid with Gray code labels → Enter a 1 in each cell where the output is 1 → Draw the largest possible groups round the 1s → Write a term for each group from the variables that do not change → Join the terms with OR
Put in order: Simplifying NOT(NOT A + B) + A·B::Start with $\overline{\overline{A} + B} + AB$ → Break the bar: $\overline{\overline{A}} \cdot \overline{B} + AB$ → Remove the double negation: $A\overline{B} + AB$ → Take out the common factor: $A(\overline{B} + B)$ → Use the complement law: $A \cdot 1$ → Use the identity law: $A$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
