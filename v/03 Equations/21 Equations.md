---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 21
page: "eqns"
tags: ["oc/ch21", "oc/equations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 21"]]})
```

> [!tabs]
> [[21 Source Notes|Source]] [[21 Simple Notes|Simple]] [[21 Derivations|Proofs]] [[21 Flashcards|Flashcards]] [[21 Practice Questions|Questions]] [[21 Exam Paper|Paper]] [[21 Definitions|Defs]] **Eqns** [[20 Equations|◀ 20]] [[22 Equations|22 ▶]]

# 21 · Equations

> [!hero] Chapter 21: Counting and probability

> [!lede]
> Chapter 21: Counting and probability

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Permutations and combinations
$$ P(n,k) = \frac{n!}{(n-k)!}, \qquad \binom{n}{k} = \frac{n!}{k!\,(n-k)!} $$
where $n$ = number of items to choose from, $k$ = number chosen
Use when no item can be chosen twice: P if order matters, the binomial coefficient if not.

### Bayes' theorem
$$ \Pr(A \mid B) = \frac{\Pr(B \mid A)\Pr(A)}{\Pr(B \mid A)\Pr(A) + \Pr(B \mid \overline{A})\Pr(\overline{A})} $$
where $A$ = the event of interest, $B$ = the evidence, $\overline{A}$ = the event that A does not happen
Use when finding how likely a cause is after seeing its effect.

### Linearity of expectation
$$ E[X_1 + \dots + X_n] = E[X_1] + \dots + E[X_n] $$
where $X_i$ = any random variables, independent or not
Use when a count can be split into indicator variables.

### Birthday approximation
$$ \Pr(\text{collision}) \approx 1 - e^{-k(k-1)/(2m)} $$
where $k$ = number of random items, $m$ = number of equally likely values
Use when estimating collisions among hashes or random identifiers.

### Binomial probability
$$ \Pr(X = k) = \binom{n}{k} p^k (1-p)^{n-k} $$
where $X$ = number of successes, $n$ = number of independent trials, $p$ = chance of success in each trial
Use when counting successes in a fixed number of independent trials.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
