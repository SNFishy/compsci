---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 17
page: "simple"
tags: ["oc/ch17", "oc/simple"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 17"]]})
```

> [!tabs]
> [[17 Source Notes|Source]] **Simple** [[17 Derivations|Proofs]] [[17 Flashcards|Flashcards]] [[17 Practice Questions|Questions]] [[17 Exam Paper|Paper]] [[17 Definitions|Defs]] [[17 Equations|Eqns]] [[16 Simple Notes|◀ 16]] [[18 Simple Notes|18 ▶]]

# 17 · Models of computation (simple)

> [!lede]
> Chapter 17 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 17, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 17})
```

> [!oneline] In one sentence
> Very simple imaginary machines show us which jobs a computer can do, and prove that some jobs can never be done by any computer.

Think of a turnstile at a station. It is either locked or unlocked. A ticket unlocks it, and a push locks it again. It does not remember how many people have passed, only which state it is in now. That is a finite state machine.

Now give a machine a pencil, a rubber and an endless strip of paper. It can only look at one square at a time and follow a short list of rules. Surprisingly, that is enough to do anything a modern computer can do. That is a Turing machine, and any limit on what it can do is a limit on every computer.

## Machines with states (17.1, 17.2)
- A [[17 Definitions#Finite state machine|finite state machine]] is always in one state, and inputs move it to another.
- If it ends in an [[17 Definitions#Accepting state|accepting state]], the string is accepted.
- A [[17 Definitions#Mealy machine|Mealy machine]] also gives an output on each move.

## Describing strings (17.3, 17.4)
- A [[17 Definitions#Regular expression|regular expression]] describes a pattern: `*` is zero or more, `+` is one or more, `?` is zero or one.
- Regular expressions and finite state automata can describe exactly the same languages.
- [[17 Definitions#Backus-Naur Form|BNF]] uses rules that can call themselves, so it can describe matched brackets.

## Turing machines (17.5)
- A [[17 Definitions#Turing machine|Turing machine]] has states, symbols, an endless tape and a read/write head.
- A [[17 Definitions#Universal Turing machine|universal Turing machine]] can act like any other Turing machine.

## Limits (17.6)
- The [[17 Definitions#Halting problem|halting problem]] cannot be solved for every program.
- Impossible to solve is different from too slow to solve.

## Common mistakes
- Forgetting that `*` allows zero copies.
- Following a transition from the wrong state when tracing.
- Saying that nobody can ever tell whether a program stops. For many programs we can.

## Links to related chapters
- [[13 Simple Notes|13 · Searching, sorting and Big-O]]: tractable and intractable problems.
- [[11 Simple Notes|11 · Operating systems and translators]]: compilers use regular expressions and grammars.
- [[41 Simple Notes|41 · Automata and computability]]: the same ideas with full proofs.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 17})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 17, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
