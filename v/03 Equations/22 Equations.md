---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 22
page: "eqns"
tags: ["oc/ch22", "oc/equations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 22"]]})
```

> [!tabs]
> [[22 Source Notes|Source]] [[22 Simple Notes|Simple]] [[22 Derivations|Proofs]] [[22 Flashcards|Flashcards]] [[22 Practice Questions|Questions]] [[22 Exam Paper|Paper]] [[22 Definitions|Defs]] **Eqns** [[21 Equations|◀ 21]] [[23 Equations|23 ▶]]

# 22 · Equations

> [!hero] Chapter 22: Asymptotic analysis and recurrences

> [!lede]
> Chapter 22: Asymptotic analysis and recurrences

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Definition of Big-O
$$ f = O(g) \iff \exists c > 0\ \exists n_0\ \forall n \ge n_0 : f(n) \le c\,g(n) $$
where $f$ = the function being bounded, $g$ = the simpler comparison function, $c$ = a constant multiplier, $n_0$ = the point from which the bound holds
Use when proving or disproving an upper bound.

### Master theorem, critical function
$$ T(n) = a\,T(n/b) + f(n), \qquad \text{compare } f(n) \text{ with } n^{\log_b a} $$
where $a$ = number of recursive calls, $b$ = factor by which the size shrinks, $f(n)$ = work outside the recursive calls
Use when all subproblems have the same size n/b.

### Master theorem for a polynomial f
$$ f(n) = n^c: \quad T(n) = \begin{cases} \Theta(n^{\log_b a}) & c < \log_b a \\ \Theta(n^c \log n) & c = \log_b a \\ \Theta(n^c) & c > \log_b a \end{cases} $$
where $c$ = exponent of the work outside the calls, $\log_b a$ = critical exponent
Use for most exam recurrences.

### Total work in a recursion tree
$$ T(n) = \sum_{i=0}^{\log_b n - 1} a^i f\!\left(\frac{n}{b^i}\right) + \Theta\!\left(n^{\log_b a}\right) $$
where $a^i$ = number of nodes on level i, $n/b^i$ = size of each problem on level i
Use when the master theorem does not apply or when you need to show the reason.

### Harmonic sum
$$ \sum_{i=1}^{n} \frac{1}{i} = \ln n + O(1) $$
where $n$ = the number of terms
Use for loops whose inner loop runs n/i times.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
