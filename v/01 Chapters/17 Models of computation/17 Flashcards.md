---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 17
page: "flashcards"
tags: ["oc/ch17", "oc/flashcards"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 17"]]})
```

> [!tabs]
> [[17 Source Notes|Source]] [[17 Simple Notes|Simple]] [[17 Derivations|Proofs]] **Flashcards** [[17 Practice Questions|Questions]] [[17 Exam Paper|Paper]] [[17 Definitions|Defs]] [[17 Equations|Eqns]] [[16 Flashcards|◀ 16]] [[18 Flashcards|18 ▶]]

# 17 · Flashcards

> [!lede]
> 80 flashcards for chapter 17. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch17/definitions
Define: Finite state machine::A model with a fixed number of states that moves between them according to its input.
Define: Accepting state::A state that means the input string is accepted if the machine is in it when the input ends.
Define: State transition table::A table that gives the next state for every pair of current state and input.
Define: Mealy machine::A finite state machine whose output depends on the current state and the current input.
Define: Regular expression::A notation that describes a set of strings using symbols for repetition, choice and grouping.
Define: Regular language::A set of strings that can be described by a regular expression or accepted by a finite state automaton.
Define: Context-free language::A set of strings that can be described by a grammar whose rules each replace one non-terminal.
Define: Backus-Naur Form::A notation that defines the syntax of a language with rules built from terminals and non-terminals.
Define: Terminal::A symbol in a grammar that appears in the final string and is not replaced any further.
Define: Turing machine::A model of computation with a finite set of states, a tape of symbols and a head that reads, writes and moves.
Define: Universal Turing machine::A Turing machine that can simulate any other Turing machine when given its description and input.
Define: Halting problem::The problem of deciding, for any program and input, whether the program will eventually stop.
Define: Undecidable problem::A yes or no problem for which no algorithm can give the right answer for every input.

## Name the term
#flashcards/oc/ch17/terms
Which term means: A model with a fixed number of states that moves between them according to its input.::Finite state machine
Which term means: A state that means the input string is accepted if the machine is in it when the input ends.::Accepting state
Which term means: A table that gives the next state for every pair of current state and input.::State transition table
Which term means: A finite state machine whose output depends on the current state and the current input.::Mealy machine
Which term means: A notation that describes a set of strings using symbols for repetition, choice and grouping.::Regular expression
Which term means: A set of strings that can be described by a regular expression or accepted by a finite state automaton.::Regular language
Which term means: A set of strings that can be described by a grammar whose rules each replace one non-terminal.::Context-free language
Which term means: A notation that defines the syntax of a language with rules built from terminals and non-terminals.::Backus-Naur Form
Which term means: A symbol in a grammar that appears in the final string and is not replaced any further.::Terminal
Which term means: A model of computation with a finite set of states, a tape of symbols and a head that reads, writes and moves.::Turing machine
Which term means: A Turing machine that can simulate any other Turing machine when given its description and input.::Universal Turing machine
Which term means: The problem of deciding, for any program and input, whether the program will eventually stop.::Halting problem
Which term means: A yes or no problem for which no algorithm can give the right answer for every input.::Undecidable problem

## Equations
#flashcards/oc/ch17/equations
State the formula for: Transition function of a Turing machine::$\delta(\text{state}, \text{read}) = (\text{new state}, \text{write}, \text{move})$
In $\delta(\text{state}, \text{read}) = (\text{new state}, \text{write}, \text{move})$, what does each symbol mean?::$\delta$ = the transition function, $\text{read}$ = symbol under the head, $\text{write}$ = symbol that replaces it, $\text{move}$ = left or right
When do you use: Transition function of a Turing machine?::Use when tracing or writing the rules of a Turing machine.
State the formula for: Rows in a state transition table::$\text{rows} = s \times k$
In $\text{rows} = s \times k$, what does each symbol mean?::$s$ = number of states, $k$ = number of input symbols
When do you use: Rows in a state transition table?::Use when checking that a table covers every case.
State the formula for: Strings of a given length::$N = k^{n}$
In $N = k^{n}$, what does each symbol mean?::$N$ = number of different strings, $k$ = number of symbols in the alphabet, $n$ = length of each string
When do you use: Strings of a given length?::Use when counting how many inputs of one length a machine could be given.
State the formula for: Same power::$\text{regular expressions} \equiv \text{finite state automata}$
In $\text{regular expressions} \equiv \text{finite state automata}$, what does each symbol mean?::$\equiv$ = describe exactly the same set of languages
When do you use: Same power?::Use when asked whether a language is regular: find either one.

## Key facts
#flashcards/oc/ch17/facts
What is the difference between an FSA and a Mealy machine?::An FSA accepts or rejects a string. A Mealy machine produces an output on each transition.
How is an accepting state drawn?::As a double circle.
What does the regular expression ab*c match?::An a, then zero or more b's, then a c.
What does a ? mean in a regular expression?::Zero or one of the item before it.
What is a non-terminal in BNF?::A named part, in angle brackets, that is defined by another rule.
Name the four parts of a Turing machine.::A finite set of states, a finite alphabet, an infinite tape and a read/write head.
What does a universal Turing machine read from its tape?::A description of another Turing machine and that machine's input.
What did the halting problem show?::Some problems cannot be solved by any computer.
Why can BNF describe things that regular expressions cannot?::Its rules can be recursive, so it can match nested parts such as brackets.
Which set is not countable, the natural numbers or the real numbers?::The real numbers.

## Explain why
#flashcards/oc/ch17/why
Why can no finite state machine check that a string has equal numbers of a's and b's?::It would have to remember a count that can grow without limit. It has only a fixed number of states, so it can remember only a limited amount.
Why is a Turing machine more powerful than a finite state machine?::It can write to its tape and move back to read it again. The tape gives it unlimited memory.
Why is the universal Turing machine important?::It shows that one general machine can carry out any algorithm if it is given a description of it as data. This is the idea behind the stored program computer.
Why does the halting problem matter to programmers?::It proves that no tool can check every program for endless loops. More generally, it shows that some problems have no algorithm.

## True or false
#flashcards/oc/ch17/truefalse
True or false: The regular expression `ab*` matches the string a.::True. The star allows zero copies of b.
True or false: A finite state machine can be in two states at the same time in these models.::False. It is always in exactly one state.
True or false: Every regular language can be described in BNF.::True. Regular languages are a subset of the context-free languages.
True or false: The halting problem can be solved for some particular programs.::True. It is only a single method for all programs that is impossible.
True or false: A Turing machine can do more than any real computer program can, because it is faster.::False. Speed is not part of the model. Its power comes from unlimited memory, and it can compute what any program can compute.
True or false: Intractable and undecidable mean the same thing.::False. Intractable problems can be solved but take too long. Undecidable problems have no algorithm at all.
True or false: A Mealy machine must have an accepting state.::False. Its result is its output, so it does not accept or reject.

## Quick questions
#flashcards/oc/ch17/mcq
Which string is matched by the regular expression `a+b?c`?::aac (One or more a, then at most one b, then c.)
A finite state machine has 5 states and an alphabet of 3 symbols. How many transitions does a complete state transition table have?::15 (One for each pair of state and symbol: $5 \times 3$.)
What can be described in BNF but not by a regular expression?::Correctly nested brackets of any depth (Nesting needs a recursive rule.)
In a Turing machine, what does $\delta(S_1, 0) = (S_2, 1, \rightarrow)$ mean?::In S1 reading 0: write 1, move right and go to S2 (The left side is the state and the symbol read. The right side is the new state, symbol to write and move.)
Which statement about the halting problem is correct?::No algorithm can solve it for every program and input (It is undecidable in general, though particular programs can be shown to stop.)
In a Mealy machine the output depends on::the current state and the input (Outputs are written on the transitions.)
What does a universal Turing machine do?::Simulates any other Turing machine from its description (It reads the rules of another machine as data.)
Which regular expression matches every binary string that ends in 0, and nothing else?::`(0|1)*0` (Any mixture of 0 and 1, then a final 0.)

## Cause and effect
#flashcards/oc/ch17/cause
What does this lead to: An input string ends when the machine is in a non-accepting state?::The string is rejected
What does this lead to: A language needs counting without limit?::No finite state machine can accept it
What does this lead to: A BNF rule refers to itself?::It can describe strings of any length
What does this lead to: A Turing machine has no rule for its state and symbol?::It stops
What does this lead to: A halting checker is assumed to exist?::A program can be built that makes it wrong
What does this lead to: A regular expression has a star?::The matching machine has a loop

## Common mistakes
#flashcards/oc/ch17/mistakes
What is wrong with: "The expression `ab*` means any number of copies of ab."::The star applies only to the b. Use `(ab)*` for repeated ab.
What is wrong with: "A finite state machine remembers all the input it has read."::It remembers only which state it is in.
What is wrong with: "The halting problem is unsolvable because computers are too slow."::It is a logical impossibility. A faster computer would not help.
What is wrong with: "A Turing machine is a real computer that Turing built."::It is an abstract model used to reason about what can be computed.
What is wrong with: "A plus and a star mean the same."::Star allows zero copies, plus needs at least one.

## Sequences
#flashcards/oc/ch17/order
Put in order: Checking a string with a finite state automaton::Start in the start state → Read the next symbol of the string → Follow the transition for that symbol from the current state → Repeat until there are no symbols left → Accept if the current state is an accepting state, otherwise reject
Put in order: One step of a Turing machine::Read the symbol under the head → Find the rule for the current state and that symbol → Write the new symbol in the cell → Move the head one cell left or right → Change to the new state

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
