---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 34
page: "eqns"
tags: ["oc/ch34", "oc/equations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 34"]]})
```

> [!tabs]
> [[34 Source Notes|Source]] [[34 Simple Notes|Simple]] [[34 Derivations|Proofs]] [[34 Flashcards|Flashcards]] [[34 Practice Questions|Questions]] [[34 Exam Paper|Paper]] [[34 Definitions|Defs]] **Eqns** [[33 Equations|◀ 33]] [[35 Equations|35 ▶]]

# 34 · Equations

> [!hero] Chapter 34: Virtual memory

> [!lede]
> Chapter 34: Virtual memory

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Splitting a virtual address
$$ VPN=\left\lfloor \frac{VA}{P} \right\rfloor,\qquad offset = VA \bmod P $$
where $VA$ = virtual address, $P$ = page size in bytes, $VPN$ = virtual page number
Use for any translation. When $P=2^p$ the offset is the low $p$ bits.

### Physical address
$$ PA = PFN\times P + offset $$
where $PA$ = physical address, $PFN$ = physical frame number from the page table, $P$ = page size in bytes
Use after looking up the page number.

### Size of a single-level page table
$$ S = 2^{\,n-p}\times e $$
where $S$ = size in bytes, $n$ = number of bits in a virtual address, $p$ = number of offset bits, $e$ = size of one entry in bytes
Use for showing why large address spaces need multi-level tables.

### Effective access time with a TLB
$$ EAT = h\,(t+m)+(1-h)\,(t+(k+1)\,m) $$
where $h$ = TLB hit rate, $t$ = TLB access time, $m$ = memory access time, $k$ = number of page table levels
Use when there are no page faults and page table entries are read from main memory.

### Effective access time with page faults
$$ EAT=(1-p)\,m+p\,F $$
where $p$ = fraction of accesses that fault, $m$ = normal memory access time, $F$ = time to service a fault
Use for seeing how strongly rare faults affect the average.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
