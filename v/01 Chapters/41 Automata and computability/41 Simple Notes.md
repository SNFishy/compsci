---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 41
page: "simple"
tags: ["oc/ch41", "oc/simple"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 41"]]})
```

> [!tabs]
> [[41 Source Notes|Source]] **Simple** [[41 Derivations|Proofs]] [[41 Flashcards|Flashcards]] [[41 Practice Questions|Questions]] [[41 Exam Paper|Paper]] [[41 Definitions|Defs]] [[41 Equations|Eqns]] [[40 Simple Notes|◀ 40]] [[42 Simple Notes|42 ▶]]

# 41 · Automata and computability (simple)

> [!lede]
> Chapter 41 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 41, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 41})
```

> [!oneline] In one sentence
> The more memory a machine has, the more patterns it can recognise, but some questions defeat every possible machine.

A ticket barrier has a tiny memory: it is either locked or unlocked. It can answer simple questions about what has happened so far, but it cannot count without limit. That is a finite automaton. Give a machine a pile of plates, where only the top plate can be reached, and it can match opening and closing brackets. Give it unlimited paper and it can do anything a computer can.

Even then there are limits. No program can look at every other program and always say correctly whether it will finish. If one did exist, you could build a program that does the opposite of whatever it predicts.

## Finite automata (41.1, 41.2)
- A [[41 Definitions#DFA|DFA]] is always in exactly one state.
- An [[41 Definitions#NFA|NFA]] may have several choices and accepts if any of them works.
- The [[41 Definitions#Subset construction|subset construction]] shows that both have the same power.

## Patterns and their limits (41.3, 41.4)
- Regular expressions and finite automata describe the same languages.
- The [[41 Definitions#Pumping lemma|pumping lemma]] shows that a language is not regular.
- Matching equal numbers of 0s and 1s needs unlimited counting, so no DFA can do it.

## Grammars (41.5)
- A [[41 Definitions#Context-free grammar|context-free grammar]] builds strings with replacement rules.
- It matches a machine with a stack, and it can handle nested brackets.

## What cannot be computed (41.6, 41.7)
- Decidable means that a program always stops with the right answer.
- The halting problem is not decidable.
- [[41 Definitions#Rice's theorem|Rice's theorem]] says that no program can decide any interesting fact about what programs do.

## Common mistakes
- Using the pumping lemma to prove that a language is regular. It cannot do that.
- Swapping accepting states in an NFA to get the complement. Convert it to a DFA first.
- Thinking that a faster computer could solve the halting problem.

## Links to related chapters
- [[17 Simple Notes|17 · Models of computation]]: finite state machines and Turing machines at A-level.
- [[40 Simple Notes|40 · P, NP and NP-completeness]]: reductions again, but about speed.
- [[19 Simple Notes|19 · Logic, sets and relations]]: the set language used throughout.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 41})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 41, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
