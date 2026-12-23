---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 19
page: "derivations"
tags: ["oc/ch19", "oc/derivations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 19"]]})
```

> [!tabs]
> [[19 Source Notes|Source]] [[19 Simple Notes|Simple]] **Proofs** [[19 Flashcards|Flashcards]] [[19 Practice Questions|Questions]] [[19 Exam Paper|Paper]] [[19 Definitions|Defs]] [[19 Equations|Eqns]] [[18 Derivations|◀ 18]] [[20 Derivations|20 ▶]]

# 19 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 19, step by step. Practise putting the steps in order in [[Build the Proof]].

## The classes of an equivalence relation form a partition

> [!given] Start
> $R$ is an equivalence relation on $A$ and $[a] = \{x \in A : x\,R\,a\}$

1. By reflexivity $a \in [a]$, so each class is non-empty and the classes cover $A$.
2. Suppose $[a]$ and $[b]$ share an element $c$. Then $c\,R\,a$ and $c\,R\,b$.
3. By symmetry $a\,R\,c$, and by transitivity with $c\,R\,b$ we get $a\,R\,b$.
4. If $x \in [a]$ then $x\,R\,a$, and transitivity with $a\,R\,b$ gives $x\,R\,b$, so $[a] \subseteq [b]$.
5. The same argument with $a$ and $b$ swapped gives $[b] \subseteq [a]$, so $[a] = [b]$.

> [!result] Result
> two classes are either equal or have nothing in common, so they form a partition of $A$

## The set of infinite binary sequences is uncountable

> [!given] Start
> suppose there is a list $s_0, s_1, s_2, \dots$ of every infinite binary sequence

1. Write $s_i(j)$ for the bit of sequence $s_i$ at position $j$.
2. Define a new sequence $t$ by $t(i) = 1 - s_i(i)$, which flips the diagonal.
3. For every $i$, $t$ differs from $s_i$ at position $i$.
4. So $t$ is an infinite binary sequence that is not in the list.
5. This contradicts the assumption that the list contained them all.

> [!result] Result
> no such list exists, so the set is uncountable

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
