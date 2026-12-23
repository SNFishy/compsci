---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 41
page: "derivations"
tags: ["oc/ch41", "oc/derivations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 41"]]})
```

> [!tabs]
> [[41 Source Notes|Source]] [[41 Simple Notes|Simple]] **Proofs** [[41 Flashcards|Flashcards]] [[41 Practice Questions|Questions]] [[41 Exam Paper|Paper]] [[41 Definitions|Defs]] [[41 Equations|Eqns]] [[40 Derivations|◀ 40]] [[42 Derivations|42 ▶]]

# 41 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 41, step by step. Practise putting the steps in order in [[Build the Proof]].

## Correctness of the subset construction

> [!given] Start
> an NFA $N$ with no $\varepsilon$-moves, and the DFA $D$ whose states are sets of states of $N$.

1. Claim: after reading $w$, $D$ is in exactly the set $S_w$ of states that $N$ could be in.
2. Base case: for $w = \varepsilon$, both give the set containing only the start state.
3. Inductive step: assume that the claim holds for $w$ and read another symbol $a$.
4. $N$ can be in state $t$ after $wa$ exactly when some $q \in S_w$ has a transition to $t$ on $a$.
5. That is the definition of the next state of $D$, so the claim holds for $wa$.
6. $D$ accepts $w$ exactly when $S_w$ contains an accepting state, which is when some path of $N$ accepts.

> [!result] Result
> $D$ and $N$ recognise the same language

## Why the k-th symbol from the end needs many states

> [!given] Start
> $L_k$ is the set of binary strings whose $k$th symbol from the end is 1. Suppose that a DFA for $L_k$ has fewer than $2^k$ states.

1. There are $2^k$ strings of length $k$, so by the pigeonhole principle two different ones, $u$ and $v$, reach the same state.
2. They differ at some position $j$, where one has 1 and the other has 0.
3. Add $j-1$ further symbols to both, so that position $j$ becomes the $k$th from the end.
4. One new string is in $L_k$ and the other is not.
5. Both still end in the same state, so the DFA treats them alike, which is a contradiction.

> [!result] Result
> any DFA for $L_k$ has at least $2^k$ states

## Emptiness is undecidable

> [!given] Start
> suppose that a decider $E$ tells us whether the language of any given machine is empty.

1. Take any machine $M$ and input $x$. We want to know whether $M$ halts on $x$.
2. Build $M'$, which ignores its own input, runs $M$ on $x$, and accepts if that halts.
3. If $M$ halts on $x$, the language of $M'$ is all strings. Otherwise it is empty.
4. Run $E$ on $M'$. The answer "not empty" means that $M$ halts on $x$.
5. This would decide the halting problem, which is impossible.

> [!result] Result
> no decider for emptiness exists

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
