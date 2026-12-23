---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 44
page: "eqns"
tags: ["oc/ch44", "oc/equations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 44"]]})
```

> [!tabs]
> [[44 Source Notes|Source]] [[44 Simple Notes|Simple]] [[44 Derivations|Proofs]] [[44 Flashcards|Flashcards]] [[44 Practice Questions|Questions]] [[44 Exam Paper|Paper]] [[44 Definitions|Defs]] **Eqns** [[43 Equations|◀ 43]] [[45 Equations|45 ▶]]

# 44 · Equations

> [!hero] Chapter 44: Kernels, protection and virtualisation

> [!lede]
> Chapter 44: Kernels, protection and virtualisation

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Nested page walk
$$ R = (g + 1)(h + 1) - 1 $$
where $R$ = memory references on a TLB miss, $g$ = levels in the guest page table, $h$ = levels in the host page table
Use for the worst-case cost of address translation in a virtual machine.

### Overhead of traps
$$ \text{overhead} = r \times t $$
where $r$ = traps or exits per second, $t$ = time for each one in seconds
Use for the fraction of one processor lost to system calls or virtual machine exits.

### Unix mode digit
$$ d = 4r + 2w + x $$
where $r$ = 1 if reading is allowed, $w$ = 1 if writing is allowed, $x$ = 1 if executing is allowed
Use once for each of the owner, the group and others, giving three octal digits.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
