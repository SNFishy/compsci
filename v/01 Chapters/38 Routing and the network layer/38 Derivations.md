---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 38
page: "derivations"
tags: ["oc/ch38", "oc/derivations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 38"]]})
```

> [!tabs]
> [[38 Source Notes|Source]] [[38 Simple Notes|Simple]] **Proofs** [[38 Flashcards|Flashcards]] [[38 Practice Questions|Questions]] [[38 Exam Paper|Paper]] [[38 Definitions|Defs]] [[38 Equations|Eqns]] [[37 Derivations|◀ 37]] [[39 Derivations|39 ▶]]

# 38 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 38, step by step. Practise putting the steps in order in [[Build the Proof]].

## Why Dijkstra-based forwarding has no loops

> [!given] Start
> every router holds the same map with positive link costs, and $d(x,y)$ is the shortest distance.

1. Suppose router $x$ forwards a packet for $y$ to next hop $v$.
2. The shortest path from $x$ to $y$ begins with the link to $v$, so $d(x,y) = c(x,v) + d(v,y)$.
3. All costs are positive, so $d(v,y) < d(x,y)$.
4. The distance to $y$ therefore falls strictly at every hop.
5. A loop would return the packet to a router with the same distance as before, which contradicts step 4.

> [!result] Result
> consistent maps with positive costs give loop-free forwarding

## Fragmenting a 5000-byte packet for an MTU of 1000

> [!given] Start
> a packet of 5000 bytes with a 20-byte header reaches a link with an MTU of 1000 bytes.

1. Data to carry: $5000 - 20 = 4980$ bytes.
2. Room per fragment: $1000 - 20 = 980$ bytes.
3. Round down to a multiple of 8: $8 \times 122 = 976$ bytes.
4. Number of fragments: $\lceil 4980/976 \rceil = 6$.
5. The first five carry $5 \times 976 = 4880$ bytes, so the last carries 100.
6. Offsets step by $976/8 = 122$: 0, 122, 244, 366, 488, 610.

> [!result] Result
> six fragments, the last with 100 bytes of data at offset 610

## Counting to infinity on a line of three routers

> [!given] Start
> A, B and C are in a line with unit costs, so $D_B(A) = 1$ and $D_C(A) = 2$. The A to B link fails and routers take turns.

1. B loses its direct route, but C still advertises 2.
2. B sets $D_B(A) = 1 + 2 = 3$ through C.
3. C hears 3 from B and sets $D_C(A) = 1 + 3 = 4$.
4. B hears 4 and sets 5, then C sets 6, and so on.
5. The estimates pass every finite value and stop only at the protocol's infinity.

> [!result] Result
> convergence takes a number of exchanges proportional to the chosen infinity, such as 16

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
