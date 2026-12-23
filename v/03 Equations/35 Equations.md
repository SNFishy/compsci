---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 35
page: "eqns"
tags: ["oc/ch35", "oc/equations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 35"]]})
```

> [!tabs]
> [[35 Source Notes|Source]] [[35 Simple Notes|Simple]] [[35 Derivations|Proofs]] [[35 Flashcards|Flashcards]] [[35 Practice Questions|Questions]] [[35 Exam Paper|Paper]] [[35 Definitions|Defs]] **Eqns** [[34 Equations|◀ 34]] [[36 Equations|36 ▶]]

# 35 · Equations

> [!hero] Chapter 35: Concurrency and synchronisation

> [!lede]
> Chapter 35: Concurrency and synchronisation

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Number of possible interleavings
$$ N=\frac{(a+b)!}{a!\,b!} $$
where $N$ = number of orders, $a$ = atomic steps in thread 1, $b$ = atomic steps in thread 2
Use for showing why testing cannot cover all timings of even short threads.

### Semaphore invariant
$$ v = v_0 + R - A,\qquad v\ge 0 $$
where $v$ = current value, $v_0$ = initial value, $R$ = number of completed releases, $A$ = number of completed acquires
Use for reasoning about how many threads can have passed an acquire.

### Range of an unprotected counter
$$ 2 \le \text{final} \le n\,m $$
where $n$ = number of threads (at least 2), $m$ = increments by each thread (at least 2)
Use when a shared counter starts at 0 and has no lock. The upper value needs every update to survive, and the lower one is reached only by a very unlucky interleaving.

### Bounded buffer rule
$$ 0 \le P - C \le B $$
where $P$ = items produced, $C$ = items consumed, $B$ = size of the buffer
Use when checking a producer-consumer solution: every state must satisfy it.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
