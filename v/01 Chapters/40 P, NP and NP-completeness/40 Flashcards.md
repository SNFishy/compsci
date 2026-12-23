---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 40
page: "flashcards"
tags: ["oc/ch40", "oc/flashcards"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 40"]]})
```

> [!tabs]
> [[40 Source Notes|Source]] [[40 Simple Notes|Simple]] [[40 Derivations|Proofs]] **Flashcards** [[40 Practice Questions|Questions]] [[40 Exam Paper|Paper]] [[40 Definitions|Defs]] [[40 Equations|Eqns]] [[39 Flashcards|◀ 39]] [[41 Flashcards|41 ▶]]

# 40 · Flashcards

> [!lede]
> 83 flashcards for chapter 40. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch40/definitions
Define: Decision problem::A problem whose answer is yes or no.
Define: P::The class of decision problems that can be solved in polynomial time.
Define: NP::The class of decision problems whose yes-instances have certificates that can be checked in polynomial time.
Define: Certificate::A piece of evidence, of polynomial length, that an instance is a yes-instance.
Define: Verifier::A polynomial-time algorithm that checks a certificate for an instance.
Define: Polynomial-time reduction::A polynomial-time map between problems that keeps yes as yes and no as no.
Define: NP-hard::At least as hard as every problem in NP, because each of them reduces to it.
Define: NP-complete::Both NP-hard and in NP.
Define: Literal::A Boolean variable or its negation.
Define: Independent set::A set of vertices with no edge between any two of them.
Define: Vertex cover::A set of vertices that includes at least one end of every edge.
Define: Clique::A set of vertices in which every pair is joined by an edge.
Define: Approximation ratio::The worst-case factor between an algorithm's answer and the best answer.
Define: Pseudo-polynomial::Polynomial in the numeric value of the input but not in its length in bits.

## Name the term
#flashcards/oc/ch40/terms
Which term means: A problem whose answer is yes or no.::Decision problem
Which term means: The class of decision problems that can be solved in polynomial time.::P
Which term means: The class of decision problems whose yes-instances have certificates that can be checked in polynomial time.::NP
Which term means: A piece of evidence, of polynomial length, that an instance is a yes-instance.::Certificate
Which term means: A polynomial-time algorithm that checks a certificate for an instance.::Verifier
Which term means: A polynomial-time map between problems that keeps yes as yes and no as no.::Polynomial-time reduction
Which term means: At least as hard as every problem in NP, because each of them reduces to it.::NP-hard
Which term means: Both NP-hard and in NP.::NP-complete
Which term means: A Boolean variable or its negation.::Literal
Which term means: A set of vertices with no edge between any two of them.::Independent set
Which term means: A set of vertices that includes at least one end of every edge.::Vertex cover
Which term means: A set of vertices in which every pair is joined by an edge.::Clique
Which term means: The worst-case factor between an algorithm's answer and the best answer.::Approximation ratio
Which term means: Polynomial in the numeric value of the input but not in its length in bits.::Pseudo-polynomial

## Equations
#flashcards/oc/ch40/equations
State the formula for: Reduction::$A \le_p B: \quad x \in A \iff f(x) \in B$
In $A \le_p B: \quad x \in A \iff f(x) \in B$, what does each symbol mean?::$f$ = a function computable in polynomial time, $A$ = the problem being reduced, $B$ = the target problem
When do you use: Reduction?::Use for proving that $B$ is hard: choose a known hard problem as $A$.
State the formula for: Independent set and vertex cover::$\alpha(G) + \tau(G) = \lvert V \rvert$
In $\alpha(G) + \tau(G) = \lvert V \rvert$, what does each symbol mean?::$\alpha(G)$ = size of a largest independent set, $\tau(G)$ = size of a smallest vertex cover, $V$ = the set of vertices
When do you use: Independent set and vertex cover?::Use for turning an answer to one problem into an answer to the other.
State the formula for: Approximation ratio::$OPT \le C \le \rho \cdot OPT$
In $OPT \le C \le \rho \cdot OPT$, what does each symbol mean?::$C$ = cost of the solution found, $OPT$ = cost of the best solution, $\rho$ = approximation ratio
When do you use: Approximation ratio?::Use for minimisation problems. For maximisation the inequality is turned round.
State the formula for: Consequence of one fast algorithm::$B \text{ is NP-complete and } B \in P \;\Rightarrow\; P = NP$
In $B \text{ is NP-complete and } B \in P \;\Rightarrow\; P = NP$, what does each symbol mean?::$B$ = any NP-complete problem
When do you use: Consequence of one fast algorithm?::Use for explaining why no polynomial algorithm for such a problem is expected.

## Key facts
#flashcards/oc/ch40/facts
What does NP stand for?::Nondeterministic polynomial time.
What two things prove that a problem is NP-complete?::It is in NP, and a known NP-complete problem reduces to it.
What does the Cook-Levin theorem say?::SAT is NP-complete.
What is a certificate for SAT?::An assignment of true or false to the variables that satisfies the formula.
In the reduction from 3-SAT to independent set, what does each clause become?::A triangle of three vertices, one for each literal.
How are independent sets and vertex covers related?::The complement of an independent set is a vertex cover, and the other way round.
How are independent sets and cliques related?::An independent set in G is a clique in the complement of G.
Is 2-SAT NP-complete?::No, it is in P (unless P = NP, when every non-trivial problem in P is NP-complete).
What lower bound is used in the 2-approximation for vertex cover?::The size of a matching, since each of its edges needs its own cover vertex.
Is the O(nW) knapsack algorithm polynomial?::No, it is pseudo-polynomial, because W can be exponential in the number of input bits.

## Explain why
#flashcards/oc/ch40/why
Why is every problem in P also in NP?::The verifier can ignore the certificate and solve the instance itself in polynomial time.
Why does a reduction from SAT to B show that B is hard?::A fast algorithm for B could be combined with the reduction to solve SAT fast, so B is at least as hard as SAT.
Why must a reduction be proved in both directions?::If only yes maps to yes, a no-instance might also map to a yes-instance, and the answer would be wrong.
Why is trial division not a polynomial-time primality test?::The input length is the number of digits, and the number of divisions grows exponentially in that length.
Why does the vertex cover proof not need to know the optimum?::It compares the answer with a matching, which is a lower bound on the optimum, so the ratio still holds.

## True or false
#flashcards/oc/ch40/truefalse
True or false: NP means non-polynomial.::False. It means nondeterministic polynomial. NP includes every problem in P.
True or false: It has been proved that P is not equal to NP.::False. The question is still open, although most researchers expect that they differ.
True or false: Every NP-complete problem reduces to every other NP-complete problem.::True. Each is in NP, and each is NP-hard.
True or false: An NP-hard problem must be in NP.::False. The halting problem is NP-hard but is not in NP, because it is undecidable.
True or false: If A reduces to B and B is in P, then A is in P.::True. Compute the reduction and then run the algorithm for B. Both take polynomial time.
True or false: A small instance of an NP-complete problem can be solved exactly.::True. Hardness is about how the time grows, and small cases can be searched fully.
True or false: Setting both ends of an uncovered edge aside always gives the smallest vertex cover.::False. It gives a cover at most twice the smallest.

## Quick questions
#flashcards/oc/ch40/mcq
Which statement defines NP?::Yes-instances have certificates that can be checked in polynomial time (NP is about checking, and it includes all of P.)
You want to prove that problem X is NP-hard. What should you do?::Reduce a known NP-hard problem to X (The hard problem must be solvable using X.)
A graph with 20 vertices has a smallest vertex cover of size 8. What is the size of its largest independent set?::12 (The two sizes add up to the number of vertices.)
A 3-SAT formula with 5 clauses is reduced to independent set. How many vertices does the graph have, and what is k?::15 vertices and k = 5 (There are three vertices per clause, and one is chosen from each triangle.)
What would follow if someone found a polynomial algorithm for 3-SAT?::P = NP (Every problem in NP reduces to 3-SAT.)
Which of these is in P?::Finding whether a graph can be coloured with 2 colours (A breadth-first search settles 2-colouring.)
A 2-approximation for vertex cover returns 14 vertices. What can you say about the optimum?::It is between 7 and 14 (The answer is at most twice the optimum and at least the optimum.)
What is wrong with calling the O(nW) knapsack algorithm polynomial?::W can be exponential in the number of bits used to write it (Writing W takes about log W bits.)

## Cause and effect
#flashcards/oc/ch40/cause
What does this lead to: A polynomial algorithm is found for one NP-complete problem?::Every problem in NP has a polynomial algorithm, so P = NP.
What does this lead to: The reduction goes from the new problem to SAT?::It shows only that the new problem is no harder than SAT.
What does this lead to: Distances in a TSP instance obey the triangle inequality?::Constant-factor approximation becomes possible.
What does this lead to: A graph is known to be bipartite?::A smallest vertex cover can be found in polynomial time from a maximum matching.
What does this lead to: The number of variables in a brute-force SAT search rises by one?::The worst-case number of assignments doubles.
What does this lead to: The knapsack capacity is written with ten more bits?::The dynamic programming table can become about 1000 times larger.

## Common mistakes
#flashcards/oc/ch40/mistakes
What is wrong with: "NP problems cannot be solved."::They can be solved, for example by exhaustive search. The question is whether they can be solved quickly.
What is wrong with: "NP-complete problems have been proved to need exponential time."::No such proof exists. That is the open P versus NP question.
What is wrong with: "To show X is hard, reduce X to SAT."::Reduce SAT, or another NP-complete problem, to X.
What is wrong with: "All NP-hard problems are equally easy to approximate."::They vary widely. General TSP has no constant-factor approximation unless P = NP, while knapsack can be approximated as closely as you like.
What is wrong with: "A problem with exponentially many candidates must be hard."::Shortest path and spanning tree also have huge numbers of candidates but are in P.

## Sequences
#flashcards/oc/ch40/order
Put in order: Proving that a problem is NP-complete::Show that the problem is in NP by describing a certificate and verifier → Choose a known NP-complete problem → Describe a map from its instances to instances of the new problem → Show that the map takes polynomial time → Prove that yes-instances map to yes-instances → Prove that a yes answer on the mapped instance means the original was yes
Put in order: Using a reduction from A to B to solve A::Take an instance of A → Apply the polynomial-time map to get an instance of B → Run the algorithm for B → Return its answer as the answer for A

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
