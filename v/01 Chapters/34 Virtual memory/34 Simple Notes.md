---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 34
page: "simple"
tags: ["oc/ch34", "oc/simple"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 34"]]})
```

> [!tabs]
> [[34 Source Notes|Source]] **Simple** [[34 Derivations|Proofs]] [[34 Flashcards|Flashcards]] [[34 Practice Questions|Questions]] [[34 Exam Paper|Paper]] [[34 Definitions|Defs]] [[34 Equations|Eqns]] [[33 Simple Notes|◀ 33]] [[35 Simple Notes|35 ▶]]

# 34 · Virtual memory (simple)

> [!lede]
> Chapter 34 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 34, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 34})
```

> [!oneline] In one sentence
> Each program thinks that it has the whole memory to itself, while the hardware secretly looks up where every page really is.

Imagine a library where readers ask for books by catalogue number. The catalogue says which shelf holds each book. The librarian can move books, or keep rare ones in a distant store, and the readers never notice, because the catalogue is updated. The page table is the catalogue, and the store is the disk.

Looking in the catalogue every time would be slow, so the librarian keeps a short list of the latest look-ups on a note. That note is the TLB.

## Pages and frames (34.1-34.2)
- Virtual memory is cut into pages, and real memory into [[34 Definitions#Page frame|frames]] of the same size.
- The [[34 Definitions#Page table|page table]] says which frame holds which page.
- If a page is not in memory, a [[34 Definitions#Page fault|page fault]] lets the kernel fetch it.

## Making it fast and small (34.3-34.4)
- The [[34 Definitions#TLB|TLB]] remembers recent translations, so the table is rarely read.
- A [[34 Definitions#Multi-level page table|multi-level page table]] leaves out the parts that are not used.

## Running out of memory (34.5-34.6)
- A replacement policy such as LRU decides which page must leave.
- With FIFO, more memory can even cause more faults.
- When programs need more pages than fit, the computer spends its time swapping. This is [[34 Definitions#Thrashing|thrashing]].

## Common mistakes
- Translating the offset. Only the page number changes.
- Thinking that every page fault is an error. Most are normal requests for a page.
- Mixing up a TLB miss, which costs a few memory reads, with a page fault, which may need the disk.

## Links to related chapters
- [[26 Simple Notes|26 · Memory, references and pointers]]: the addresses that programs work with.
- [[32 Simple Notes|32 · Processes and system calls]]: every process has its own address space.
- [[42 Simple Notes|42 · Caches and pipelining]]: the TLB is a cache, and the same ideas of locality apply.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 34})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 34, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
