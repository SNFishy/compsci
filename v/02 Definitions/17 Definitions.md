---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 17
page: "defs"
tags: ["oc/ch17", "oc/definitions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 17"]]})
```

> [!tabs]
> [[17 Source Notes|Source]] [[17 Simple Notes|Simple]] [[17 Derivations|Proofs]] [[17 Flashcards|Flashcards]] [[17 Practice Questions|Questions]] [[17 Exam Paper|Paper]] **Defs** [[17 Equations|Eqns]] [[16 Definitions|◀ 16]] [[18 Definitions|18 ▶]]

# 17 · Definitions

> [!hero] Chapter 17: Models of computation

> [!lede]
> Chapter 17: Models of computation

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Finite state machine
A model with a fixed number of states that moves between them according to its input.

### Accepting state
A state that means the input string is accepted if the machine is in it when the input ends.

### State transition table
A table that gives the next state for every pair of current state and input.

### Mealy machine
A finite state machine whose output depends on the current state and the current input.

### Regular expression
A notation that describes a set of strings using symbols for repetition, choice and grouping.

### Regular language
A set of strings that can be described by a regular expression or accepted by a finite state automaton.

### Context-free language
A set of strings that can be described by a grammar whose rules each replace one non-terminal.

### Backus-Naur Form
A notation that defines the syntax of a language with rules built from terminals and non-terminals.

### Terminal
A symbol in a grammar that appears in the final string and is not replaced any further.

### Turing machine
A model of computation with a finite set of states, a tape of symbols and a head that reads, writes and moves.

### Universal Turing machine
A Turing machine that can simulate any other Turing machine when given its description and input.

### Halting problem
The problem of deciding, for any program and input, whether the program will eventually stop.

### Undecidable problem
A yes or no problem for which no algorithm can give the right answer for every input.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
