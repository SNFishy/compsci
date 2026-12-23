---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 41
page: "defs"
tags: ["oc/ch41", "oc/definitions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 41"]]})
```

> [!tabs]
> [[41 Source Notes|Source]] [[41 Simple Notes|Simple]] [[41 Derivations|Proofs]] [[41 Flashcards|Flashcards]] [[41 Practice Questions|Questions]] [[41 Exam Paper|Paper]] **Defs** [[41 Equations|Eqns]] [[40 Definitions|◀ 40]] [[42 Definitions|42 ▶]]

# 41 · Definitions

> [!hero] Chapter 41: Automata and computability

> [!lede]
> Chapter 41: Automata and computability

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Language
A set of strings over an alphabet.

### DFA
A finite automaton with exactly one transition for each state and symbol.

### NFA
A finite automaton that may have several or no transitions for a symbol, and accepts if some path accepts.

### Regular language
A language recognised by some finite automaton.

### Subset construction
A way to turn an NFA into a DFA whose states are sets of NFA states.

### Pumping lemma
Every long enough string in a regular language has a middle part near its start that can be repeated freely.

### Context-free grammar
A set of rules, each replacing one variable by a string of variables and terminals.

### Ambiguous grammar
A grammar in which some string has more than one parse tree.

### Pushdown automaton
A finite automaton with an unlimited stack.

### Decidable
Having a Turing machine that halts on every input with the correct answer.

### Recognisable
Having a Turing machine that accepts exactly the strings in the language but may not halt on others.

### Halting problem
The undecidable question of whether a given program halts on a given input.

### Rice's theorem
Every non-trivial property of the language recognised by a program is undecidable.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
