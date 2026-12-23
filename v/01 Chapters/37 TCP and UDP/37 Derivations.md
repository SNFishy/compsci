---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 37
page: "derivations"
tags: ["oc/ch37", "oc/derivations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 37"]]})
```

> [!tabs]
> [[37 Source Notes|Source]] [[37 Simple Notes|Simple]] **Proofs** [[37 Flashcards|Flashcards]] [[37 Practice Questions|Questions]] [[37 Exam Paper|Paper]] [[37 Definitions|Defs]] [[37 Equations|Eqns]] [[36 Derivations|◀ 36]] [[38 Derivations|38 ▶]]

# 37 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 37, step by step. Practise putting the steps in order in [[Build the Proof]].

## Why AIMD throughput depends on the square root of the loss rate

> [!given] Start
> the window rises from $W/2$ to $W$ by one segment per RTT, then one loss halves it. Let $p$ be the loss rate.

1. One cycle lasts $W/2$ round trips.
2. The average window is $\frac{1}{2}(W/2 + W) = \frac{3}{4}W$ segments.
3. The segments sent in one cycle are $\frac{W}{2} \cdot \frac{3W}{4} = \frac{3}{8}W^2$.
4. There is one loss per cycle, so $\frac{3}{8}W^2 = \frac{1}{p}$ and $W = \sqrt{\frac{8}{3p}}$.
5. Throughput is $\frac{3}{4}W \cdot \frac{MSS}{RTT}$.
6. Substitute $W$: $\frac{3}{4}\sqrt{\frac{8}{3p}} = \sqrt{\frac{9}{16} \cdot \frac{8}{3p}} = \sqrt{\frac{3}{2p}}$.

> [!result] Result
> $T \approx \dfrac{MSS}{RTT}\sqrt{\dfrac{3}{2p}}$

## Why a Selective Repeat window is at most half the sequence space

> [!given] Start
> sequence numbers run from $0$ to $2^k - 1$ and both windows have size $N$.

1. The sender sends packets $0$ to $N-1$ and all of them arrive.
2. The receiver acknowledges them and moves its window to the next $N$ numbers, $N$ to $2N-1$ modulo $2^k$.
3. Suppose every acknowledgement is lost. The sender times out and repeats packets $0$ to $N-1$.
4. If the old range and the new range share a number, the receiver could accept an old packet as new data.
5. The two ranges hold $2N$ numbers in total, so they are disjoint only if $2N \le 2^k$.

> [!result] Result
> $N \le 2^{k-1}$

## Window needed to fill a link

> [!given] Start
> a link of rate $R$ bits per second has round-trip time $RTT$, and a window of $W$ bits.

1. The sender transmits its whole window in $W/R$ seconds.
2. The first ACK returns about one $RTT$ after the first bits were sent.
3. If $W/R < RTT$, the sender stops and waits for $RTT - W/R$ seconds in each round trip.
4. To avoid any waiting we need $W/R \ge RTT$.

> [!result] Result
> $W \ge R \times RTT$, the bandwidth-delay product

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
