---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 37
page: "eqns"
tags: ["oc/ch37", "oc/equations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 37"]]})
```

> [!tabs]
> [[37 Source Notes|Source]] [[37 Simple Notes|Simple]] [[37 Derivations|Proofs]] [[37 Flashcards|Flashcards]] [[37 Practice Questions|Questions]] [[37 Exam Paper|Paper]] [[37 Definitions|Defs]] **Eqns** [[36 Equations|◀ 36]] [[38 Equations|38 ▶]]

# 37 · Equations

> [!hero] Chapter 37: TCP and UDP

> [!lede]
> Chapter 37: TCP and UDP

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Window-limited throughput
$$ T = \min\left(R, \frac{W}{RTT}\right) $$
where $T$ = throughput, $R$ = bottleneck rate, $W$ = window size, $RTT$ = round-trip time
Use when a sender is limited by its window. Keep bits and bytes consistent.

### Bandwidth-delay product
$$ BDP = R \times RTT $$
where $BDP$ = bits in flight on a full path, $R$ = rate in bits per second, $RTT$ = round-trip time in seconds
Use for finding the smallest window that keeps a link busy. Divide by 8 for bytes.

### Utilisation of a sliding window
$$ U = \min\left(1, \frac{N \cdot L/R}{RTT + L/R}\right) $$
where $U$ = fraction of time the link is busy, $N$ = window in packets, $L$ = packet size in bits, $R$ = link rate
Use when packets have a fixed size. Stop-and-wait is the case $N = 1$.

### Retransmission timeout
$$ RTO = SRTT + 4 \cdot RTTVAR $$
where $SRTT$ = smoothed round-trip time, $RTTVAR$ = smoothed variation
Use after updating both averages with the newest sample.

### Throughput under random loss
$$ T \approx \frac{MSS}{RTT} \sqrt{\frac{3}{2p}} $$
where $MSS$ = segment size, $p$ = fraction of packets lost
Use for a rough estimate of a long Reno-style connection with a small loss rate.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
