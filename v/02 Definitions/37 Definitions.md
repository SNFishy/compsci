---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 37
page: "defs"
tags: ["oc/ch37", "oc/definitions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 37"]]})
```

> [!tabs]
> [[37 Source Notes|Source]] [[37 Simple Notes|Simple]] [[37 Derivations|Proofs]] [[37 Flashcards|Flashcards]] [[37 Practice Questions|Questions]] [[37 Exam Paper|Paper]] **Defs** [[37 Equations|Eqns]] [[36 Definitions|◀ 36]] [[38 Definitions|38 ▶]]

# 37 · Definitions

> [!hero] Chapter 37: TCP and UDP

> [!lede]
> Chapter 37: TCP and UDP

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Port number
A 16-bit number that identifies which program on a host should receive the data.

### UDP
A connectionless transport protocol that sends separate datagrams with no guarantee of delivery or order.

### Sequence number
The number of the first data byte carried by a TCP segment.

### Acknowledgement number
The number of the next byte the receiver expects, confirming all earlier bytes.

### Three-way handshake
The SYN, SYN with ACK, and ACK exchange that opens a TCP connection.

### Sliding window
A scheme that allows several unacknowledged packets to be in flight at once.

### Bandwidth-delay product
The link rate times the round-trip time, which is the amount of data needed to fill the path.

### Flow control
Limiting the sender so that it does not overflow the receiver's buffer.

### Congestion control
Limiting the sender so that it does not overload the network.

### Slow start
The phase in which the congestion window doubles every round trip.

### AIMD
Additive increase and multiplicative decrease of the congestion window.

### Retransmission timeout
How long a sender waits for an acknowledgement before sending a segment again.

### Go-Back-N
A window protocol that repeats the lost packet and all packets sent after it.

### Selective Repeat
A window protocol that buffers out-of-order packets and repeats only those that were lost.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
