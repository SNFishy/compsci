---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 19
page: "eqns"
tags: ["oc/ch19", "oc/equations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 19"]]})
```

> [!tabs]
> [[19 Source Notes|Source]] [[19 Simple Notes|Simple]] [[19 Derivations|Proofs]] [[19 Flashcards|Flashcards]] [[19 Practice Questions|Questions]] [[19 Exam Paper|Paper]] [[19 Definitions|Defs]] **Eqns** [[18 Equations|◀ 18]] [[20 Equations|20 ▶]]

# 19 · Equations

> [!hero] Chapter 19: Logic, sets and relations

> [!lede]
> Chapter 19: Logic, sets and relations

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Implication rewritten
$$ P \rightarrow Q \equiv \neg P \lor Q \equiv \neg Q \rightarrow \neg P $$
where $P$ = the hypothesis, $Q$ = the conclusion
Use when simplifying a formula or choosing an easier statement to prove.

### Negating quantifiers
$$ \neg \forall x\, P(x) \equiv \exists x\, \neg P(x) $$
where $P(x)$ = a predicate about x
Use when finding what a counterexample must look like.

### De Morgan's law for sets
$$ \overline{A \cup B} = \overline{A} \cap \overline{B} $$
where $\overline{A}$ = the complement of A in the universal set
Use when simplifying set expressions or conditions in code.

### Size of a power set and a product
$$ \lvert \mathcal{P}(A) \rvert = 2^{\lvert A \rvert}, \qquad \lvert A \times B \rvert = \lvert A \rvert \lvert B \rvert $$
where $\lvert A \rvert$ = number of elements of a finite set A
Use when counting subsets, bitmasks or pairs.

### Inclusion-exclusion for two sets
$$ \lvert A \cup B \rvert = \lvert A \rvert + \lvert B \rvert - \lvert A \cap B \rvert $$
where $\lvert A \cap B \rvert$ = number of elements in both sets
Use when counting a union of sets that overlap.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
