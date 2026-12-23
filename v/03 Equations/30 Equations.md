---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 30
page: "eqns"
tags: ["oc/ch30", "oc/equations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 30"]]})
```

> [!tabs]
> [[30 Source Notes|Source]] [[30 Simple Notes|Simple]] [[30 Derivations|Proofs]] [[30 Flashcards|Flashcards]] [[30 Practice Questions|Questions]] [[30 Exam Paper|Paper]] [[30 Definitions|Defs]] **Eqns** [[29 Equations|◀ 29]] [[31 Equations|31 ▶]]

# 30 · Equations

> [!hero] Chapter 30: Greedy algorithms

> [!lede]
> Chapter 30: Greedy algorithms

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Cost of a prefix-free code
$$ B = \sum_i f_i\,\ell_i $$
where $B$ = total bits, $f_i$ = frequency of symbol $i$, $\ell_i$ = length of its code word
Use when comparing codes. For a Huffman tree the same total is the sum of all merged frequencies.

### Fractional knapsack ratio
$$ r_i = \frac{v_i}{w_i} $$
where $r_i$ = value per unit of weight, $v_i$ = value of item $i$, $w_i$ = weight of item $i$
Use for ordering the items from the highest ratio to the lowest, only when items can be divided.

### Greedy set cover guarantee
$$ g \le \lceil k \ln n \rceil $$
where $g$ = number of sets used by the greedy rule, $k$ = number of sets in the best cover, $n$ = number of elements (at least 2)
Use for bounding how far greedy set cover can be from the best answer.

### Running time of sort-based greedy algorithms
$$ T(n) = O(n\log n) + O(n) = O(n\log n) $$
where $n$ = number of items
Use when a greedy algorithm sorts its input and then scans it once.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
