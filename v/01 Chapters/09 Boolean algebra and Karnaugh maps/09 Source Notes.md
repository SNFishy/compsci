---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 9
page: "source"
tags: ["oc/ch09", "oc/source"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 9"]]})
```

> [!tabs]
> **Source** [[09 Simple Notes|Simple]] [[09 Derivations|Proofs]] [[09 Flashcards|Flashcards]] [[09 Practice Questions|Questions]] [[09 Exam Paper|Paper]] [[09 Definitions|Defs]] [[09 Equations|Eqns]] [[08 Source Notes|◀ 8]] [[10 Source Notes|10 ▶]]

# 9 · Boolean algebra and Karnaugh maps

> [!lede]
> The full notes for chapter 9, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 9 · Source Notes
> Written for this site from the AQA and OCR A-level Computer Science specifications; read alongside *Foundations of Computer Science* (Aho, Ullman) and Isaac Computer Science, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 9, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 9})
```

## Contents
[[#9.1 Boolean variables and laws|9.1]] · [[#9.2 De Morgan's laws|9.2]] · [[#9.3 Simplifying by algebra|9.3]] · [[#9.4 Karnaugh maps|9.4]] · [[#9.5 Four variables, wrapping and don't cares|9.5]] · [[#9.6 Adders by algebra|9.6]] · [[#9.7 Checking with truth tables and code|9.7]]

## 9.1 Boolean variables and laws

> [!sec]- Read 9.1
> A **Boolean variable** can take only the values 0 and 1. We write AND as a dot or by placing letters side by side, OR as $+$, and NOT as an overbar. An expression is worked out in the order brackets, NOT, AND, OR.
>
> A **Boolean identity** is an equation that is true for every value of its variables. The most useful ones are:
>
> | Name | AND form | OR form |
> |---|---|---|
> | Identity | $A \cdot 1 = A$ | $A + 0 = A$ |
> | Null | $A \cdot 0 = 0$ | $A + 1 = 1$ |
> | Idempotent | $A \cdot A = A$ | $A + A = A$ |
> | Complement | $A \cdot \overline{A} = 0$ | $A + \overline{A} = 1$ |
> | Commutative | $A \cdot B = B \cdot A$ | $A + B = B + A$ |
> | Associative | $A(BC) = (AB)C$ | $A + (B + C) = (A + B) + C$ |
> | Distributive | $A(B + C) = AB + AC$ | $A + BC = (A + B)(A + C)$ |
> | Absorption | $A(A + B) = A$ | $A + AB = A$ |
>
> There is also double negation: $\overline{\overline{A}} = A$.
>
> Most of these can be checked with common sense. $A + 1$ means "A or true", which is always true. The one that surprises people is the second distributive law, because ordinary algebra has nothing like it.
>
> The two columns show the **principle of duality**, which says that swapping AND with OR and 0 with 1 throughout a true identity gives another true identity. So you only need to learn one column.
>
> > [!example] Proving the absorption law
> > $A + AB = A \cdot 1 + A \cdot B$ (identity law)
> > $= A(1 + B)$ (distributive law)
> > $= A \cdot 1$ (null law)
> > $= A$ (identity law)


## 9.2 De Morgan's laws

> [!sec]- Read 9.2
> **De Morgan's laws** say how NOT acts on a bracket: the bar is split and the operator underneath it changes.
>
> $$ \overline{A + B} = \overline{A} \cdot \overline{B} \qquad \overline{A \cdot B} = \overline{A} + \overline{B} $$
>
> In words, "not (tea or coffee)" is the same as "no tea and no coffee". "Not (rich and famous)" is the same as "not rich or not famous". A handy phrase is **break the bar, change the sign**.
>
> | A | B | $\overline{A \cdot B}$ | $\overline{A} + \overline{B}$ |
> |---|---|---|---|
> | 0 | 0 | 1 | 1 |
> | 0 | 1 | 1 | 1 |
> | 1 | 0 | 1 | 1 |
> | 1 | 1 | 0 | 0 |
>
> The last two columns match in every row, which proves the law. For OCR, the same laws appear with the symbols $\neg(A \vee B) \equiv \neg A \wedge \neg B$.
>
> > [!example] A longer expression
> > Simplify $\overline{\overline{A} + B}$.
> > Break the bar and change the sign: $\overline{\overline{A}} \cdot \overline{B}$.
> > Remove the double negation: $A \cdot \overline{B}$.
>
> When there are bars within bars, work from the outside in, one bar at a time. Keep brackets round anything that was under a bar. For example, $\overline{A \cdot B + C} = \overline{A \cdot B} \cdot \overline{C} = (\overline{A} + \overline{B}) \cdot \overline{C}$, and the bracket is essential.
>
> These laws matter in hardware, because they turn any circuit into one that uses only NAND gates or only NOR gates. They matter in programming too: `not (x > 5 and y > 5)` is the same as `x <= 5 or y <= 5`.


## 9.3 Simplifying by algebra

> [!sec]- Read 9.3
> There is no fixed recipe, but this order of attack works well:
> 1. Break long bars using De Morgan.
> 2. Remove double negations.
> 3. Expand brackets if nothing cancels as it stands.
> 4. Look for $X\overline{X} = 0$, $XX = X$ and $X + X = X$.
> 5. Take out a **common factor** and look for $X + \overline{X} = 1$ or $1 + X = 1$ inside the bracket.
>
> > [!example] Simplify A·B + A·(B + C) + B·(B + C)
> > Expand: $AB + AB + AC + BB + BC$.
> > Use $AB + AB = AB$ and $BB = B$: $AB + AC + B + BC$.
> > Take B out of three terms: $B(A + 1 + C) + AC$.
> > Since $1 + \text{anything} = 1$: $B + AC$.
>
> > [!example] Simplify (A + B)·(A + NOT B)
> > Expand: $AA + A\overline{B} + AB + B\overline{B}$.
> > Use $AA = A$ and $B\overline{B} = 0$: $A + A\overline{B} + AB$.
> > Absorption removes both of the last terms: $A$.
>
> A result that is worth remembering is $A + \overline{A}B = A + B$. It follows from the second distributive law: $(A + \overline{A})(A + B) = 1 \cdot (A + B)$.
>
> In the exam, write one step on each line and name the law when asked. The last step should have no repeated terms and no bar over more than one letter. You may also add a term twice, because $X = X + X$. That is often the trick when one term is needed to simplify two others.


## 9.4 Karnaugh maps

> [!sec]- Read 9.4
> A **Karnaugh map** is a truth table drawn as a grid so that terms that can be combined are next to each other. Karnaugh maps are named in the OCR specification. AQA only asks for algebra, but the map is a good way of checking an answer.
>
> The columns are labelled in **Gray code** order, 00, 01, 11, 10, in which only one bit changes at each step. That is why neighbouring cells differ in exactly one variable, and that variable can be removed: $AB + A\overline{B} = A$.
>
> The rules for grouping are:
> - groups contain only 1s and are rectangles of 1, 2, 4, 8 or 16 cells
> - make each group as large as possible, and use as few groups as possible
> - groups may overlap, and may wrap round the edges
> - every 1 must be in at least one group
>
> To read a group, keep only the variables that have the same value all through it.
>
> > [!example] Three variables
> > $F$ is 1 for ABC = 001, 011, 101, 110 and 111.
> >
> > | A \ BC | 00 | 01 | 11 | 10 |
> > |---|---|---|---|---|
> > | 0 | 0 | 1 | 1 | 0 |
> > | 1 | 0 | 1 | 1 | 1 |
> >
> > The four 1s in columns 01 and 11 form a group in which only C is constant, at 1. This gives $C$.
> > The 1 left at 110 pairs with 111. There A = 1 and B = 1, which gives $AB$.
> > So $F = AB + C$.
>
> A group of $2^k$ cells removes $k$ variables, so larger groups give shorter terms.


## 9.5 Four variables, wrapping and don't cares

> [!sec]- Read 9.5
> A four-variable map has 16 cells, with AB down the side and CD along the top, both in Gray code order. The map wraps round: the left column touches the right column and the top row touches the bottom row. The four corners therefore form a group.
>
> > [!example] Using the corners
> >
> > | AB \ CD | 00 | 01 | 11 | 10 |
> > |---|---|---|---|---|
> > | 00 | 1 | 0 | 0 | 1 |
> > | 01 | 0 | 0 | 0 | 0 |
> > | 11 | 1 | 1 | 1 | 1 |
> > | 10 | 1 | 0 | 0 | 1 |
> >
> > The corners are ABCD = 0000, 0010, 1000 and 1010. B is always 0 and D is always 0, so the group gives $\overline{B}\,\overline{D}$.
> > The whole row AB = 11 is a group of four that gives $AB$.
> > So $F = AB + \overline{B}\,\overline{D}$.
>
> Sometimes certain inputs can never happen. A circuit that takes a single denary digit in binary never sees 1010 to 1111. These cells are marked X and called **don't care** conditions, and each may be treated as 0 or 1, whichever makes larger groups. You never have to cover an X.
>
> Common errors are using the order 00, 01, 10, 11 for the labels, making a group of 3 or 6 cells, and stopping at two small groups where a larger one would fit. After reading off the answer, pick one cell holding 1 and one holding 0, and test the expression on both.


## 9.6 Adders by algebra

> [!sec]- Read 9.6
> Boolean algebra explains why the adders of chapter 8 look as they do. The truth table of a full adder gives these four rows for the carry out:
>
> $$ C_{out} = \overline{A}BC + A\overline{B}C + AB\overline{C} + ABC $$
>
> where $C$ stands for the carry in. Group the first two terms and the last two terms:
>
> $$ C_{out} = C(\overline{A}B + A\overline{B}) + AB(\overline{C} + C) = C(A \oplus B) + AB $$
>
> That is exactly the circuit made of two half adders and an OR gate, where $A \oplus B$ has already been produced for the sum and is used again. A Karnaugh map gives another form, $AB + BC + AC$, from three overlapping pairs. Both are right; the first shares a gate, and the second has a shorter delay.
>
> The sum has the rows 001, 010, 100 and 111. On a map these make a chequered pattern in which no two 1s are adjacent, so nothing can be grouped. The **exclusive OR** cannot be reduced in sum-of-products form, which is why a separate XOR gate is so useful: $S = A \oplus B \oplus C$.
>
> > [!example] Expressing XOR in two ways
> > $A \oplus B = A\overline{B} + \overline{A}B$, meaning exactly one is true.
> > Also $A \oplus B = (A + B) \cdot \overline{A \cdot B}$, meaning at least one but not both.
> > Expanding the second: $(A + B)(\overline{A} + \overline{B}) = A\overline{A} + A\overline{B} + \overline{A}B + B\overline{B} = A\overline{B} + \overline{A}B$.


## 9.7 Checking with truth tables and code

> [!sec]- Read 9.7
> Two expressions are **equivalent** if they have the same value for every combination of inputs. Checking all the rows is a complete proof, because there are only $2^n$ of them. That is a rare luxury: ordinary algebra has infinitely many values to consider.
>
> ```python
> from itertools import product
>
> def same(f, g, n):
>     return all(bool(f(*v)) == bool(g(*v)) for v in product([0, 1], repeat=n))
>
> print(same(lambda a, b: not (a or b),
>            lambda a, b: (not a) and (not b), 2))                        # True
> print(same(lambda a, b, c: (a and b) or (a and (b or c)) or (b and (b or c)),
>            lambda a, b, c: b or (a and c), 3))                          # True
> print(same(lambda a, b: not (a and b),
>            lambda a, b: (not a) and (not b), 2))                        # False
> ```
>
> The last line shows the most common mistake with De Morgan: breaking the bar but forgetting to change the sign.
>
> Some useful words: a **tautology** is an expression that is always 1, such as $A + \overline{A}$. A **contradiction** is an expression that is always 0, such as $A \cdot \overline{A}$. If a simplification ends in 1 or 0, that may be right, but check a row or two.
>
> ```python
> from itertools import product
> f = lambda a, b, c, d: (a and b) or (not b and not d)
> ones = ["".join(map(str, v)) for v in product([0, 1], repeat=4) if f(*v)]
> print(len(ones), ones[:4])   # 8 ['0000', '0010', '1000', '1010']
> ```
>
> That confirms the map in 9.5: 4 corners plus 4 cells in the row gives 8 ones. The method does not scale, though. With 30 inputs there are over a billion rows, and no fast method is known for the general problem, a point taken up in chapter 40.

## Key Terms

[[09 Definitions#Boolean variable|boolean variable]], [[09 Definitions#Boolean identity|boolean identity]], [[09 Definitions#De Morgan's laws|de morgan's laws]], [[09 Definitions#Absorption law|absorption law]], [[09 Definitions#Distributive law|distributive law]], [[09 Definitions#Complement law|complement law]], [[09 Definitions#Principle of duality|principle of duality]], [[09 Definitions#Karnaugh map|karnaugh map]], [[09 Definitions#Gray code|gray code]], [[09 Definitions#Don't care condition|don't care condition]], [[09 Definitions#Equivalent expressions|equivalent expressions]], [[09 Definitions#Tautology|tautology]]

## Summary

Boolean expressions can be simplified with a short list of laws, or by grouping 1s on a Karnaugh map, to give circuits with fewer gates.

---
Worked problems are in [[09 Practice Questions]] and the chapter paper is [[09 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 9})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 9, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
