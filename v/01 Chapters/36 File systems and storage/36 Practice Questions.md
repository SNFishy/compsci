---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 36
page: "questions"
tags: ["oc/ch36", "oc/questions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 36"]]})
```

> [!tabs]
> [[36 Source Notes|Source]] [[36 Simple Notes|Simple]] [[36 Derivations|Proofs]] [[36 Flashcards|Flashcards]] **Questions** [[36 Exam Paper|Paper]] [[36 Definitions|Defs]] [[36 Equations|Eqns]] [[35 Practice Questions|◀ 35]] [[37 Practice Questions|37 ▶]]

# 36 · Practice Questions

> [!lede]
> 31 questions for chapter 36

> [!about]- How this page works
> 17 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 36})
```

> [!list]- Show all 31 questions as one long list (for searching or printing)
> ### Question 36-1
> State three items of metadata stored in an inode. [3]
>
> > [!mine]- Mark scheme
> > - file size ✓
> > - owner or permissions ✓
> > - pointers to data blocks, or timestamps, or link count ✓
>
>
> ### Question 36-2
> Explain how a journal keeps a file system consistent after a power failure. [4]
>
> > [!mine]- Mark scheme
> > - the update is written to a log before the real structures are changed ✓
> > - a commit record is written once the log entry is complete ✓
> > - on restart, committed transactions are replayed ✓
> > - uncommitted transactions are ignored, so no partial update is seen ✓
>
>
> ### Question 36-3
> Compare inode-based allocation with a file allocation table for random access to a large file. [3]
>
> > [!mine]- Mark scheme
> > - with inodes, a block is found by indexing through at most a few levels of pointers ✓
> > - with FAT, the chain must be followed link by link from the first cluster ✓
> > - so FAT access grows linearly with the position, while the inode method has a small fixed limit ✓
>
>
> ### Question 36-4
> A disk spins at 6000 RPM with an average seek of 8 ms. Ignoring transfer time, calculate the average access time. [3]
>
> > [!mine]- Mark scheme
> > - one revolution takes 60000 / 6000 = 10 ms ✓
> > - the average rotational delay is 5 ms ✓
> > - the total is 8 + 5 = 13 ms ✓
>
>
> ### Question 36-5
> Describe two ways in which an SSD's firmware extends its life or performance. [2]
>
> > [!mine]- Mark scheme
> > - wear levelling spreads erases evenly over the blocks ✓
> > - garbage collection or remapping writes to fresh pages, so a block is not erased for each overwrite ✓
>
>
> ### Question 36-6
> Why does a multi-level index use a few direct pointers as well as indirect ones? [3]
>
> > [!mine]- Model answer
> > Most files are small, so direct pointers serve them with no extra disk reads, while indirect blocks are only paid for by the few large files.
>
>
> ### Question 36-7
> Why must the commit record be written after the rest of the transaction? [3]
>
> > [!mine]- Model answer
> > If it reached the disk first, a crash could leave a transaction that looks complete but contains rubbish, and recovery would replay it.
>
>
> ### Question 36-8
> Why does RAID 5 rotate the parity blocks among the disks? [3]
>
> > [!mine]- Model answer
> > Every small write updates parity, so a single parity disk would be a bottleneck. Rotating it spreads that load.
>
>
> ### Question 36-9
> Why is random access on a hard disk so much slower than sequential access? [3]
>
> > [!mine]- Model answer
> > Each random request pays a seek and a rotational delay of several milliseconds, while a sequential read pays them once and then streams data.
>
>
> ### Question 36-10
> Why can an SSD not simply overwrite a page in place? [3]
>
> > [!mine]- Model answer
> > Flash pages can be programmed only after an erase, and erasing affects a whole block of pages, so the drive writes to a fresh page and remaps.
>
>
> ### Question 36-11
> True or false? A hard link and the original name refer to the same inode. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Both directory entries hold the same inode number, and neither is more original than the other.
>
>
> ### Question 36-12
> True or false? Metadata journaling in ordered mode writes file data to the journal. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Only metadata is logged. The data goes straight to its final place before the commit.
>
>
> ### Question 36-13
> True or false? The average rotational delay is the time for one full revolution. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It is half a revolution on average.
>
>
> ### Question 36-14
> True or false? RAID 0 is more likely to lose data than a single disk. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** There is no redundancy, so the failure of any one disk destroys the array.
>
>
> ### Question 36-15
> True or false? An SSD that is nearly full tends to have higher write amplification. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Reclaimed blocks contain more live pages, which have to be copied.
>
>
> ### Question 36-16
> True or false? Deleting a file always frees its blocks at once. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Other hard links or open file handles keep the inode and its blocks alive.
>
>
> ### Question 36-17
> True or false? XOR parity can rebuild one missing block in a stripe if you know which block is missing. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** The missing block is the XOR of all the others.
>
>
> ### Question 36-18
> An inode has 6 direct pointers, one single indirect pointer. Blocks are 4096 bytes and each pointer is 4 bytes. How many data blocks can the largest file have? [3]
>
> > [!mine]- Worked answer
> > Pointers per block: 4096 / 4 = 1024.
> > Single indirect: 1024 blocks.
> > Total: 6 + 1024 = 1030 blocks.
> > **Answer: $1{,}030$**
>
>
> ### Question 36-19
> Blocks are 4096 bytes, pointers are 4 bytes, and an inode has 10 direct pointers, then one single and one double indirect pointer. The inode is already in memory and nothing else is cached. How many disk blocks must be read to fetch the byte at offset 3964144928 of the file (count the data block)? [3]
>
> > [!mine]- Worked answer
> > Block number within the file: 3964144928 // 4096 = 967808.
> > Blocks 0 to 9 are direct, 10 to 1033 are single indirect, and later ones are double indirect.
> > Block 967808 is reached through the double indirect pointer, so 3 block reads are needed: 3.
> > **Answer: $3$**
>
>
> ### Question 36-20
> Part of a file allocation table is `{3: -1, 7: 16, 8: 7, 9: 8, 11: 9, 16: -1, 17: 3, 18: 17, 20: 11}`, where each entry gives the next cluster and -1 marks the end of a file. A file starts at cluster 20. List its clusters in order. [2]
>
> > [!mine]- Worked answer
> > Start at cluster 20.
> > The entry for 20 is 11.
> > The entry for 11 is 9.
> > The entry for 9 is 8.
> > The entry for 8 is 7.
> > The entry for 7 is 16.
> > The entry for 16 is -1, so the file is 20, 11, 9, 8, 7, 16.
> > **Answer: $\texttt{20,\ 11,\ 9,\ 8,\ 7,\ 16}$**
>
>
> ### Question 36-21
> A hard disk spins at 5400 RPM with an average seek time of 10 ms and a transfer rate of 100 MB/s. Find the average time in ms to read one random block of 1000 kB. (1 kB = 1000 bytes, 1 MB = 1000000 bytes.) [3]
>
> > [!mine]- Worked answer
> > One revolution takes 60000 / 5400 = 11.11 ms, so the average rotational delay is 5.556 ms.
> > Transfer: 1000000 / 100000000 s = 10 ms.
> > Total: 10 + 5.556 + 10 = 25.56 ms.
> > **Answer: $25.56\text{ ms}$**
>
>
> ### Question 36-22
> The disk head is at track 151. Requests arrive in this order: 133, 14, 39, 60, 29, 111. They are served with shortest seek time first (SSTF). List the tracks in the order they are served. [2]
>
> > [!mine]- Worked answer
> > Start at track 151.
> > Apply the rule at each step to choose the next request.
> > Order: 133, 111, 60, 39, 29, 14.
> > **Answer: $\texttt{133,\ 111,\ 60,\ 39,\ 29,\ 14}$**
>
>
> ### Question 36-23
> 8 disks of 4 TB each are combined using RAID 6. What is the usable capacity in TB? [2]
>
> > [!mine]- Worked answer
> > RAID 6 uses two disks' worth of space for check data.
> > Data disks: 6.
> > Capacity: 6 × 4 = 24 TB.
> > **Answer: $24$**
>
>
> ### Question 36-24
> In a RAID 5 stripe the old parity is `111000`. A data block changes from `110001` to `100110`. What is the new parity? [2]
>
> > [!mine]- Worked answer
> > New parity = old parity XOR old data XOR new data.
> > `111000` XOR `110001` = `001001`.
> > `001001` XOR `100110` = `101111`.
> > **Answer: $\texttt{101111}$**
>
>
> ### Question 36-25
> Garbage collection on an SSD always reclaims blocks in which 20% of the pages are still live. Using $W = 1/(1-u)$, find the write amplification. [2]
>
> > [!mine]- Worked answer
> > $u = 0.2$.
> > $W = 1/0.8$ = 1.25.
> > **Answer: $1.25$**
>
>
> ### Question 36-26
> An inode has 14 direct pointers, one single indirect pointer and one double indirect pointer. Blocks are 8192 bytes and each pointer is 8 bytes. How many data blocks can the largest file have? [3]
>
> > [!mine]- Worked answer
> > Pointers per block: 8192 / 8 = 1024.
> > Single indirect: 1024 blocks. Double indirect: 1024 × 1024 = 1048576 blocks.
> > Total: 14 + 1024 + 1048576 = 1049614 blocks.
> > **Answer: $1{,}049{,}614$**
>
>
> ### Question 36-27
> Blocks are 1024 bytes, pointers are 4 bytes, and an inode has 10 direct pointers, then one single and one double indirect pointer. The inode is already in memory and nothing else is cached. How many disk blocks must be read to fetch the byte at offset 8260 of the file (count the data block)? [3]
>
> > [!mine]- Worked answer
> > Block number within the file: 8260 // 1024 = 8.
> > Blocks 0 to 9 are direct, 10 to 265 are single indirect, and later ones are double indirect.
> > Block 8 is reached through a direct pointer, so 1 block is read.
> > **Answer: $1$**
>
>
> ### Question 36-28
> Part of a file allocation table is `{2: -1, 3: 4, 4: 8, 5: 2, 6: 5, 7: -1, 8: 6, 9: 7, 18: 9}`, where each entry gives the next cluster and -1 marks the end of a file. A file starts at cluster 3. List its clusters in order. [2]
>
> > [!mine]- Worked answer
> > Start at cluster 3.
> > The entry for 3 is 4.
> > The entry for 4 is 8.
> > The entry for 8 is 6.
> > The entry for 6 is 5.
> > The entry for 5 is 2.
> > The entry for 2 is -1, so the file is 3, 4, 8, 6, 5, 2.
> > **Answer: $\texttt{3,\ 4,\ 8,\ 6,\ 5,\ 2}$**
>
>
> ### Question 36-29
> A hard disk spins at 12000 RPM with an average seek time of 4 ms and a transfer rate of 125 MB/s. Find the average time in ms to read one random block of 4 kB. (1 kB = 1000 bytes, 1 MB = 1000000 bytes.) [3]
>
> > [!mine]- Worked answer
> > One revolution takes 60000 / 12000 = 5 ms, so the average rotational delay is 2.5 ms.
> > Transfer: 4000 / 125000000 s = 0.032 ms.
> > Total: 4 + 2.5 + 0.032 = 6.532 ms.
> > **Answer: $6.532\text{ ms}$**
>
>
> ### Question 36-30
> The disk head is at track 44. Requests arrive in this order: 29, 31, 71, 191, 28, 137. They are served by the lift algorithm, first moving towards higher tracks and turning round at the last request in each direction (not at the edge of the disk). How many tracks does the head cross in total? [3]
>
> > [!mine]- Worked answer
> > Order of service: 71, 137, 191, 31, 29, 28.
> > Moves: 27 + 66 + 54 + 160 + 2 + 1.
> > Total: 310 tracks.
> > **Answer: $310$**
>
>
> ### Question 36-31
> 6 disks of 2 TB each are combined using RAID 0. What is the usable capacity in TB? [2]
>
> > [!mine]- Worked answer
> > RAID 0 has no redundancy, so all the disks hold data.
> > Data disks: 6.
> > Capacity: 6 × 2 = 12 TB.
> > **Answer: $12$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
