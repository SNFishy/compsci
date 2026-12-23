---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 36
page: "source"
tags: ["oc/ch36", "oc/source"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 36"]]})
```

> [!tabs]
> **Source** [[36 Simple Notes|Simple]] [[36 Derivations|Proofs]] [[36 Flashcards|Flashcards]] [[36 Practice Questions|Questions]] [[36 Exam Paper|Paper]] [[36 Definitions|Defs]] [[36 Equations|Eqns]] [[35 Source Notes|◀ 35]] [[37 Source Notes|37 ▶]]

# 36 · File systems and storage

> [!lede]
> The full notes for chapter 36, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 36 · Source Notes
> Written for this site from read alongside *Operating Systems: Three Easy Pieces* (Arpaci-Dusseau) and *Dive Into Systems* (Matthews, Newhall, Webb), with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 36, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 36})
```

## Contents
[[#36.1 Files, directories and inodes|36.1]] · [[#36.2 Finding a file's blocks|36.2]] · [[#36.3 File allocation tables|36.3]] · [[#36.4 Crash consistency and journaling|36.4]] · [[#36.5 Hard disk timing and scheduling|36.5]] · [[#36.6 RAID|36.6]] · [[#36.7 Solid-state drives|36.7]]

## 36.1 Files, directories and inodes

> [!sec]- Read 36.1
> A storage device offers the operating system a flat array of numbered **blocks**, commonly 4 KiB each. The file system builds two abstractions on top. A file is an array of bytes with some metadata, and a directory is a special file whose contents map names to files.
>
> In a Unix-style design, each file is described by an **inode**, a fixed-size record holding its type, owner, permissions, size, timestamps, link count and pointers to its data blocks. The inode does not hold the file's name. Names live only in directories, as pairs of name and inode number, so two directory entries can refer to the same inode. That is a **hard link**, and the file's blocks are freed only when the link count drops to zero and no process still has the file open. A **symbolic link** is different: it is a small file that contains a path, so it can point across file systems and can be left dangling.
>
> The disk itself is laid out in regions:
>
> | Region | What it holds |
> |---|---|
> | Superblock | File system type, block size, counts, where the other regions are |
> | Bitmaps | One bit per inode and one bit per data block: free or used |
> | Inode table | The array of inodes |
> | Data region | File contents and directory contents |
>
> Opening `/home/notes.txt` is a chain of lookups: root inode, root directory data, `home` inode, `home` directory data, then the inode of `notes.txt`. With cold caches that is five block reads before any file data is read, which is why the kernel caches inodes and directory entries.


## 36.2 Finding a file's blocks

> [!sec]- Read 36.2
> The inode must map a block number within the file to a block on disk. Most files are small, but a few are huge, so the classic answer is a lopsided tree called a **multi-level index**. The inode holds a few **direct pointers** to data blocks, then a **single indirect** pointer to a block full of pointers, then a double indirect pointer to a block of pointers to such blocks. Small files need no extra reads, and large files pay one or two.
>
> > [!example] Largest file with 12 direct, one single and one double indirect pointer
> > Blocks are 4 KiB and pointers are 4 bytes, so one block holds $4096/4 = 1024$ pointers.
> > Direct: 12 blocks. Single indirect: 1024 blocks. Double indirect: $1024^2 = 1048576$ blocks.
> > Total: $12 + 1024 + 1048576 = 1049612$ blocks.
> > Size: $1049612 \times 4$ KiB $= 4198448$ KiB, just over 4 GiB.
>
> ```python
> def max_blocks(block, ptr, direct, levels):
>     per = block // ptr
>     return direct + sum(per ** k for k in range(1, levels + 1))
>
> n = max_blocks(4096, 4, 12, 2)
> print(n)                           # 1049612
> print(round(n * 4096 / 2**30, 3))  # 4.004
> ```
>
> Modern file systems such as ext4 often use **extents** instead: a record saying "start at block $s$, length $\ell$". One extent describes a long contiguous run, so metadata is much smaller when files are laid out contiguously. The cost is that a badly fragmented file needs many extents.


## 36.3 File allocation tables

> [!sec]- Read 36.3
> The FAT family uses linked allocation. The **file allocation table** has one entry per cluster (a group of sectors), and each entry holds the number of the next cluster of the same file, an end-of-chain marker, or zero for free. The directory entry stores the file's name, size and first cluster. There is no inode.
>
> Keeping the links in one table, not inside the data clusters, means the table can be cached in memory and followed without touching the data. Sequential reading is easy. Random access is still linear: reaching cluster $k$ of a file means following $k$ links from the start, although in memory these steps are cheap.
>
> ```python
> fat = {4: 9, 9: 2, 2: 7, 7: -1}   # -1 marks the end of the chain
>
> def chain(first):
>     out = []
>     while first != -1:
>         out.append(first)
>         first = fat[first]
>     return out
>
> print(chain(4))   # [4, 9, 2, 7]
> ```
>
> FAT is simple and understood by almost every device, which is why it survives on memory cards and USB sticks. Its weaknesses follow from the design. Losing the table loses every file, so two copies are normally kept. FAT stores no owners or Unix permissions, and it has no journal. FAT32 records file size in 32 bits, so one file must be smaller than 4 GiB.


## 36.4 Crash consistency and journaling

> [!sec]- Read 36.4
> Appending one block to a file changes three disk structures: the data block, the inode (new pointer and size) and the block bitmap. The device writes them one at a time, so a crash can leave only some of them done. If the inode is written but not the bitmap, the block looks free and could be given to a second file. If the bitmap is written but not the inode, the block is leaked. If only the inode and bitmap are written, the metadata agrees but the file contains rubbish.
>
> Older systems repaired this with a full scan (`fsck`), which takes time proportional to the size of the disk. **Journaling** (write-ahead logging) makes recovery proportional to the size of a small log. The file system first writes a **transaction** describing the update to the journal, then a commit record, and only then writes the blocks to their final places.
>
> > [!example] Metadata journaling, ordered mode
> > 1. Write the data block to its final place.
> > 2. Write the begin record, new inode and new bitmap to the journal, and wait.
> > 3. Write the commit record, and wait. The update now counts as having happened.
> > 4. Checkpoint: write the inode and bitmap to their final places.
> > 5. Later, mark the journal space as free.
>
> After a crash, recovery **replays** every committed transaction and ignores any without a commit record. Replaying is safe because it is **idempotent**: writing the same block contents twice gives the same result as writing them once. Full data journaling logs the data as well, so all file data is written twice. Ordered mode avoids that cost, and by writing the data first it never lets an inode point at a block that was not written.


## 36.5 Hard disk timing and scheduling

> [!sec]- Read 36.5
> A hard disk has spinning platters and an arm that moves the heads between tracks. One request costs:
>
> $$T = T_{\text{seek}} + T_{\text{rotation}} + T_{\text{transfer}}$$
>
> The average **rotational delay** is half a revolution, because the wanted sector is equally likely to be anywhere on the track.
>
> > [!example] One random 4 KB read
> > A disk spins at 7200 RPM, has a 9 ms average seek and transfers 150 MB/s (1 MB = $10^6$ bytes).
> > One revolution: $60000/7200 = 8.33$ ms, so the average rotational delay is $4.17$ ms.
> > Transfer: $4000/(150 \times 10^6)$ s $= 0.027$ ms.
> > Total: $9 + 4.17 + 0.027 = 13.2$ ms, or about 76 reads per second.
> > Throughput is about 0.3 MB/s, compared with 150 MB/s for sequential access.
>
> That gap of several hundred times explains why file systems place related blocks close together and why databases prefer sequential logs. It also makes **disk scheduling** worthwhile. SSTF (shortest seek time first) serves the nearest request, which is fast on average but can starve distant ones. **SCAN**, the lift algorithm, sweeps the arm in one direction serving requests and then reverses, so every request is reached. C-SCAN serves in one direction only and then returns, which gives more even waiting times.


## 36.6 RAID

> [!sec]- Read 36.6
> **RAID** combines several disks into one logical disk for capacity, speed, reliability or a mix. With $N$ disks of capacity $C$:
>
> | Level | Idea | Usable capacity | Disk failures survived | Disk operations per small write |
> |---|---|---|---|---|
> | 0 | Striping only | $NC$ | 0 | 1 |
> | 1 | Mirroring in pairs | $NC/2$ | 1 for certain, up to $N/2$ if lucky | 2 |
> | 4 | Striping, one parity disk | $(N-1)C$ | 1 | 4 |
> | 5 | Striping, parity rotated round the disks | $(N-1)C$ | 1 | 4 |
> | 6 | Two independent check blocks per stripe | $(N-2)C$ | 2 | 6 |
>
> **Parity** is the XOR of the data blocks in a stripe. Because $x \oplus x = 0$, any one missing block is the XOR of all the surviving blocks.
>
> ```python
> from functools import reduce
> data = [0b1011, 0b0110, 0b1100]
> xor = lambda blocks: reduce(lambda a, b: a ^ b, blocks)
> p = xor(data)
> print(format(p, "04b"))                         # 0001
> print(format(xor([data[0], data[2], p]), "04b"))  # 0110
> ```
>
> A small write under RAID 5 reads the old data and old parity, computes $P_{new} = P_{old} \oplus D_{old} \oplus D_{new}$, then writes both back: four operations. RAID 4 sends every parity update to the same disk, which becomes the bottleneck. RAID 5 fixes this by rotating the parity. RAID is not a backup. It does nothing about deletion, corruption by software, theft or fire.


## 36.7 Solid-state drives

> [!sec]- Read 36.7
> Flash memory has no moving parts, so there is no seek or rotation, and random reads take tens to hundreds of microseconds. It has its own awkward rules. Data is read and written in **pages** of a few kilobytes, but a page can be programmed only after it has been erased, and erasing works on a whole **erase block** of many pages. Erasing takes milliseconds, and each block wears out after a limited number of erase cycles.
>
> The drive hides this behind a **flash translation layer** (FTL), firmware that maps logical block numbers to physical pages. An overwrite goes to a fresh page, the map is updated, and the old page is marked invalid. **Garbage collection** later picks a block with many invalid pages, copies out the live ones and erases the block. The extra copying causes **write amplification**, the ratio of bytes written to flash to bytes written by the host.
>
> If garbage collection reclaims blocks in which a fraction $u$ of the pages is still live, then freeing $(1-u)$ of a block costs $u$ of a block in copies, so the write amplification is $1/(1-u)$. At $u = 0.8$ that is 5. This is why drives keep spare space and why the TRIM command, which tells the drive that blocks have been deleted, helps. **Wear levelling** spreads erases evenly so that no block dies early.

## Key Terms

[[36 Definitions#Block|block]], [[36 Definitions#Inode|inode]], [[36 Definitions#Directory|directory]], [[36 Definitions#Hard link|hard link]], [[36 Definitions#Superblock|superblock]], [[36 Definitions#Extent|extent]], [[36 Definitions#File allocation table|file allocation table]], [[36 Definitions#Journaling|journaling]], [[36 Definitions#Rotational delay|rotational delay]], [[36 Definitions#RAID|RAID]], [[36 Definitions#Parity|parity]], [[36 Definitions#Flash translation layer|flash translation layer]], [[36 Definitions#Write amplification|write amplification]], [[36 Definitions#Wear levelling|wear levelling]]

## Summary

A file system turns numbered disk blocks into named files, and has to do it quickly and survive crashes and failed drives.

---
Worked problems are in [[36 Practice Questions]] and the chapter paper is [[36 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 36})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 36, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
