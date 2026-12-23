---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 46
page: "eqns"
tags: ["oc/ch46", "oc/equations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 46"]]})
```

> [!tabs]
> [[46 Source Notes|Source]] [[46 Simple Notes|Simple]] [[46 Derivations|Proofs]] [[46 Flashcards|Flashcards]] [[46 Practice Questions|Questions]] [[46 Exam Paper|Paper]] [[46 Definitions|Defs]] **Eqns** [[45 Equations|◀ 45]]

# 46 · Equations

> [!hero] Chapter 46: Distributed systems

> [!lede]
> Chapter 46: Distributed systems

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Lamport clock rule on receipt
$$ L \leftarrow \max(L, L_m) + 1 $$
where $L$ = the receiver's clock, $L_m$ = the timestamp in the message
Use when a message arrives. For any other event, add 1.

### Quorum condition
$$ R + W > N $$
where $N$ = number of copies, $R$ = copies read, $W$ = copies written
Use for checking that a read must meet the latest completed write.

### Servers needed for f faults
$$ N_{crash} = 2f + 1, \qquad N_{Byzantine} = 3f + 1 $$
where $f$ = number of faulty servers to survive
Use for sizing a consensus group.

### Availability of n replicas
$$ A = 1 - (1 - a)^n $$
where $A$ = probability that at least one works, $a$ = probability that one works, $n$ = number of replicas
Use when any one replica is enough and failures are independent.

### Clock offset estimate
$$ \theta = \frac{(t_1 - t_0) + (t_2 - t_3)}{2} $$
where $t_0$ = request sent, $t_1$ = request received, $t_2$ = reply sent, $t_3$ = reply received
Use for estimating how far the server's clock is ahead of the client's, assuming equal delays each way.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
