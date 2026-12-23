---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 17
page: "source"
tags: ["oc/ch17", "oc/source"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 17"]]})
```

> [!tabs]
> **Source** [[17 Simple Notes|Simple]] [[17 Derivations|Proofs]] [[17 Flashcards|Flashcards]] [[17 Practice Questions|Questions]] [[17 Exam Paper|Paper]] [[17 Definitions|Defs]] [[17 Equations|Eqns]] [[16 Source Notes|◀ 16]] [[18 Source Notes|18 ▶]]

# 17 · Models of computation

> [!lede]
> The full notes for chapter 17, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 17 · Source Notes
> Written for this site from the AQA and OCR A-level Computer Science specifications; read alongside *Introduction to Theory of Computation* (Maheshwari, Smid) and Isaac Computer Science, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 17, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 17})
```

## Contents
[[#17.1 Finite state machines|17.1]] · [[#17.2 Mealy machines|17.2]] · [[#17.3 Sets and regular expressions|17.3]] · [[#17.4 Context-free languages and BNF|17.4]] · [[#17.5 Turing machines|17.5]] · [[#17.6 What cannot be computed|17.6]]

## 17.1 Finite state machines

> [!sec]- Read 17.1
> A **finite state machine** (FSM) is a model with a fixed number of states. It is in one state at a time, and each input moves it to another state (or keeps it where it is). A **state transition diagram** draws the states as circles and the transitions as labelled arrows. An arrow from nowhere marks the start state.
>
> A **finite state automaton** (FSA) is an FSM with no output. It answers yes or no: it reads a string one symbol at a time and accepts it if it ends in an **accepting state**, drawn as a double circle.
>
> A **state transition table** holds the same information as the diagram. This one accepts binary strings that contain an even number of 1s:
>
> | Current state | Input | Next state |
> |---|---|---|
> | S0 (start, accepting) | 0 | S0 |
> | S0 | 1 | S1 |
> | S1 | 0 | S1 |
> | S1 | 1 | S0 |
>
> ```python
> table = {("S0", "0"): "S0", ("S0", "1"): "S1",
>          ("S1", "0"): "S1", ("S1", "1"): "S0"}
>
> def accepts(text, state="S0", accepting=("S0",)):
>     for symbol in text:
>         state = table[(state, symbol)]
>     return state in accepting
>
> print(accepts("10110"))   # False
> print(accepts("1001"))    # True
> ```
>
> > [!example] Tracing the input 10110
> > Start in S0.
> > Read 1: go to S1. Read 0: stay in S1. Read 1: go to S0. Read 1: go to S1. Read 0: stay in S1.
> > The string ends in S1, which is not an accepting state, so it is rejected. It has three 1s, an odd number.
>
> An FSM has no memory apart from its current state, so it can remember only a limited amount. It can check whether a count is even, but it cannot count without limit.


## 17.2 Mealy machines

> [!sec]- Read 17.2
> A **Mealy machine** is a finite state machine that produces an output on every transition. The output depends on both the current state and the input. An arrow is labelled with the input, a separator and the output, for example `1 / 0`. The machine has no accepting states, because its result is the string of outputs.
>
> This machine outputs 1 each time it has just read the pattern 01, and otherwise outputs 0:
>
> | Current state | Input | Output | Next state |
> |---|---|---|---|
> | A (start) | 0 | 0 | B |
> | A | 1 | 0 | A |
> | B (last symbol was 0) | 0 | 0 | B |
> | B | 1 | 1 | A |
>
> > [!example] Running the pattern detector on 0010110
> > Start in A.
> > 0: output 0, go to B. 0: output 0, stay in B. 1: output 1, go to A.
> > 0: output 0, go to B. 1: output 1, go to A. 1: output 0, stay in A. 0: output 0, go to B.
> > The output is 0010100. It has a 1 at each place where 01 has just been completed.
>
> The way to design such a machine is to ask what must be remembered at each point and to give one state to each answer. Here the only useful fact is whether the last symbol was a 0, so two states are enough. Vending machines, traffic lights, ciphers that shift letters and serial binary adders can all be modelled this way. In a binary adder the state is the carry.


## 17.3 Sets and regular expressions

> [!sec]- Read 17.3
> A **set** is an unordered collection of different values, such as {0, 1}. It may be finite, or infinite like the natural numbers. A set is **countable** if its members can be listed so that each is matched with a natural number. The natural numbers are countable, and the real numbers are not.
>
> A **regular expression** is a short way to describe a set of strings.
>
> | Symbol | Meaning | Example | Matches |
> |---|---|---|---|
> | `*` | zero or more | `ab*` | a, ab, abb, ... |
> | `+` | one or more | `ab+` | ab, abb, ... |
> | `?` | zero or one | `ab?` | a, ab |
> | bar | either side | see code | a or b |
> | `( )` | groups symbols | `(ab)*` | empty, ab, abab, ... |
>
> ```python
> import re
> for pattern in ["ab*c", "(ab)+", "a(b|c)?d"]:
>     hits = [s for s in ["ac", "abbc", "abab", "ab", "ad", "acd", "abcd"] if re.fullmatch(pattern, s)]
>     print(pattern, hits)
> # ab*c ['ac', 'abbc']
> # (ab)+ ['abab', 'ab']
> # a(b|c)?d ['ad', 'acd']
> ```
>
> A **regular language** is any set of strings that a regular expression can describe. The key result is that regular expressions and finite state automata have exactly the same power: for every regular expression there is an FSA that accepts the same strings, and the other way round. A star becomes a loop, a choice becomes two arrows leaving one state, and a sequence becomes a chain of states.
>
> A machine with $n$ states must visit some state twice while reading $n$ or more symbols, so it cannot tell apart all the counts it may have seen. That is why no regular expression describes the strings with some number of a's followed by the same number of b's.


## 17.4 Context-free languages and BNF

> [!sec]- Read 17.4
> Matching brackets need more power than a regular expression has. A **context-free language** is one that can be described by rules in which each named part is replaced by a pattern, whatever is around it. The usual notation is **Backus-Naur Form** (BNF), where names in angle brackets are non-terminals, which are defined by further rules, and other symbols are terminals, which appear in the final text. The bar means "or".
>
> ```text
> <integer>  ::= <digit> | <digit><integer>
> <digit>    ::= 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9
> <balanced> ::= () | (<balanced>) | <balanced><balanced>
> ```
>
> BNF can use a rule inside itself. This **recursive rule** is what lets a short definition describe strings of any length, and it is also what lets BNF match nested brackets.
>
> > [!example] Is 407 an integer by these rules?
> > 407 is a digit, 4, followed by 07. So 07 must be an integer.
> > 07 is a digit, 0, followed by 7. So 7 must be an integer.
> > 7 is a digit, and a single digit is an integer.
> > So 407 is valid. The string 4a7 is not, because a is not a digit.
>
> A **syntax diagram** shows the same rules as a railway track: rectangles are non-terminals, ovals are terminals, and any route from left to right gives a valid string. Compilers use grammars like these to check the syntax of a program. Every regular language is also context-free, but not the reverse, so BNF can describe everything a regular expression can and more.


## 17.5 Turing machines

> [!sec]- Read 17.5
> A **Turing machine** is a model of computation with four parts: a finite set of states, a finite alphabet of symbols (including a blank), an infinite tape divided into cells, and a read/write head that moves along the tape. The program is a set of transition rules. AQA questions often use a tape that is infinite in one direction only.
>
> A rule is written as a **transition function**, such as $\delta(S_0, 1) = (S_0, 0, \rightarrow)$. It means: in state $S_0$ reading 1, go to state $S_0$, write 0 and move right. The machine stops when it reaches a halting state or has no rule to apply.
>
> ```python
> def turing(tape, rules, state="S0", blank="_"):
>     tape, pos, steps = list(tape), 0, 0
>     while (state, tape[pos]) in rules:
>         state, tape[pos], move = rules[(state, tape[pos])]
>         pos += 1 if move == "R" else -1
>         steps += 1
>         if pos == len(tape):
>             tape.append(blank)
>     return "".join(tape).strip(blank), state, steps
>
> flip = {("S0", "0"): ("S0", "1", "R"), ("S0", "1"): ("S0", "0", "R"),
>         ("S0", "_"): ("Halt", "_", "R")}
> print(turing("10110", flip))   # ('01001', 'Halt', 6)
> ```
>
> Unlike a finite state machine, a Turing machine can write on its tape and move both ways, so it has unlimited memory. No model that is more powerful has been found. A Turing machine can do anything that any computer program can do, so it gives a definition of what is **computable**: a problem is computable if some Turing machine can solve it.
>
> A **universal Turing machine** can simulate any other Turing machine. It reads a description of that machine from its tape, along with that machine's input, and carries out its steps. This is the idea behind the stored program computer: instructions are data that a general machine can follow.


## 17.6 What cannot be computed

> [!sec]- Read 17.6
> Some problems have no algorithm at all. A **decision problem** is a question with a yes or no answer. It is **undecidable** if no algorithm gives the right answer for every input.
>
> The **halting problem** asks: given any program and its input, will the program eventually stop, or will it run for ever? Turing proved in 1936 that no program can answer this for every case. The proof is by contradiction. Suppose a function `halts(program, data)` always gave the right answer. Then we could write:
>
> ```python
> def halts(program, data):
>     raise NotImplementedError("no correct version can exist")
>
> def trouble(program):
>     if halts(program, program):
>         while True:
>             pass
>     return "stopped"
> ```
>
> Now ask what `trouble(trouble)` does. If `halts` says that it stops, it loops for ever. If `halts` says that it loops, it stops. Either way `halts` is wrong, so it cannot exist.
>
> It is still possible to show that particular programs stop. What is impossible is one method that works for all programs. This shows that some problems cannot be solved by a computer however fast it is. That is different from an **intractable problem**, which can be solved but takes too long to be practical.
>
> **Where the boards differ:** finite state machines, regular expressions, BNF, Turing machines and the halting problem are examined by AQA 7517. OCR H446 does not list these models by name, but its work on computational methods asks what makes a problem solvable by a computer, and compiler syntax analysis uses the same ideas.

## Key Terms

[[17 Definitions#Finite state machine|finite state machine]], [[17 Definitions#Accepting state|accepting state]], [[17 Definitions#State transition table|state transition table]], [[17 Definitions#Mealy machine|mealy machine]], [[17 Definitions#Regular expression|regular expression]], [[17 Definitions#Regular language|regular language]], [[17 Definitions#Context-free language|context-free language]], [[17 Definitions#Backus-Naur Form|backus-naur form]], [[17 Definitions#Terminal|terminal]], [[17 Definitions#Turing machine|turing machine]], [[17 Definitions#Universal Turing machine|universal turing machine]], [[17 Definitions#Halting problem|halting problem]], [[17 Definitions#Undecidable problem|undecidable problem]]

## Summary

Simple abstract machines and notations that show what computers can recognise, describe and calculate, and what they never can.

---
Worked problems are in [[17 Practice Questions]] and the chapter paper is [[17 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 17})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 17, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
