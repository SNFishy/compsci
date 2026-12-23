---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 23
page: "eqns"
tags: ["oc/ch23", "oc/equations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 23"]]})
```

> [!tabs]
> [[23 Source Notes|Source]] [[23 Simple Notes|Simple]] [[23 Derivations|Proofs]] [[23 Flashcards|Flashcards]] [[23 Practice Questions|Questions]] [[23 Exam Paper|Paper]] [[23 Definitions|Defs]] **Eqns** [[22 Equations|◀ 22]] [[24 Equations|24 ▶]]

# 23 · Equations

> [!hero] Chapter 23: Lists, amortisation and hash tables

> [!lede]
> Chapter 23: Lists, amortisation and hash tables

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Load factor
$$ \alpha = \frac{n}{m} $$
where $\alpha$ = load factor, $n$ = number of keys, $m$ = number of slots
Use when predicting the cost of a search or deciding when to resize.

### Expected cost with chaining
$$ E[\text{cost}] = \Theta(1 + \alpha) $$
where $\alpha$ = load factor, $1$ = the time to compute the hash and reach the slot
Use for searches in a chained table under simple uniform hashing.

### Probes with open addressing
$$ E[\text{probes, unsuccessful}] \le \frac{1}{1 - \alpha} $$
where $\alpha$ = load factor, which must be less than 1
Use for uniform hashing, and as a good estimate for double hashing. Linear probing is worse.

### Amortised cost by potential
$$ \hat{c}_i = c_i + \Phi_i - \Phi_{i-1} $$
where $\hat{c}_i$ = amortised cost of operation i, $c_i$ = its real cost, $\Phi_i$ = potential after operation i
Use for structures where cheap operations prepare for expensive ones.

### Copies in a doubling array
$$ \sum_{j=0}^{k} 2^j = 2^{k+1} - 1 < 2n $$
where $2^k$ = the last size at which the array was full before n appends were done, $n$ = number of appends
Use when showing that n appends cost $O(n)$ in total.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
