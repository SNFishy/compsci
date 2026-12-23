---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 15
page: "eqns"
tags: ["oc/ch15", "oc/equations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 15"]]})
```

> [!tabs]
> [[15 Source Notes|Source]] [[15 Simple Notes|Simple]] [[15 Derivations|Proofs]] [[15 Flashcards|Flashcards]] [[15 Practice Questions|Questions]] [[15 Exam Paper|Paper]] [[15 Definitions|Defs]] **Eqns** [[14 Equations|◀ 14]] [[16 Equations|16 ▶]]

# 15 · Equations

> [!hero] Chapter 15: Networks and the internet

> [!lede]
> Chapter 15: Networks and the internet

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Bit rate and baud rate
$$ \text{bit rate} = \text{baud rate} \times \log_2 L $$
where $L$ = number of signal levels, $\log_2 L$ = bits carried by each signal change
Use when a signal can take more than two levels.

### Transmission time
$$ t = \frac{8S}{R} + \ell $$
where $t$ = total time in seconds, $S$ = file size in bytes, $R$ = bit rate in bits per second, $\ell$ = latency in seconds
Use for a file sent over one link. Leave out the latency if the question does not give it.

### Usable hosts on a subnet
$$ N = 2^{32 - p} - 2 $$
where $N$ = number of usable host addresses, $p$ = number of 1s in the subnet mask
Use for an IPv4 subnet, where the all-0s and all-1s host addresses are reserved.

### PageRank
$$ PR(A) = (1 - d) + d \sum_{i=1}^{n} \frac{PR(T_i)}{C(T_i)} $$
where $PR(A)$ = rank of page A, $d$ = damping factor, $T_i$ = a page that links to A, $C(T_i)$ = number of links going out of that page, $n$ = number of pages linking to A
Use for one round of calculation, then repeat until the values settle (OCR).

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
