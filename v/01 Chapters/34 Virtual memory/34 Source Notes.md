---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 34
page: "source"
tags: ["oc/ch34", "oc/source"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 34"]]})
```

> [!tabs]
> **Source** [[34 Simple Notes|Simple]] [[34 Derivations|Proofs]] [[34 Flashcards|Flashcards]] [[34 Practice Questions|Questions]] [[34 Exam Paper|Paper]] [[34 Definitions|Defs]] [[34 Equations|Eqns]] [[33 Source Notes|◀ 33]] [[35 Source Notes|35 ▶]]

# 34 · Virtual memory

> [!lede]
> The full notes for chapter 34, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 34 · Source Notes
> Written for this site from read alongside *Operating Systems: Three Easy Pieces* (Arpaci-Dusseau) and *Dive Into Systems* (Matthews, Newhall, Webb), with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 34, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 34})
```

## Contents
[[#34.1 Pages, frames and translation|34.1]] · [[#34.2 Page table entries and page faults|34.2]] · [[#34.3 The TLB|34.3]] · [[#34.4 Multi-level page tables|34.4]] · [[#34.5 Page replacement|34.5]] · [[#34.6 Page fault cost, working sets and thrashing|34.6]]

## 34.1 Pages, frames and translation

> [!sec]- Read 34.1
> The addresses that a program uses are **virtual addresses**. The hardware turns each one into a **physical address** before it reaches main memory. This gives three benefits: every process has the same simple layout, processes are protected from each other, and memory can be moved or stored on disk without the program knowing.
>
> With **paging**, the virtual address space is cut into pages of equal size, often 4 KiB, and physical memory is cut into **page frames** of the same size. Any page can go in any frame, so there is no external fragmentation: free memory never becomes useless because it is in pieces that are too small. The cost is some internal fragmentation, since the last page of a region is on average only half used.
>
> A **page table** for each process says which frame holds each page. If the page size is $2^p$ bytes, the low $p$ bits of the address are the **page offset**, and the rest are the virtual page number (VPN). The page table maps the VPN to a physical frame number (PFN). The offset does not change.
>
> ```python
> PAGE = 4096
> page_table = {0: 5, 1: 2, 2: 9}          # VPN: PFN
>
> def translate(va):
>     vpn, offset = divmod(va, PAGE)
>     if vpn not in page_table: raise MemoryError("page fault")
>     return page_table[vpn] * PAGE + offset
>
> print(hex(translate(0x1A3C)))             # 0x2a3c
> ```
>
> > [!example] Translating by hand
> > The page size is 4 KiB $= 2^{12}$ bytes, so the offset is the last 12 bits, which is 3 hex digits.
> > For the virtual address 0x1A3C the offset is 0xA3C and the VPN is 1.
> > The table maps page 1 to frame 2.
> > Put the frame number in front of the offset: the physical address is 0x2A3C.


## 34.2 Page table entries and page faults

> [!sec]- Read 34.2
> A **page table entry** (PTE) holds the frame number and some control bits:
>
> - the **valid bit** says whether the translation can be used;
> - protection bits allow reading, writing, executing, and use in user mode;
> - the **dirty bit** is set when the page has been written to;
> - the accessed bit is set when the page has been used.
>
> The part of the CPU that translates addresses is the memory management unit (MMU). If it finds that an entry is not valid or that the access is not allowed, it causes a **page fault**, a trap into the kernel. The kernel then has three options.
>
> 1. The access is legal but the page is not in memory (it is on disk, or has never been touched). The kernel finds a free frame, fills it, updates the entry and runs the instruction again.
> 2. The page is shared by copy-on-write, so the kernel makes a private copy.
> 3. The access is illegal. The kernel sends a signal, normally SIGSEGV, which ends the process.
>
> Loading pages only when they are first used is called **demand paging**. A program starts quickly because most of its code may never be needed.
>
> If no frame is free, the kernel must evict a page. A clean page that also exists on disk can simply be dropped. A dirty page must be written out first, which is much slower.
>
> The protection bits also let the kernel mark code as read-only and data as not executable, so an attacker who can write data into a program cannot easily run it as code.


## 34.3 The TLB

> [!sec]- Read 34.3
> The page table is in main memory. Without help, each memory access would need a second access just to read the table. The **translation lookaside buffer** (TLB) is a small, fast cache inside the CPU that holds recent translations. A typical first-level TLB has around 64 entries.
>
> On a **TLB hit** the frame number is available at once. On a miss the table must be read, in hardware on x86 and ARM, and the translation is then stored in the TLB. Programs show locality: they use nearby addresses close together in time, so one entry serves many accesses. Hit rates above 99% are common.
>
> Let the TLB take time $t$, a memory access take $m$, and the hit rate be $h$. For a single-level page table the **effective access time** is
> $$EAT = h\,(t+m) + (1-h)\,(t+2m).$$
>
> > [!example] The value of a TLB
> > Let $t=1$ ns, $m=100$ ns and $h=0.98$.
> > A hit costs $1+100=101$ ns. A miss costs $1+100+100=201$ ns.
> > $EAT = 0.98\times101+0.02\times201 = 98.98+4.02 = 103$ ns.
> > Without a TLB each access would take 200 ns, so the TLB removes almost all of the extra cost.
>
> The **TLB reach** is the amount of memory that the TLB covers, which is the number of entries times the page size. With 64 entries and 4 KiB pages this is only 256 KiB. Programs with large, scattered data miss often, and larger pages (2 MiB on x86) help them.
>
> After a context switch the old translations are wrong for the new process. Either the TLB is flushed, or each entry carries an **address space identifier** that shows which process it belongs to.


## 34.4 Multi-level page tables

> [!sec]- Read 34.4
> How large is a simple page table? With 32-bit addresses and 4 KiB pages there are $2^{20}$ pages. With 4-byte entries the table takes 4 MiB for every process, even if the process uses only a few pages. With 48-bit addresses and 8-byte entries it would take 512 GiB, which is impossible.
>
> A **multi-level page table** saves space by cutting the table itself into pages and leaving out the parts that are empty. The VPN is split into several indices. The first selects an entry in the top table, called the page directory. That entry points to a second-level table, and so on, until the last level gives the frame number. If a whole region is unused, one invalid entry near the top replaces all the tables below it.
>
> ```python
> def split(va, bits=(9, 9, 9), offset_bits=12):
>     parts, shift = [va & ((1 << offset_bits) - 1)], offset_bits
>     for b in reversed(bits):
>         parts.append(va >> shift & ((1 << b) - 1))
>         shift += b
>     return parts[::-1]                    # top index first, offset last
>
> print(split(0x40203ABC))                  # [1, 1, 3, 2748]
> ```
>
> This layout, with three levels of 9 bits and a 12-bit offset, is the RISC-V Sv39 scheme. Nine bits are convenient, because $2^9$ entries of 8 bytes fill one 4 KiB page exactly. 64-bit x86 normally uses four such levels for 48-bit addresses.
>
> The price is time. A TLB miss with $k$ levels costs $k$ memory reads, called a **page walk**, before the data itself can be read. This is one more example of trading time for space, and it works because TLB misses are rare.


## 34.5 Page replacement

> [!sec]- Read 34.5
> When memory is full, a **page replacement policy** chooses the page to evict. The aim is to have few page faults.
>
> - **Optimal** (OPT, or Belady's algorithm) evicts the page whose next use is furthest in the future. It cannot be built, because the future is not known, but it is the standard for comparison.
> - **First in, first out** (FIFO) evicts the page that was loaded longest ago. It ignores how often the page is used.
> - **Least recently used** (LRU) evicts the page that has not been used for the longest time. It uses the past to predict the future and works well when a program has locality.
>
> ```python
> def faults(refs, frames, policy):
>     mem, count = [], 0                    # front of the list is evicted first
>     for p in refs:
>         if p in mem:
>             if policy == "LRU": mem.remove(p); mem.append(p)
>         else:
>             count += 1
>             if len(mem) == frames: mem.pop(0)
>             mem.append(p)
>     return count
>
> refs = [1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5]
> print([faults(refs, f, "FIFO") for f in (3, 4)])    # [9, 10]
> print([faults(refs, f, "LRU") for f in (3, 4)])     # [10, 8]
> ```
>
> FIFO has more faults with 4 frames than with 3. This surprising result is **Belady's anomaly**. LRU and OPT can never show it, because they are stack algorithms: the pages held with $f$ frames are always a subset of those held with $f+1$.
>
> True LRU would need work on every memory access. Real kernels approximate it. The **clock algorithm** arranges the frames in a circle with a moving hand. If the page under the hand has its accessed bit set, the bit is cleared and the hand moves on. If the bit is already 0, that page is evicted. Many versions also prefer clean pages, which need no write to disk.


## 34.6 Page fault cost, working sets and thrashing

> [!sec]- Read 34.6
> A page fault that needs the disk is far slower than a memory access: around 100 microseconds for an SSD, and several milliseconds for a hard disk, against about 100 nanoseconds for memory. If a fraction $p$ of accesses cause a fault with service time $F$, then
> $$EAT = (1-p)\,m + p\,F.$$
>
> > [!example] Even rare faults hurt
> > Let $m=100$ ns and $F=8$ ms, which is 8,000,000 ns, with one fault in every 100,000 accesses.
> > $EAT = 0.99999\times100 + 0.00001\times8000000 \approx 100+80 = 180$ ns.
> > One fault in a hundred thousand makes memory 1.8 times slower on average.
>
> The **working set** of a process is the set of pages it has used in a recent period. If the working sets of all the active processes fit in memory, faults are rare. If they do not, each process keeps evicting pages that another will need very soon. The machine spends nearly all of its time moving pages, and the CPU is idle. This state is **thrashing**. Adding more processes makes it worse. The cure is to run fewer processes at once, to stop one, or to add memory.
>
> Paging gives other useful tools. Two processes can map the same frame, which is how they share library code and how shared memory works. A **memory-mapped file** appears as part of the address space, and its pages are loaded on demand and written back when dirty. Copy-on-write makes `fork` cheap. All of these use the same mechanism: a table of translations with a few control bits, and a trap when something needs attention.

## Key Terms

[[34 Definitions#Virtual address|virtual address]], [[34 Definitions#Physical address|physical address]], [[34 Definitions#Page|page]], [[34 Definitions#Page frame|page frame]], [[34 Definitions#Page table|page table]], [[34 Definitions#Page offset|page offset]], [[34 Definitions#TLB|TLB]], [[34 Definitions#Page fault|page fault]], [[34 Definitions#Demand paging|demand paging]], [[34 Definitions#Dirty bit|dirty bit]], [[34 Definitions#Multi-level page table|multi-level page table]], [[34 Definitions#LRU|LRU]], [[34 Definitions#Belady's anomaly|belady's anomaly]], [[34 Definitions#Working set|working set]], [[34 Definitions#Thrashing|thrashing]]

## Summary

Every address a program uses is translated by the hardware, which gives each process a private memory that can be larger than the real one.

---
Worked problems are in [[34 Practice Questions]] and the chapter paper is [[34 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 34})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 34, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
