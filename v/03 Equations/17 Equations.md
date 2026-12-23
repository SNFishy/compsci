---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 17
page: "eqns"
tags: ["oc/ch17", "oc/equations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 17"]]})
```

> [!tabs]
> [[17 Source Notes|Source]] [[17 Simple Notes|Simple]] [[17 Derivations|Proofs]] [[17 Flashcards|Flashcards]] [[17 Practice Questions|Questions]] [[17 Exam Paper|Paper]] [[17 Definitions|Defs]] **Eqns** [[16 Equations|◀ 16]] [[18 Equations|18 ▶]]

# 17 · Equations

> [!hero] Chapter 17: Models of computation

> [!lede]
> Chapter 17: Models of computation

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Transition function of a Turing machine
$$ \delta(\text{state}, \text{read}) = (\text{new state}, \text{write}, \text{move}) $$
where $\delta$ = the transition function, $\text{read}$ = symbol under the head, $\text{write}$ = symbol that replaces it, $\text{move}$ = left or right
Use when tracing or writing the rules of a Turing machine.

### Rows in a state transition table
$$ \text{rows} = s \times k $$
where $s$ = number of states, $k$ = number of input symbols
Use when checking that a table covers every case.

### Strings of a given length
$$ N = k^{n} $$
where $N$ = number of different strings, $k$ = number of symbols in the alphabet, $n$ = length of each string
Use when counting how many inputs of one length a machine could be given.

### Same power
$$ \text{regular expressions} \equiv \text{finite state automata} $$
where $\equiv$ = describe exactly the same set of languages
Use when asked whether a language is regular: find either one.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
