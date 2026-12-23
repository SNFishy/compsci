---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 41
page: "flashcards"
tags: ["oc/ch41", "oc/flashcards"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 41"]]})
```

> [!tabs]
> [[41 Source Notes|Source]] [[41 Simple Notes|Simple]] [[41 Derivations|Proofs]] **Flashcards** [[41 Practice Questions|Questions]] [[41 Exam Paper|Paper]] [[41 Definitions|Defs]] [[41 Equations|Eqns]] [[40 Flashcards|◀ 40]] [[42 Flashcards|42 ▶]]

# 41 · Flashcards

> [!lede]
> 81 flashcards for chapter 41. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch41/definitions
Define: Language::A set of strings over an alphabet.
Define: DFA::A finite automaton with exactly one transition for each state and symbol.
Define: NFA::A finite automaton that may have several or no transitions for a symbol, and accepts if some path accepts.
Define: Regular language::A language recognised by some finite automaton.
Define: Subset construction::A way to turn an NFA into a DFA whose states are sets of NFA states.
Define: Pumping lemma::Every long enough string in a regular language has a middle part near its start that can be repeated freely.
Define: Context-free grammar::A set of rules, each replacing one variable by a string of variables and terminals.
Define: Ambiguous grammar::A grammar in which some string has more than one parse tree.
Define: Pushdown automaton::A finite automaton with an unlimited stack.
Define: Decidable::Having a Turing machine that halts on every input with the correct answer.
Define: Recognisable::Having a Turing machine that accepts exactly the strings in the language but may not halt on others.
Define: Halting problem::The undecidable question of whether a given program halts on a given input.
Define: Rice's theorem::Every non-trivial property of the language recognised by a program is undecidable.

## Name the term
#flashcards/oc/ch41/terms
Which term means: A set of strings over an alphabet.::Language
Which term means: A finite automaton with exactly one transition for each state and symbol.::DFA
Which term means: A finite automaton that may have several or no transitions for a symbol, and accepts if some path accepts.::NFA
Which term means: A language recognised by some finite automaton.::Regular language
Which term means: A way to turn an NFA into a DFA whose states are sets of NFA states.::Subset construction
Which term means: Every long enough string in a regular language has a middle part near its start that can be repeated freely.::Pumping lemma
Which term means: A set of rules, each replacing one variable by a string of variables and terminals.::Context-free grammar
Which term means: A grammar in which some string has more than one parse tree.::Ambiguous grammar
Which term means: A finite automaton with an unlimited stack.::Pushdown automaton
Which term means: Having a Turing machine that halts on every input with the correct answer.::Decidable
Which term means: Having a Turing machine that accepts exactly the strings in the language but may not halt on others.::Recognisable
Which term means: The undecidable question of whether a given program halts on a given input.::Halting problem
Which term means: Every non-trivial property of the language recognised by a program is undecidable.::Rice's theorem

## Equations
#flashcards/oc/ch41/equations
State the formula for: Size of the subset construction::$\lvert Q_{DFA} \rvert \le 2^{\lvert Q_{NFA} \rvert}$
In $\lvert Q_{DFA} \rvert \le 2^{\lvert Q_{NFA} \rvert}$, what does each symbol mean?::$Q_{DFA}$ = states of the DFA, $Q_{NFA}$ = states of the NFA
When do you use: Size of the subset construction?::Use for bounding the cost of removing nondeterminism. Some languages need close to this many.
State the formula for: Pumping lemma::$w = xyz, \quad \lvert xy \rvert \le p, \quad \lvert y \rvert \ge 1, \quad xy^iz \in L \text{ for all } i \ge 0$
In $w = xyz, \quad \lvert xy \rvert \le p, \quad \lvert y \rvert \ge 1, \quad xy^iz \in L \text{ for all } i \ge 0$, what does each symbol mean?::$p$ = pumping length, $w$ = any string in $L$ of length at least $p$, $i$ = number of copies of $y$
When do you use: Pumping lemma?::Use for proving by contradiction that a language is not regular.
State the formula for: Remainder automaton::$\delta(r, b) = (2r + b) \bmod k$
In $\delta(r, b) = (2r + b) \bmod k$, what does each symbol mean?::$r$ = remainder so far, $b$ = next bit, $k$ = divisor
When do you use: Remainder automaton?::Use for recognising binary numbers divisible by $k$, most significant bit first.
State the formula for: Decidable means recognisable both ways::$L \text{ decidable} \iff L \text{ and } \overline{L} \text{ recognisable}$
In $L \text{ decidable} \iff L \text{ and } \overline{L} \text{ recognisable}$, what does each symbol mean?::$L$ = a language, $\overline{L}$ = its complement
When do you use: Decidable means recognisable both ways?::Use for showing that a language is not recognisable, such as the complement of the halting problem.

## Key facts
#flashcards/oc/ch41/facts
When does an NFA accept a string?::When at least one path of choices ends in an accepting state.
How many states can the subset construction give for an NFA with n states?::At most $2^n$.
What does Kleene's theorem say?::Regular expressions, NFAs and DFAs describe the same languages.
How do you complement a regular language?::Take a DFA for it and swap accepting and non-accepting states.
Which principle is behind the pumping lemma?::The pigeonhole principle: a long string must repeat a state.
Who chooses the split xyz in a pumping lemma proof?::The opponent, so your argument must cover every legal split.
Which machine matches context-free languages?::The nondeterministic pushdown automaton.
What is the time cost of the CYK algorithm?::$O(n^3)$ for a fixed grammar in Chomsky normal form.
Is the halting problem recognisable?::Yes. Run the program and accept if it halts.
What does Rice's theorem not cover?::Syntactic properties of the code and trivial properties.

## Explain why
#flashcards/oc/ch41/why
Why can no DFA recognise the strings with equal numbers of 0s followed by 1s?::It has a fixed number of states, so two different counts of 0s must lead to the same state, and it cannot then tell them apart.
Why does swapping accepting states fail for an NFA?::An NFA accepts if any path accepts. After the swap, a string with both an accepting and a rejecting path is accepted by both machines.
Why is the halting problem undecidable?::A decider could be used to build a program that does the opposite of the decider's prediction about itself, which is a contradiction.
Why is an ambiguous grammar a problem for a compiler?::One expression could have two parse trees with different meanings, so the compiler would not know which result was intended.
Why can no tool find every bug without false alarms?::Rice's theorem says that non-trivial facts about program behaviour are undecidable, so a tool must miss some errors or reject some good programs.

## True or false
#flashcards/oc/ch41/truefalse
True or false: NFAs can recognise languages that DFAs cannot.::False. The subset construction turns any NFA into an equivalent DFA.
True or false: Every finite language is regular.::True. It is a union of finitely many single strings.
True or false: If a language satisfies the pumping lemma, it is regular.::False. The lemma is a necessary condition, not a sufficient one.
True or false: The intersection of two regular languages is regular.::True. The product automaton recognises it.
True or false: The intersection of two context-free languages is always context-free.::False. It can be the language with equal numbers of a, b and c, which is not context-free.
True or false: Every decidable language is recognisable.::True. A decider is a recogniser that always halts.
True or false: A subset of a regular language is always regular.::False. The set of all strings is regular, and every language is a subset of it.

## Quick questions
#flashcards/oc/ch41/mcq
An NFA has 5 states. What is the largest number of states the subset construction can give?::32 (Each DFA state is a subset of the NFA's states, and there are 2 to the power 5.)
Which language is not regular?::Strings with n zeros followed by n ones (It needs unlimited counting.)
Which language is not context-free?::Strings of n a's, then n b's, then n c's (One stack cannot compare three counts.)
In a pumping lemma proof, what do you get to choose?::The string w and the number of repeats i (The opponent chooses p and the split.)
Which problem is undecidable?::Whether a program ever halts on a given input (The others can all be settled by a finite calculation.)
What does Rice's theorem say about "this program accepts at least one string"?::It is undecidable (It is a non-trivial property of the language recognised.)
If a language and its complement are both recognisable, the language is...::decidable (Run both recognisers in alternate steps, and one must accept.)
Which addition turns a finite automaton into a machine for the context-free languages?::An unlimited stack (Nondeterminism alone does not add power to finite automata.)

## Cause and effect
#flashcards/oc/ch41/cause
What does this lead to: A DFA with p states reads a string of length p or more?::Some state is visited twice, which creates a loop that can be pumped.
What does this lead to: The accepting states of a DFA are swapped?::The new machine recognises the complement.
What does this lead to: A finite automaton is given one unlimited stack?::It can recognise context-free languages such as balanced brackets.
What does this lead to: A second stack is added to a pushdown automaton?::It becomes as powerful as a Turing machine.
What does this lead to: A grammar gives a string two parse trees?::The grammar is ambiguous and the meaning of the string is unclear.
What does this lead to: A decider for problem B would give a decider for halting?::B is undecidable.

## Common mistakes
#flashcards/oc/ch41/mistakes
What is wrong with: "A nondeterministic machine picks a path at random."::It accepts if any path works. No probability is involved.
What is wrong with: "The pumping lemma can show that a language is regular."::It can only show that a language is not regular.
What is wrong with: "In a pumping proof you may choose a convenient split."::The split is chosen by the opponent. You must defeat every split that obeys the conditions.
What is wrong with: "The halting problem is unsolved but may be solved one day."::It has been proved that no algorithm can solve it for all programs.
What is wrong with: "Undecidable means that we can never know whether a particular program halts."::Many particular programs can be analysed. No single method works for all of them.

## Sequences
#flashcards/oc/ch41/order
Put in order: Proving that a language is not regular::Assume that the language is regular → Let p be the pumping length → Choose a string in the language of length at least p → Consider every legal split into x, y and z → Choose a number of repeats that takes the string out of the language → State the contradiction
Put in order: Subset construction::Start with the set containing the NFA's start state and its empty-move closure → Pick a set that has not been processed → For each symbol, collect all the states reachable from that set → Add any new set to the list of sets to process → Repeat until no new sets appear → Mark as accepting every set that contains an accepting NFA state

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
