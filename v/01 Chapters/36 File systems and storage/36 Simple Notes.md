---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 36
page: "simple"
tags: ["oc/ch36", "oc/simple"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 36"]]})
```

> [!tabs]
> [[36 Source Notes|Source]] **Simple** [[36 Derivations|Proofs]] [[36 Flashcards|Flashcards]] [[36 Practice Questions|Questions]] [[36 Exam Paper|Paper]] [[36 Definitions|Defs]] [[36 Equations|Eqns]] [[35 Simple Notes|◀ 35]] [[37 Simple Notes|37 ▶]]

# 36 · File systems and storage (simple)

> [!lede]
> Chapter 36 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 36, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 36})
```

> [!oneline] In one sentence
> A file system is the librarian of a disk: it knows where every piece of every file is, and it keeps notes so that a power cut does not ruin the catalogue.

Think of a library where every book has been cut into equal chunks and put on numbered shelves. The catalogue card for a book lists which shelves hold its chunks. The card is the inode, the shelves are disk blocks, and the sign at the front that matches titles to card numbers is the directory.

If the librarian is interrupted while moving a book, the cards and the shelves may disagree. So before moving anything, the librarian writes the plan in a notebook. After an interruption, they read the notebook and finish the job. That notebook is the journal.

## How files are stored (36.1 to 36.3)
- An [[36 Definitions#Inode|inode]] holds everything about a file except its name.
- A directory is a list of names and inode numbers.
- Small files use direct pointers. Big files go through blocks of pointers.
- A [[36 Definitions#File allocation table|file allocation table]] stores each file as a chain of clusters.

## Surviving crashes (36.4)
- One small change to a file means several separate disk writes.
- [[36 Definitions#Journaling|Journaling]] writes the plan first, then a commit record, then the real changes.
- After a crash, committed plans are redone and unfinished ones are ignored.

## Speed of disks and SSDs (36.5, 36.7)
- A hard disk must move its arm and wait for the platter to turn, so random access is slow.
- Reading blocks in order is hundreds of times faster on a hard disk.
- An SSD has no moving parts, but it must erase large blocks before it can reuse them.

## Many disks as one (36.6)
- Striping spreads data for speed. Mirroring keeps a second copy.
- [[36 Definitions#Parity|Parity]] lets you rebuild one lost disk from the others.
- RAID protects against a dead disk, not against deleting a file.

## Common mistakes
- Saying the inode stores the file name. The directory does.
- Using a full revolution as the average rotational delay. It is half a revolution.
- Treating RAID as a backup.

## Links to related chapters
- [[34 Simple Notes|34 · Virtual memory]]: both map logical numbers to physical ones, and the page cache joins them.
- [[08 Simple Notes|8 · Logic gates and circuits]]: parity is just XOR.
- [[46 Simple Notes|46 · Distributed systems]]: replicated logs extend journaling to many machines.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 36})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 36, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
