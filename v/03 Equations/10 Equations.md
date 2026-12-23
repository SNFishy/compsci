---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 10
page: "eqns"
tags: ["oc/ch10", "oc/equations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 10"]]})
```

> [!tabs]
> [[10 Source Notes|Source]] [[10 Simple Notes|Simple]] [[10 Derivations|Proofs]] [[10 Flashcards|Flashcards]] [[10 Practice Questions|Questions]] [[10 Exam Paper|Paper]] [[10 Definitions|Defs]] **Eqns** [[09 Equations|◀ 9]] [[11 Equations|11 ▶]]

# 10 · Equations

> [!hero] Chapter 10: The CPU and assembly language

> [!lede]
> Chapter 10: The CPU and assembly language

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Addressable locations
$$ N = 2^{a} $$
where $N$ = number of different addresses, $a$ = number of address bus lines
Use to find the largest memory. Multiply by the bytes in each location for the size in bytes.

### Number of opcodes
$$ I = 2^{k} $$
where $I$ = greatest number of different operations, $k$ = bits in the opcode
Use for instruction format questions. The operand has the bits that are left.

### Cycles without and with a pipeline
$$ T_{\text{plain}} = n s \qquad T_{\text{pipe}} = s + (n - 1) $$
where $n$ = number of instructions, $s$ = number of stages of one cycle each
Use when there are no branches or other stalls.

### Time for a program
$$ t = \frac{n \times c}{f} $$
where $t$ = time in seconds, $n$ = number of instructions, $c$ = average cycles per instruction, $f$ = clock speed in Hz
Use to compare processors: a higher clock speed helps only if $n$ and $c$ do not grow.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
