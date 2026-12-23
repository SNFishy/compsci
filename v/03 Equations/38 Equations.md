---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 38
page: "eqns"
tags: ["oc/ch38", "oc/equations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 38"]]})
```

> [!tabs]
> [[38 Source Notes|Source]] [[38 Simple Notes|Simple]] [[38 Derivations|Proofs]] [[38 Flashcards|Flashcards]] [[38 Practice Questions|Questions]] [[38 Exam Paper|Paper]] [[38 Definitions|Defs]] **Eqns** [[37 Equations|◀ 37]] [[39 Equations|39 ▶]]

# 38 · Equations

> [!hero] Chapter 38: Routing and the network layer

> [!lede]
> Chapter 38: Routing and the network layer

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Hosts in a subnet
$$ H = 2^{32-n} - 2 $$
where $H$ = usable host addresses, $n$ = prefix length
Use for an ordinary IPv4 subnet. Leave out the minus 2 when counting all addresses in the block.

### Bellman-Ford equation
$$ D_x(y) = \min_{v} \left\{ c(x,v) + D_v(y) \right\} $$
where $D_x(y)$ = least cost from $x$ to $y$, $c(x,v)$ = cost of the link to neighbour $v$
Use for one distance vector update. The $v$ that gives the minimum is the next hop.

### Number of IPv4 fragments
$$ F = \left\lceil \frac{L - 20}{8 \lfloor (M - 20)/8 \rfloor} \right\rceil $$
where $L$ = total packet length in bytes, $M$ = MTU of the link in bytes
Use for a packet with a 20-byte header that is larger than the MTU.

### Subnets in a block
$$ S = 2^{m-n} $$
where $S$ = number of subnets, $n$ = original prefix length, $m$ = new longer prefix length
Use for splitting a block into equal parts.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
