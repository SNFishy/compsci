---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 36
page: "eqns"
tags: ["oc/ch36", "oc/equations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 36"]]})
```

> [!tabs]
> [[36 Source Notes|Source]] [[36 Simple Notes|Simple]] [[36 Derivations|Proofs]] [[36 Flashcards|Flashcards]] [[36 Practice Questions|Questions]] [[36 Exam Paper|Paper]] [[36 Definitions|Defs]] **Eqns** [[35 Equations|◀ 35]] [[37 Equations|37 ▶]]

# 36 · Equations

> [!hero] Chapter 36: File systems and storage

> [!lede]
> Chapter 36: File systems and storage

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Disk access time
$$ T = T_{seek} + \frac{1}{2} \cdot \frac{60}{R} + \frac{S}{B} $$
where $T_{seek}$ = average seek time in seconds, $R$ = rotation speed in revolutions per minute, $S$ = request size in bytes, $B$ = transfer rate in bytes per second
Use for the average time of one random request to a hard disk.

### Largest file with indirect pointers
$$ S_{max} = B\left(d + p + p^2 + p^3\right), \quad p = \frac{B}{a} $$
where $B$ = block size in bytes, $d$ = number of direct pointers, $p$ = pointers per block, $a$ = bytes per pointer
Use for an inode with single, double and triple indirect pointers. Drop the terms that the inode does not have.

### RAID 5 parity update
$$ P_{new} = P_{old} \oplus D_{old} \oplus D_{new} $$
where $P$ = parity block, $D$ = data block being changed, $\oplus$ = bitwise XOR
Use for a small write: two reads and two writes, whatever the number of disks.

### Write amplification from garbage collection
$$ W = \frac{1}{1-u} $$
where $W$ = write amplification, $u$ = fraction of pages still live in the blocks being reclaimed
Use for estimating how free space affects the speed and life of an SSD.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
