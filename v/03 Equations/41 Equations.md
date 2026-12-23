---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 41
page: "eqns"
tags: ["oc/ch41", "oc/equations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 41"]]})
```

> [!tabs]
> [[41 Source Notes|Source]] [[41 Simple Notes|Simple]] [[41 Derivations|Proofs]] [[41 Flashcards|Flashcards]] [[41 Practice Questions|Questions]] [[41 Exam Paper|Paper]] [[41 Definitions|Defs]] **Eqns** [[40 Equations|◀ 40]] [[42 Equations|42 ▶]]

# 41 · Equations

> [!hero] Chapter 41: Automata and computability

> [!lede]
> Chapter 41: Automata and computability

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Size of the subset construction
$$ \lvert Q_{DFA} \rvert \le 2^{\lvert Q_{NFA} \rvert} $$
where $Q_{DFA}$ = states of the DFA, $Q_{NFA}$ = states of the NFA
Use for bounding the cost of removing nondeterminism. Some languages need close to this many.

### Pumping lemma
$$ w = xyz, \quad \lvert xy \rvert \le p, \quad \lvert y \rvert \ge 1, \quad xy^iz \in L \text{ for all } i \ge 0 $$
where $p$ = pumping length, $w$ = any string in $L$ of length at least $p$, $i$ = number of copies of $y$
Use for proving by contradiction that a language is not regular.

### Remainder automaton
$$ \delta(r, b) = (2r + b) \bmod k $$
where $r$ = remainder so far, $b$ = next bit, $k$ = divisor
Use for recognising binary numbers divisible by $k$, most significant bit first.

### Decidable means recognisable both ways
$$ L \text{ decidable} \iff L \text{ and } \overline{L} \text{ recognisable} $$
where $L$ = a language, $\overline{L}$ = its complement
Use for showing that a language is not recognisable, such as the complement of the halting problem.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
