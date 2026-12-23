---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 4
page: "eqns"
tags: ["oc/ch04", "oc/equations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 4"]]})
```

> [!tabs]
> [[04 Source Notes|Source]] [[04 Simple Notes|Simple]] [[04 Derivations|Proofs]] [[04 Flashcards|Flashcards]] [[04 Practice Questions|Questions]] [[04 Exam Paper|Paper]] [[04 Definitions|Defs]] **Eqns** [[03 Equations|◀ 3]] [[05 Equations|5 ▶]]

# 4 · Equations

> [!hero] Chapter 4: Testing and software development

> [!lede]
> Chapter 4: Testing and software development

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Paths through independent decisions
$$ P = 2^{n} $$
where $P$ = number of different paths, $n$ = number of yes/no decisions one after another
Use to show why testing every path is not practical.

### Boundary tests for one range
$$ T = \{\, a-1,\ a,\ b,\ b+1 \,\} $$
where $T$ = set of boundary test values, $a$ = smallest whole number allowed, $b$ = largest whole number allowed
Use when a program accepts whole numbers from $a$ to $b$ inclusive.

### Test pass rate
$$ r = \frac{\text{tests passed}}{\text{tests run}} \times 100\% $$
where $r$ = percentage of tests passed
Use for reporting progress. A rate of 100% does not prove that there are no faults.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
