---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 39
page: "simple"
tags: ["oc/ch39", "oc/simple"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 39"]]})
```

> [!tabs]
> [[39 Source Notes|Source]] **Simple** [[39 Derivations|Proofs]] [[39 Flashcards|Flashcards]] [[39 Practice Questions|Questions]] [[39 Exam Paper|Paper]] [[39 Definitions|Defs]] [[39 Equations|Eqns]] [[38 Simple Notes|◀ 38]] [[40 Simple Notes|40 ▶]]

# 39 · Network flow and matching (simple)

> [!lede]
> Chapter 39 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 39, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 39})
```

> [!oneline] In one sentence
> The amount of water you can push through a set of pipes is fixed by the narrowest place where all the pipes could be cut.

Picture water pipes from a reservoir to a town. Each pipe has a limit. You open a route, then another, and keep adding while there is room. Sometimes you find that an earlier choice was poor, so you send some water back and use a better route. When no route has room, you are finished.

How do you know that you cannot do better? Draw a line that separates the reservoir from the town. All the water must cross it. If the pipes crossing the line are full, no plan can beat yours.

## The rules of flow (39.1)
- No pipe carries more than its [[39 Definitions#Capacity|capacity]].
- Whatever flows into a junction flows out again.
- The value of a flow is how much leaves the source.

## Finding the best flow (39.2, 39.3)
- The [[39 Definitions#Residual graph|residual graph]] shows the room left and the flow that can be undone.
- Find a path, push as much as the tightest edge allows, and repeat.
- [[39 Definitions#Edmonds-Karp|Edmonds-Karp]] always picks a path with the fewest edges, which keeps it fast.

## Proving it is the best (39.4)
- A cut separates source from sink. Its size is the capacity going across.
- The biggest flow always equals the smallest [[39 Definitions#Cut|cut]].

## Pairing things up (39.5, 39.6)
- Matching people to jobs is a flow problem where every edge has capacity 1.
- Many planning problems become easy once you draw the right network.

## Common mistakes
- Forgetting the backward edges in the residual graph.
- Counting edges that go from T back to S in the capacity of a cut.
- Taking the largest edge on a path, not the smallest, as the bottleneck.

## Links to related chapters
- [[29 Simple Notes|29 · Graph algorithms]]: breadth-first search finds the augmenting paths.
- [[30 Simple Notes|30 · Greedy algorithms]]: flow shows how to repair a greedy method by undoing choices.
- [[40 Simple Notes|40 · P, NP and NP-completeness]]: matching in two groups is easy, but matching in three groups is NP-complete.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 39})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 39, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
