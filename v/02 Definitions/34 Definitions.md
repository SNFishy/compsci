---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 34
page: "defs"
tags: ["oc/ch34", "oc/definitions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 34"]]})
```

> [!tabs]
> [[34 Source Notes|Source]] [[34 Simple Notes|Simple]] [[34 Derivations|Proofs]] [[34 Flashcards|Flashcards]] [[34 Practice Questions|Questions]] [[34 Exam Paper|Paper]] **Defs** [[34 Equations|Eqns]] [[33 Definitions|◀ 33]] [[35 Definitions|35 ▶]]

# 34 · Definitions

> [!hero] Chapter 34: Virtual memory

> [!lede]
> Chapter 34: Virtual memory

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Virtual address
An address used by a program, which must be translated before memory is accessed.

### Physical address
The real location of a byte in main memory.

### Page
A fixed-size block of the virtual address space.

### Page frame
A block of physical memory that can hold one page.

### Page table
A table for each process that maps virtual page numbers to physical frame numbers.

### Page offset
The low bits of an address, which give the position within a page and are not changed by translation.

### TLB
A small, fast cache in the CPU that stores recent address translations.

### Page fault
A trap that happens when a page's entry is not valid or does not allow the access.

### Demand paging
Loading a page into memory only when it is first used.

### Dirty bit
A bit in a page table entry which shows that the page has been changed since it was loaded.

### Multi-level page table
A page table arranged as a tree, in which tables for unused regions are left out.

### LRU
A replacement policy that evicts the page which has not been used for the longest time.

### Belady's anomaly
The effect in which giving FIFO more frames causes more page faults.

### Working set
The set of pages that a process has used in a recent period.

### Thrashing
The state in which a system spends most of its time moving pages and does little useful work.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
