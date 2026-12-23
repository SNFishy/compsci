---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 40
page: "defs"
tags: ["oc/ch40", "oc/definitions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 40"]]})
```

> [!tabs]
> [[40 Source Notes|Source]] [[40 Simple Notes|Simple]] [[40 Derivations|Proofs]] [[40 Flashcards|Flashcards]] [[40 Practice Questions|Questions]] [[40 Exam Paper|Paper]] **Defs** [[40 Equations|Eqns]] [[39 Definitions|◀ 39]] [[41 Definitions|41 ▶]]

# 40 · Definitions

> [!hero] Chapter 40: P, NP and NP-completeness

> [!lede]
> Chapter 40: P, NP and NP-completeness

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Decision problem
A problem whose answer is yes or no.

### P
The class of decision problems that can be solved in polynomial time.

### NP
The class of decision problems whose yes-instances have certificates that can be checked in polynomial time.

### Certificate
A piece of evidence, of polynomial length, that an instance is a yes-instance.

### Verifier
A polynomial-time algorithm that checks a certificate for an instance.

### Polynomial-time reduction
A polynomial-time map between problems that keeps yes as yes and no as no.

### NP-hard
At least as hard as every problem in NP, because each of them reduces to it.

### NP-complete
Both NP-hard and in NP.

### Literal
A Boolean variable or its negation.

### Independent set
A set of vertices with no edge between any two of them.

### Vertex cover
A set of vertices that includes at least one end of every edge.

### Clique
A set of vertices in which every pair is joined by an edge.

### Approximation ratio
The worst-case factor between an algorithm's answer and the best answer.

### Pseudo-polynomial
Polynomial in the numeric value of the input but not in its length in bits.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
