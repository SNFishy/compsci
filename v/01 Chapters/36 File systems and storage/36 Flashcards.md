---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 36
page: "flashcards"
tags: ["oc/ch36", "oc/flashcards"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 36"]]})
```

> [!tabs]
> [[36 Source Notes|Source]] [[36 Simple Notes|Simple]] [[36 Derivations|Proofs]] **Flashcards** [[36 Practice Questions|Questions]] [[36 Exam Paper|Paper]] [[36 Definitions|Defs]] [[36 Equations|Eqns]] [[35 Flashcards|◀ 35]] [[37 Flashcards|37 ▶]]

# 36 · Flashcards

> [!lede]
> 83 flashcards for chapter 36. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch36/definitions
Define: Block::The fixed-size unit, often 4 KiB, in which a file system allocates and transfers data.
Define: Inode::A record holding a file's metadata and the pointers to its data blocks, but not its name.
Define: Directory::A special file whose contents map names to inode numbers.
Define: Hard link::An additional directory entry that refers to the same inode as an existing file.
Define: Superblock::The region that describes the whole file system, such as its block size and layout.
Define: Extent::A record giving the start and length of a contiguous run of blocks.
Define: File allocation table::A table with one entry per cluster, giving the next cluster in the same file.
Define: Journaling::Writing a description of an update to a log and committing it before changing the real structures.
Define: Rotational delay::The time for the wanted sector to turn under the head, on average half a revolution.
Define: RAID::Combining several disks into one logical disk to gain capacity, speed or fault tolerance.
Define: Parity::The XOR of the data blocks in a stripe, from which any one missing block can be rebuilt.
Define: Flash translation layer::SSD firmware that maps logical blocks to physical flash pages.
Define: Write amplification::The ratio of bytes physically written to flash to bytes written by the host.
Define: Wear levelling::Spreading erase operations evenly over flash blocks so that none wears out early.

## Name the term
#flashcards/oc/ch36/terms
Which term means: The fixed-size unit, often 4 KiB, in which a file system allocates and transfers data.::Block
Which term means: A record holding a file's metadata and the pointers to its data blocks, but not its name.::Inode
Which term means: A special file whose contents map names to inode numbers.::Directory
Which term means: An additional directory entry that refers to the same inode as an existing file.::Hard link
Which term means: The region that describes the whole file system, such as its block size and layout.::Superblock
Which term means: A record giving the start and length of a contiguous run of blocks.::Extent
Which term means: A table with one entry per cluster, giving the next cluster in the same file.::File allocation table
Which term means: Writing a description of an update to a log and committing it before changing the real structures.::Journaling
Which term means: The time for the wanted sector to turn under the head, on average half a revolution.::Rotational delay
Which term means: Combining several disks into one logical disk to gain capacity, speed or fault tolerance.::RAID
Which term means: The XOR of the data blocks in a stripe, from which any one missing block can be rebuilt.::Parity
Which term means: SSD firmware that maps logical blocks to physical flash pages.::Flash translation layer
Which term means: The ratio of bytes physically written to flash to bytes written by the host.::Write amplification
Which term means: Spreading erase operations evenly over flash blocks so that none wears out early.::Wear levelling

## Equations
#flashcards/oc/ch36/equations
State the formula for: Disk access time::$T = T_{seek} + \frac{1}{2} \cdot \frac{60}{R} + \frac{S}{B}$
In $T = T_{seek} + \frac{1}{2} \cdot \frac{60}{R} + \frac{S}{B}$, what does each symbol mean?::$T_{seek}$ = average seek time in seconds, $R$ = rotation speed in revolutions per minute, $S$ = request size in bytes, $B$ = transfer rate in bytes per second
When do you use: Disk access time?::Use for the average time of one random request to a hard disk.
State the formula for: Largest file with indirect pointers::$S_{max} = B\left(d + p + p^2 + p^3\right), \quad p = \frac{B}{a}$
In $S_{max} = B\left(d + p + p^2 + p^3\right), \quad p = \frac{B}{a}$, what does each symbol mean?::$B$ = block size in bytes, $d$ = number of direct pointers, $p$ = pointers per block, $a$ = bytes per pointer
When do you use: Largest file with indirect pointers?::Use for an inode with single, double and triple indirect pointers. Drop the terms that the inode does not have.
State the formula for: RAID 5 parity update::$P_{new} = P_{old} \oplus D_{old} \oplus D_{new}$
In $P_{new} = P_{old} \oplus D_{old} \oplus D_{new}$, what does each symbol mean?::$P$ = parity block, $D$ = data block being changed, $\oplus$ = bitwise XOR
When do you use: RAID 5 parity update?::Use for a small write: two reads and two writes, whatever the number of disks.
State the formula for: Write amplification from garbage collection::$W = \frac{1}{1-u}$
In $W = \frac{1}{1-u}$, what does each symbol mean?::$W$ = write amplification, $u$ = fraction of pages still live in the blocks being reclaimed
When do you use: Write amplification from garbage collection?::Use for estimating how free space affects the speed and life of an SSD.

## Key facts
#flashcards/oc/ch36/facts
What does an inode NOT contain?::The file's name, which is stored in the directory.
When are a file's blocks freed in a Unix-style system?::When the link count is zero and no process has the file open.
What does a FAT entry hold?::The number of the next cluster, an end-of-chain marker, or a free marker.
What makes a journal transaction count as having happened?::Its commit record has reached the disk.
Why is journal replay safe to repeat?::It is idempotent: writing the same contents again changes nothing.
Average rotational delay at 7200 RPM?::About 4.17 ms, half of the 8.33 ms revolution.
How many disk operations does a small RAID 5 write need?::Four: read old data and parity, write new data and parity.
How many disk failures can RAID 6 survive?::Any two.
What does TRIM tell an SSD?::That certain logical blocks are no longer in use, so they need not be copied.
Which is larger in flash, a page or an erase block?::An erase block, which contains many pages.

## Explain why
#flashcards/oc/ch36/why
Why does a multi-level index use a few direct pointers as well as indirect ones?::Most files are small, so direct pointers serve them with no extra disk reads, while indirect blocks are only paid for by the few large files.
Why must the commit record be written after the rest of the transaction?::If it reached the disk first, a crash could leave a transaction that looks complete but contains rubbish, and recovery would replay it.
Why does RAID 5 rotate the parity blocks among the disks?::Every small write updates parity, so a single parity disk would be a bottleneck. Rotating it spreads that load.
Why is random access on a hard disk so much slower than sequential access?::Each random request pays a seek and a rotational delay of several milliseconds, while a sequential read pays them once and then streams data.
Why can an SSD not simply overwrite a page in place?::Flash pages can be programmed only after an erase, and erasing affects a whole block of pages, so the drive writes to a fresh page and remaps.

## True or false
#flashcards/oc/ch36/truefalse
True or false: A hard link and the original name refer to the same inode.::True. Both directory entries hold the same inode number, and neither is more original than the other.
True or false: Metadata journaling in ordered mode writes file data to the journal.::False. Only metadata is logged. The data goes straight to its final place before the commit.
True or false: The average rotational delay is the time for one full revolution.::False. It is half a revolution on average.
True or false: RAID 0 is more likely to lose data than a single disk.::True. There is no redundancy, so the failure of any one disk destroys the array.
True or false: An SSD that is nearly full tends to have higher write amplification.::True. Reclaimed blocks contain more live pages, which have to be copied.
True or false: Deleting a file always frees its blocks at once.::False. Other hard links or open file handles keep the inode and its blocks alive.
True or false: XOR parity can rebuild one missing block in a stripe if you know which block is missing.::True. The missing block is the XOR of all the others.

## Quick questions
#flashcards/oc/ch36/mcq
Where is a file's name stored in a Unix-style file system?::In a directory entry (Directories map names to inode numbers, which allows several names for one file.)
A block holds 1024 pointers. How many data blocks can one double indirect pointer reach?::1048576 (It points to a block of 1024 pointers, each leading to a block of 1024 pointers.)
After a crash, recovery finds a transaction in the journal with no commit record. What does it do?::Ignores the transaction (Without a commit record the transaction may be incomplete, so it is treated as never having happened.)
Six 4 TB disks are used in RAID 5. What is the usable capacity?::20 TB (One disk's worth of space holds parity, leaving 5 × 4 TB.)
Which scheduling policy can starve requests that are far from the head?::SSTF (A steady stream of nearby requests can keep the arm away from distant ones for ever.)
What is the main reason FAT is slow for random access within a large file?::The chain of clusters must be followed from the start (Reaching cluster k needs k link steps.)
What does the flash translation layer do?::Maps logical block numbers to physical flash pages (It hides the erase-before-write rule from the operating system.)
A small write is made to a RAID 5 array of eight disks. How many disk operations does it need using the subtractive method?::4 (Read old data and old parity, write new data and new parity.)

## Cause and effect
#flashcards/oc/ch36/cause
What does this lead to: The inode is written but the bitmap is not before a crash?::The block still looks free and could be given to another file.
What does this lead to: The bitmap is written but the inode is not before a crash?::The block is leaked: marked used but owned by no file.
What does this lead to: Two disks fail in a RAID 5 array?::Data is lost, because parity can rebuild only one missing block per stripe.
What does this lead to: A file is badly fragmented on a hard disk?::Reading it needs many seeks, so throughput falls sharply.
What does this lead to: An SSD is almost full?::Garbage collection copies more live pages and write amplification rises.
What does this lead to: The last hard link is removed while a program has the file open?::The name disappears, but the blocks are kept until the file is closed.

## Common mistakes
#flashcards/oc/ch36/mistakes
What is wrong with: "The inode contains the file's name."::The name is in the directory entry. The inode holds metadata and block pointers.
What is wrong with: "RAID 5 means that no backup is needed."::RAID handles disk failure only. It copies deletions and corruption to the array straight away.
What is wrong with: "Journaling guarantees that the last few writes are never lost."::It guarantees consistency. Updates that were not committed before the crash are lost cleanly.
What is wrong with: "RAID 5 with N disks needs N operations for a small write."::It needs four, because the new parity can be computed from the old parity, old data and new data.
What is wrong with: "SSDs have no access-pattern problems because random reads are fast."::Random small writes increase garbage collection and write amplification.

## Sequences
#flashcards/oc/ch36/order
Put in order: Committing an update with ordered metadata journaling::Write the data block to its final place → Write the begin record and new metadata to the journal → Wait until those writes are safely on disk → Write the commit record to the journal → Write the metadata to its final place → Free the journal space
Put in order: Opening /home/notes.txt with nothing cached::Read the root directory's inode → Read the root directory's data and find `home` → Read the inode of `home` → Read the data of `home` and find `notes.txt` → Read the inode of `notes.txt`

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
