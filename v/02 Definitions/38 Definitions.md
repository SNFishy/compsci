---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 38
page: "defs"
tags: ["oc/ch38", "oc/definitions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 38"]]})
```

> [!tabs]
> [[38 Source Notes|Source]] [[38 Simple Notes|Simple]] [[38 Derivations|Proofs]] [[38 Flashcards|Flashcards]] [[38 Practice Questions|Questions]] [[38 Exam Paper|Paper]] **Defs** [[38 Equations|Eqns]] [[37 Definitions|◀ 37]] [[39 Definitions|39 ▶]]

# 38 · Definitions

> [!hero] Chapter 38: Routing and the network layer

> [!lede]
> Chapter 38: Routing and the network layer

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Forwarding
Moving one packet from a router's input to the correct output using its table.

### Routing
The network-wide process of working out the paths and filling in the forwarding tables.

### CIDR
Writing address blocks as an address and a prefix length, such as 10.1.0.0/16.

### Longest prefix match
The rule that a packet follows the matching table row with the most prefix bits.

### Default route
The prefix 0.0.0.0/0, which is used only when nothing more specific matches.

### Time to live
A header field lowered by one at each router, with the packet dropped at zero.

### Fragmentation
Splitting an IP packet into smaller ones to fit a link's maximum transmission unit.

### NAT
Rewriting private addresses and ports so that many hosts can share a public address.

### Distance vector
A routing method in which routers tell their neighbours their distances to all destinations.

### Link state
A routing method in which every router learns the whole topology and runs Dijkstra's algorithm.

### Count to infinity
The slow rise of distance estimates round a loop after a link fails.

### Autonomous system
A network, or group of networks, under one organisation's control with its own routing policy.

### BGP
The path vector protocol used to exchange routes between autonomous systems.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
