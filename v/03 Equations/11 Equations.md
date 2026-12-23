---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 11
page: "eqns"
tags: ["oc/ch11", "oc/equations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 11"]]})
```

> [!tabs]
> [[11 Source Notes|Source]] [[11 Simple Notes|Simple]] [[11 Derivations|Proofs]] [[11 Flashcards|Flashcards]] [[11 Practice Questions|Questions]] [[11 Exam Paper|Paper]] [[11 Definitions|Defs]] **Eqns** [[10 Equations|◀ 10]] [[12 Equations|12 ▶]]

# 11 · Equations

> [!hero] Chapter 11: Operating systems and translators

> [!lede]
> Chapter 11: Operating systems and translators

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Page number and offset
$$ p = A \operatorname{DIV} S \qquad d = A \operatorname{MOD} S $$
where $p$ = page number, $d$ = offset within the page, $A$ = logical address, $S$ = page size
Use as the first step when translating an address.

### Physical address
$$ P = f \times S + d $$
where $P$ = physical address, $f$ = frame number from the page table, $S$ = page size, $d$ = offset
Use after looking up the page. The offset is not changed by translation.

### Pages needed
$$ N = \left\lceil \frac{M}{S} \right\rceil $$
where $N$ = number of pages, $M$ = size of the program, $S$ = page size
Use to find how many frames a program needs. The last page may be partly empty.

### Turnaround and waiting time
$$ T = C - A \qquad W = T - R $$
where $T$ = turnaround time, $C$ = completion time, $A$ = arrival time, $W$ = waiting time, $R$ = running time needed
Use for comparing scheduling algorithms by their mean values.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
