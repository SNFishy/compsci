---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 27
page: "eqns"
tags: ["oc/ch27", "oc/equations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 27"]]})
```

> [!tabs]
> [[27 Source Notes|Source]] [[27 Simple Notes|Simple]] [[27 Derivations|Proofs]] [[27 Flashcards|Flashcards]] [[27 Practice Questions|Questions]] [[27 Exam Paper|Paper]] [[27 Definitions|Defs]] **Eqns** [[26 Equations|◀ 26]] [[28 Equations|28 ▶]]

# 27 · Equations

> [!hero] Chapter 27: Combinational and sequential logic

> [!lede]
> Chapter 27: Combinational and sequential logic

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### 2-to-1 multiplexer
$$ Y = \overline{S}\cdot D_0 + S\cdot D_1 $$
where $Y$ = output, $S$ = select line, $D_0$ = input chosen when $S$ is 0, $D_1$ = input chosen when $S$ is 1
Use for one-bit selection. Repeat it for each bit of a word.

### Full adder
$$ S = A\oplus B\oplus C_{in},\qquad C_{out} = A\cdot B + C_{in}\cdot(A\oplus B) $$
where $A$ = first bit, $B$ = second bit, $C_{in}$ = carry in, $S$ = sum bit, $C_{out}$ = carry out
Use for each column of a binary adder.

### Subtraction with an adder
$$ A - B = A + \overline{B} + 1 $$
where $\overline{B}$ = $B$ with every bit inverted
Use when one adder must both add and subtract in two's complement. The 1 enters through the first carry in.

### Minimum clock period
$$ T_{clk} \ge t_{cq} + t_{logic} + t_{su} $$
where $T_{clk}$ = clock period, $t_{cq}$ = clock-to-Q delay, $t_{logic}$ = longest logic delay between registers, $t_{su}$ = setup time
Use when finding the maximum frequency, which is $1/T_{clk}$.

### Hold condition
$$ t_{cq} + t_{short} \ge t_h $$
where $t_{short}$ = shortest logic delay between registers, $t_h$ = hold time
Use when checking that new data does not arrive too early.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
