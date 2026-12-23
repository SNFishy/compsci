---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 31
page: "eqns"
tags: ["oc/ch31", "oc/equations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 31"]]})
```

> [!tabs]
> [[31 Source Notes|Source]] [[31 Simple Notes|Simple]] [[31 Derivations|Proofs]] [[31 Flashcards|Flashcards]] [[31 Practice Questions|Questions]] [[31 Exam Paper|Paper]] [[31 Definitions|Defs]] **Eqns** [[30 Equations|◀ 30]] [[32 Equations|32 ▶]]

# 31 · Equations

> [!hero] Chapter 31: Dynamic programming

> [!lede]
> Chapter 31: Dynamic programming

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Running time of a dynamic program
$$ T = S \times W $$
where $T$ = running time, $S$ = number of different subproblems, $W$ = work for each subproblem not counting the smaller ones
Use for estimating the cost of any memoised or tabulated solution.

### Longest common subsequence
$$ L(i,j)=\begin{cases}0 & i=0 \text{ or } j=0\\ L(i-1,j-1)+1 & x_i=y_j\\ \max(L(i-1,j),\,L(i,j-1)) & x_i\ne y_j\end{cases} $$
where $L(i,j)$ = length for the first $i$ characters of $X$ and first $j$ of $Y$
Use for comparing two sequences where gaps are allowed. It takes $\Theta(mn)$ time.

### Edit distance
$$ D(i,j)=\min\big(D(i-1,j)+1,\;D(i,j-1)+1,\;D(i-1,j-1)+c\big) $$
where $D(i,j)$ = distance between prefixes of lengths $i$ and $j$, $c$ = 0 if the last characters match and 1 if they do not
Use for the fewest edits between two strings, with $D(i,0)=i$ and $D(0,j)=j$.

### 0/1 knapsack
$$ K(i,c)=\max\big(K(i-1,c),\;K(i-1,c-w_i)+v_i\big) $$
where $K(i,c)$ = best value from the first $i$ items with capacity $c$, $w_i$ = weight of item $i$, $v_i$ = value of item $i$
Use when each item is taken whole at most once. The second option is allowed only if $w_i \le c$.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
