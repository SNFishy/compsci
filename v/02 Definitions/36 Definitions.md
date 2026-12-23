---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 36
page: "defs"
tags: ["oc/ch36", "oc/definitions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 36"]]})
```

> [!tabs]
> [[36 Source Notes|Source]] [[36 Simple Notes|Simple]] [[36 Derivations|Proofs]] [[36 Flashcards|Flashcards]] [[36 Practice Questions|Questions]] [[36 Exam Paper|Paper]] **Defs** [[36 Equations|Eqns]] [[35 Definitions|◀ 35]] [[37 Definitions|37 ▶]]

# 36 · Definitions

> [!hero] Chapter 36: File systems and storage

> [!lede]
> Chapter 36: File systems and storage

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Block
The fixed-size unit, often 4 KiB, in which a file system allocates and transfers data.

### Inode
A record holding a file's metadata and the pointers to its data blocks, but not its name.

### Directory
A special file whose contents map names to inode numbers.

### Hard link
An additional directory entry that refers to the same inode as an existing file.

### Superblock
The region that describes the whole file system, such as its block size and layout.

### Extent
A record giving the start and length of a contiguous run of blocks.

### File allocation table
A table with one entry per cluster, giving the next cluster in the same file.

### Journaling
Writing a description of an update to a log and committing it before changing the real structures.

### Rotational delay
The time for the wanted sector to turn under the head, on average half a revolution.

### RAID
Combining several disks into one logical disk to gain capacity, speed or fault tolerance.

### Parity
The XOR of the data blocks in a stripe, from which any one missing block can be rebuilt.

### Flash translation layer
SSD firmware that maps logical blocks to physical flash pages.

### Write amplification
The ratio of bytes physically written to flash to bytes written by the host.

### Wear levelling
Spreading erase operations evenly over flash blocks so that none wears out early.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
