---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 40
page: "eqns"
tags: ["oc/ch40", "oc/equations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 40"]]})
```

> [!tabs]
> [[40 Source Notes|Source]] [[40 Simple Notes|Simple]] [[40 Derivations|Proofs]] [[40 Flashcards|Flashcards]] [[40 Practice Questions|Questions]] [[40 Exam Paper|Paper]] [[40 Definitions|Defs]] **Eqns** [[39 Equations|◀ 39]] [[41 Equations|41 ▶]]

# 40 · Equations

> [!hero] Chapter 40: P, NP and NP-completeness

> [!lede]
> Chapter 40: P, NP and NP-completeness

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Reduction
$$ A \le_p B: \quad x \in A \iff f(x) \in B $$
where $f$ = a function computable in polynomial time, $A$ = the problem being reduced, $B$ = the target problem
Use for proving that $B$ is hard: choose a known hard problem as $A$.

### Independent set and vertex cover
$$ \alpha(G) + \tau(G) = \lvert V \rvert $$
where $\alpha(G)$ = size of a largest independent set, $\tau(G)$ = size of a smallest vertex cover, $V$ = the set of vertices
Use for turning an answer to one problem into an answer to the other.

### Approximation ratio
$$ OPT \le C \le \rho \cdot OPT $$
where $C$ = cost of the solution found, $OPT$ = cost of the best solution, $\rho$ = approximation ratio
Use for minimisation problems. For maximisation the inequality is turned round.

### Consequence of one fast algorithm
$$ B \text{ is NP-complete and } B \in P \;\Rightarrow\; P = NP $$
where $B$ = any NP-complete problem
Use for explaining why no polynomial algorithm for such a problem is expected.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
