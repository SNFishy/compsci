---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 19
page: "flashcards"
tags: ["oc/ch19", "oc/flashcards"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 19"]]})
```

> [!tabs]
> [[19 Source Notes|Source]] [[19 Simple Notes|Simple]] [[19 Derivations|Proofs]] **Flashcards** [[19 Practice Questions|Questions]] [[19 Exam Paper|Paper]] [[19 Definitions|Defs]] [[19 Equations|Eqns]] [[18 Flashcards|◀ 18]] [[20 Flashcards|20 ▶]]

# 19 · Flashcards

> [!lede]
> 87 flashcards for chapter 19. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch19/definitions
Define: Proposition::A statement that is either true or false.
Define: Implication::A statement of the form "if P then Q", which is false only when P is true and Q is false.
Define: Contrapositive::The statement "if not Q then not P", which is equivalent to "if P then Q".
Define: Tautology::A formula that is true for every assignment of truth values to its variables.
Define: Predicate::A statement with variables that becomes a proposition when the variables are given values.
Define: Counterexample::A single case that shows a "for all" statement is false.
Define: Power set::The set of all subsets of a set.
Define: Equivalence relation::A relation that is reflexive, symmetric and transitive.
Define: Equivalence class::The set of all elements related to a given element by an equivalence relation.
Define: Partial order::A relation that is reflexive, antisymmetric and transitive.
Define: Transitive closure::The smallest transitive relation that contains a given relation.
Define: Injective function::A function that sends different inputs to different outputs.
Define: Surjective function::A function whose range is the whole codomain.
Define: Bijection::A function that is both injective and surjective, so it has an inverse.

## Name the term
#flashcards/oc/ch19/terms
Which term means: A statement that is either true or false.::Proposition
Which term means: A statement of the form "if P then Q", which is false only when P is true and Q is false.::Implication
Which term means: The statement "if not Q then not P", which is equivalent to "if P then Q".::Contrapositive
Which term means: A formula that is true for every assignment of truth values to its variables.::Tautology
Which term means: A statement with variables that becomes a proposition when the variables are given values.::Predicate
Which term means: A single case that shows a "for all" statement is false.::Counterexample
Which term means: The set of all subsets of a set.::Power set
Which term means: A relation that is reflexive, symmetric and transitive.::Equivalence relation
Which term means: The set of all elements related to a given element by an equivalence relation.::Equivalence class
Which term means: A relation that is reflexive, antisymmetric and transitive.::Partial order
Which term means: The smallest transitive relation that contains a given relation.::Transitive closure
Which term means: A function that sends different inputs to different outputs.::Injective function
Which term means: A function whose range is the whole codomain.::Surjective function
Which term means: A function that is both injective and surjective, so it has an inverse.::Bijection

## Equations
#flashcards/oc/ch19/equations
State the formula for: Implication rewritten::$P \rightarrow Q \equiv \neg P \lor Q \equiv \neg Q \rightarrow \neg P$
In $P \rightarrow Q \equiv \neg P \lor Q \equiv \neg Q \rightarrow \neg P$, what does each symbol mean?::$P$ = the hypothesis, $Q$ = the conclusion
When do you use: Implication rewritten?::Use when simplifying a formula or choosing an easier statement to prove.
State the formula for: Negating quantifiers::$\neg \forall x\, P(x) \equiv \exists x\, \neg P(x)$
In $\neg \forall x\, P(x) \equiv \exists x\, \neg P(x)$, what does each symbol mean?::$P(x)$ = a predicate about x
When do you use: Negating quantifiers?::Use when finding what a counterexample must look like.
State the formula for: De Morgan's law for sets::$\overline{A \cup B} = \overline{A} \cap \overline{B}$
In $\overline{A \cup B} = \overline{A} \cap \overline{B}$, what does each symbol mean?::$\overline{A}$ = the complement of A in the universal set
When do you use: De Morgan's law for sets?::Use when simplifying set expressions or conditions in code.
State the formula for: Size of a power set and a product::$\lvert \mathcal{P}(A) \rvert = 2^{\lvert A \rvert}, \qquad \lvert A \times B \rvert = \lvert A \rvert \lvert B \rvert$
In $\lvert \mathcal{P}(A) \rvert = 2^{\lvert A \rvert}, \qquad \lvert A \times B \rvert = \lvert A \rvert \lvert B \rvert$, what does each symbol mean?::$\lvert A \rvert$ = number of elements of a finite set A
When do you use: Size of a power set and a product?::Use when counting subsets, bitmasks or pairs.
State the formula for: Inclusion-exclusion for two sets::$\lvert A \cup B \rvert = \lvert A \rvert + \lvert B \rvert - \lvert A \cap B \rvert$
In $\lvert A \cup B \rvert = \lvert A \rvert + \lvert B \rvert - \lvert A \cap B \rvert$, what does each symbol mean?::$\lvert A \cap B \rvert$ = number of elements in both sets
When do you use: Inclusion-exclusion for two sets?::Use when counting a union of sets that overlap.

## Key facts
#flashcards/oc/ch19/facts
When is P implies Q false?::Only when P is true and Q is false.
What is the converse of P implies Q?::Q implies P. It is not equivalent to the original.
What is the negation of P implies Q?::P and not Q.
How many rows does a truth table with n variables have?::$2^n$
Which three properties make an equivalence relation?::Reflexive, symmetric and transitive.
Which three properties make a partial order?::Reflexive, antisymmetric and transitive.
What is the difference between a minimal element and a minimum?::Nothing is strictly below a minimal element. A minimum is below every element.
How many relations are there on a set with n elements?::$2^{n^2}$, one for each subset of the $n^2$ pairs.
What is the truth value of a "for all" statement over an empty domain?::True (vacuously).
What does it mean for a set to be countably infinite?::There is a bijection between it and the natural numbers.
How do you usually prove that two sets are equal?::Show that each is a subset of the other.

## Explain why
#flashcards/oc/ch19/why
Why is an implication with a false hypothesis counted as true?::The implication only makes a claim about cases where the hypothesis holds. If it does not hold, the claim cannot be broken.
Why does the order of quantifiers matter?::In "for every x there is a y", y may be chosen after seeing x, so it can depend on x. In "there is a y for every x", one fixed y must work for all x.
Why must any hash function from a large set to a smaller set have collisions?::An injective function needs a codomain at least as large as its domain. With fewer outputs than inputs, two inputs must share an output.
Why do the classes of an equivalence relation never partly overlap?::If two classes share an element, symmetry and transitivity relate every element of one to every element of the other. The two classes are then the same.
Why are there problems that no program can solve?::Programs are finite strings, so there are countably many. Functions from the naturals to 0 and 1 are uncountable, so some have no program.

## True or false
#flashcards/oc/ch19/truefalse
True or false: If P is false, then P implies Q is true whatever Q is.::True. It is vacuously true.
True or false: A relation cannot be both symmetric and antisymmetric.::False. Equality is both.
True or false: $\exists y\, \forall x\, (y \ge x)$ is true over the integers.::False. It claims a largest integer. The version with the quantifiers swapped is true.
True or false: The empty set is a subset of every set.::True. There is no element of the empty set that could be missing from the other set.
True or false: Every total order is a partial order.::True. A total order is a partial order in which every pair is comparable.
True or false: A symmetric and transitive relation is always reflexive.::False. The empty relation on a non-empty set is symmetric and transitive but not reflexive.
True or false: There are as many even natural numbers as natural numbers.::True. Doubling is a bijection between them.

## Quick questions
#flashcards/oc/ch19/mcq
Which statement is equivalent to "If the test fails, the build stops"?::If the build does not stop, the test did not fail (This is the contrapositive. The second is the converse.)
What is the negation of "Every server has a backup"?::Some server has no backup (Swap "every" for "some" and negate the inside.)
Which relation on the integers is an equivalence relation?::a and b have the same remainder when divided by 5 (The others fail symmetry, transitivity, and reflexivity (and transitivity).)
A set has 6 elements. How many of its subsets are not empty?::63 ($2^6 - 1 = 63$.)
Which describes "divides" on the positive integers?::A partial order that is not total (4 and 6 are not comparable, since neither divides the other.)
The function $f(x) = 2x$ from the integers to the integers is::injective but not surjective (Different inputs give different outputs, but no odd number is reached.)
Which formula is a tautology?::$P \lor \neg P$ (One of P and not P is always true.)
Which set is uncountable?::The set of all infinite binary sequences (The diagonal argument shows that no list can contain every infinite binary sequence.)

## Cause and effect
#flashcards/oc/ch19/cause
What does this lead to: The hypothesis of an implication is false?::The implication is true
What does this lead to: A single counterexample is found?::The universal statement is false
What does this lead to: A function maps a larger finite set to a smaller one?::It cannot be injective
What does this lead to: A relation is reflexive, symmetric and transitive?::It splits the set into equivalence classes
What does this lead to: A comparison function is not transitive?::A sort that uses it may give a meaningless order
What does this lead to: A function has an inverse?::It is a bijection

## Common mistakes
#flashcards/oc/ch19/mistakes
What is wrong with: ""If P then Q" means the same as "if Q then P"."::That is the converse. The equivalent statement is the contrapositive, "if not Q then not P".
What is wrong with: "The negation of "all x are even" is "all x are odd"."::The negation is "there is an x that is not even".
What is wrong with: "Antisymmetric means not symmetric."::Antisymmetric means that a related to b and b related to a force a = b. A relation can be both or neither.
What is wrong with: "$\{1, 2\} \in \{1, 2, 3\}$ because 1 and 2 are both in it."::$\{1,2\}$ is a subset, not an element. Write $\{1,2\} \subseteq \{1,2,3\}$.
What is wrong with: "To show a relation is not transitive, every triple must fail."::One failing triple is enough.

## Sequences
#flashcards/oc/ch19/order
Put in order: Proving that a relation is an equivalence relation::State the set and the relation precisely → Take any a and show that a is related to a → Assume a is related to b and show that b is related to a → Assume a is related to b and b to c, and show that a is related to c → Conclude that the relation is an equivalence relation and describe its classes
Put in order: Negating a quantified statement::Write the statement with quantifiers and an implication → Put a negation sign in front of the whole statement → Move the negation past each quantifier, swapping for all with there exists → Rewrite the negated implication as P and not Q → Read the result back in words

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
