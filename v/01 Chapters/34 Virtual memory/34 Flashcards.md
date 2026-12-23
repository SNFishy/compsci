---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 34
page: "flashcards"
tags: ["oc/ch34", "oc/flashcards"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 34"]]})
```

> [!tabs]
> [[34 Source Notes|Source]] [[34 Simple Notes|Simple]] [[34 Derivations|Proofs]] **Flashcards** [[34 Practice Questions|Questions]] [[34 Exam Paper|Paper]] [[34 Definitions|Defs]] [[34 Equations|Eqns]] [[33 Flashcards|◀ 33]] [[35 Flashcards|35 ▶]]

# 34 · Flashcards

> [!lede]
> 89 flashcards for chapter 34. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch34/definitions
Define: Virtual address::An address used by a program, which must be translated before memory is accessed.
Define: Physical address::The real location of a byte in main memory.
Define: Page::A fixed-size block of the virtual address space.
Define: Page frame::A block of physical memory that can hold one page.
Define: Page table::A table for each process that maps virtual page numbers to physical frame numbers.
Define: Page offset::The low bits of an address, which give the position within a page and are not changed by translation.
Define: TLB::A small, fast cache in the CPU that stores recent address translations.
Define: Page fault::A trap that happens when a page's entry is not valid or does not allow the access.
Define: Demand paging::Loading a page into memory only when it is first used.
Define: Dirty bit::A bit in a page table entry which shows that the page has been changed since it was loaded.
Define: Multi-level page table::A page table arranged as a tree, in which tables for unused regions are left out.
Define: LRU::A replacement policy that evicts the page which has not been used for the longest time.
Define: Belady's anomaly::The effect in which giving FIFO more frames causes more page faults.
Define: Working set::The set of pages that a process has used in a recent period.
Define: Thrashing::The state in which a system spends most of its time moving pages and does little useful work.

## Name the term
#flashcards/oc/ch34/terms
Which term means: An address used by a program, which must be translated before memory is accessed.::Virtual address
Which term means: The real location of a byte in main memory.::Physical address
Which term means: A fixed-size block of the virtual address space.::Page
Which term means: A block of physical memory that can hold one page.::Page frame
Which term means: A table for each process that maps virtual page numbers to physical frame numbers.::Page table
Which term means: The low bits of an address, which give the position within a page and are not changed by translation.::Page offset
Which term means: A small, fast cache in the CPU that stores recent address translations.::TLB
Which term means: A trap that happens when a page's entry is not valid or does not allow the access.::Page fault
Which term means: Loading a page into memory only when it is first used.::Demand paging
Which term means: A bit in a page table entry which shows that the page has been changed since it was loaded.::Dirty bit
Which term means: A page table arranged as a tree, in which tables for unused regions are left out.::Multi-level page table
Which term means: A replacement policy that evicts the page which has not been used for the longest time.::LRU
Which term means: The effect in which giving FIFO more frames causes more page faults.::Belady's anomaly
Which term means: The set of pages that a process has used in a recent period.::Working set
Which term means: The state in which a system spends most of its time moving pages and does little useful work.::Thrashing

## Equations
#flashcards/oc/ch34/equations
State the formula for: Splitting a virtual address::$VPN=\left\lfloor \frac{VA}{P} \right\rfloor,\qquad offset = VA \bmod P$
In $VPN=\left\lfloor \frac{VA}{P} \right\rfloor,\qquad offset = VA \bmod P$, what does each symbol mean?::$VA$ = virtual address, $P$ = page size in bytes, $VPN$ = virtual page number
When do you use: Splitting a virtual address?::Use for any translation. When $P=2^p$ the offset is the low $p$ bits.
State the formula for: Physical address::$PA = PFN\times P + offset$
In $PA = PFN\times P + offset$, what does each symbol mean?::$PA$ = physical address, $PFN$ = physical frame number from the page table, $P$ = page size in bytes
When do you use: Physical address?::Use after looking up the page number.
State the formula for: Size of a single-level page table::$S = 2^{\,n-p}\times e$
In $S = 2^{\,n-p}\times e$, what does each symbol mean?::$S$ = size in bytes, $n$ = number of bits in a virtual address, $p$ = number of offset bits, $e$ = size of one entry in bytes
When do you use: Size of a single-level page table?::Use for showing why large address spaces need multi-level tables.
State the formula for: Effective access time with a TLB::$EAT = h\,(t+m)+(1-h)\,(t+(k+1)\,m)$
In $EAT = h\,(t+m)+(1-h)\,(t+(k+1)\,m)$, what does each symbol mean?::$h$ = TLB hit rate, $t$ = TLB access time, $m$ = memory access time, $k$ = number of page table levels
When do you use: Effective access time with a TLB?::Use when there are no page faults and page table entries are read from main memory.
State the formula for: Effective access time with page faults::$EAT=(1-p)\,m+p\,F$
In $EAT=(1-p)\,m+p\,F$, what does each symbol mean?::$p$ = fraction of accesses that fault, $m$ = normal memory access time, $F$ = time to service a fault
When do you use: Effective access time with page faults?::Use for seeing how strongly rare faults affect the average.

## Key facts
#flashcards/oc/ch34/facts
Which part of a virtual address is not changed by translation?::The page offset.
How many offset bits does a 4 KiB page need?::12.
What does a TLB store?::Recent translations from virtual page numbers to frame numbers.
What does a valid bit of 0 cause when the page is used?::A page fault, which is a trap into the kernel.
When must an evicted page be written to disk?::When its dirty bit is set.
Why are multi-level page tables used?::They leave out tables for unused regions, which saves a lot of memory.
How many memory reads does a TLB miss need with a 4-level table before the data is read?::4.
Which page does the optimal policy evict?::The one whose next use is furthest in the future.
What is Belady's anomaly?::More frames cause more page faults, which can happen with FIFO.
What does the clock algorithm do when the accessed bit is 1?::It clears the bit and moves on to the next frame.
What is TLB reach?::The number of TLB entries times the page size.

## Explain why
#flashcards/oc/ch34/why
Why does paging protect processes from each other?::Each process has its own page table, set up by the kernel. A process can reach only the frames in its own table, and it cannot change the table in user mode.
Why does a TLB work so well?::Programs have locality, so most accesses are to pages used recently. One entry covers a whole page of many addresses.
Why does a multi-level table save memory?::Most of an address space is unused. One invalid entry at a high level stands for a large empty region, so no lower tables are needed for it.
Why is exact LRU not used for page replacement?::It would need to update an order or a time stamp on every memory access, which is far too slow. The clock algorithm approximates it with one bit.
Why does running more programs sometimes make a computer do less work?::If their working sets do not fit in memory, pages are evicted and needed again at once. The disk becomes busy and the CPU waits.

## True or false
#flashcards/oc/ch34/truefalse
True or false: A page and a page frame always have the same size.::True. That is why any page fits in any frame.
True or false: Every page fault means that the program has an error.::False. Most faults simply ask the kernel to load a page. Only illegal accesses are errors.
True or false: The page offset is translated by the page table.::False. Only the page number is translated. The offset is copied.
True or false: A larger page size increases the TLB reach.::True. Each entry covers more memory.
True or false: LRU never causes more faults than FIFO.::False. LRU is usually better, but there are reference strings where FIFO has fewer faults.
True or false: Paging removes all fragmentation.::False. It removes external fragmentation, but the last page of a region may be partly unused.
True or false: A dirty page can be evicted without writing it to disk.::False. Its changes would be lost, so it must be written first.

## Quick questions
#flashcards/oc/ch34/mcq
The page size is 4 KiB. What is the page offset of virtual address 0x5F2A7?::0x2A7 (4 KiB needs 12 offset bits, which is the last 3 hex digits.)
Page 0x3 is in frame 0x8 and pages are 4 KiB. What is the physical address of 0x3010?::0x8010 (The page number 3 is replaced by the frame number 8, and the offset 010 stays.)
A system has 32-bit virtual addresses, 4 KiB pages and 4-byte entries. How large is a single-level page table?::4 MiB (There are 2 to the power 20 entries of 4 bytes each.)
What happens on a TLB miss when the page is in memory?::The page table is read and the translation is stored in the TLB (The page itself is present, so only its translation has to be fetched.)
Which policy can have more faults when it is given more frames?::FIFO (LRU and optimal are stack algorithms, so they cannot show Belady's anomaly.)
TLB time is 2 ns, memory time is 50 ns, the hit rate is 90% and the page table has one level. What is the effective access time?::57 ns (0.9 x 52 + 0.1 x 102 = 46.8 + 10.2 = 57.)
A process writes to a page that is marked read-only because of copy-on-write. What does the kernel do?::Makes a private copy of the page and runs the instruction again (The access is legal, so the kernel handles the fault without the program noticing.)
What is the best sign that a system is thrashing?::High paging activity with low CPU use (The processes spend their time waiting for pages, so the CPU has little to do.)

## Cause and effect
#flashcards/oc/ch34/cause
What does this lead to: A page table entry is not valid when its page is used?::A page fault traps into the kernel
What does this lead to: A page to be evicted is dirty?::It must be written to disk first, which takes longer
What does this lead to: Working sets do not fit in physical memory?::The system thrashes
What does this lead to: The TLB hit rate falls?::The effective access time rises
What does this lead to: Page size is increased?::The TLB covers more memory, but more space is wasted inside partly used pages
What does this lead to: The kernel switches to another process without address space identifiers?::The TLB must be flushed

## Common mistakes
#flashcards/oc/ch34/mistakes
What is wrong with: "A page fault always means a crash."::Usually the kernel loads the page and the program goes on. Only illegal accesses end the program.
What is wrong with: "The physical address is the frame number plus the offset."::The frame number must be multiplied by the page size first, or written in front of the offset bits.
What is wrong with: "Virtual memory is the same as swap space on the disk."::Virtual memory is the whole translation system. It is useful even if nothing is ever swapped.
What is wrong with: "More levels in a page table make access faster."::They save space. Each level adds a memory read to a TLB miss.
What is wrong with: "LRU evicts the page that has been used the fewest times."::That is least frequently used. LRU looks at when the last use was.

## Sequences
#flashcards/oc/ch34/order
Put in order: Memory access with a TLB miss::The CPU sends a virtual address to the MMU → The page number is not found in the TLB → The page table is read to find the frame number → The translation is stored in the TLB → The frame number is joined to the offset → The data is read from physical memory
Put in order: Handling a page fault::The hardware traps into the kernel → The kernel checks that the address is legal → A free frame is found, or a victim page is evicted → The page is read from the disk into the frame → The page table entry is updated and marked valid → The faulting instruction is run again

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
