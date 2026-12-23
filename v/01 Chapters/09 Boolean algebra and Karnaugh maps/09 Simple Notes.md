---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 9
page: "simple"
tags: ["oc/ch09", "oc/simple"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 9"]]})
```

> [!tabs]
> [[09 Source Notes|Source]] **Simple** [[09 Derivations|Proofs]] [[09 Flashcards|Flashcards]] [[09 Practice Questions|Questions]] [[09 Exam Paper|Paper]] [[09 Definitions|Defs]] [[09 Equations|Eqns]] [[08 Simple Notes|◀ 8]] [[10 Simple Notes|10 ▶]]

# 9 · Boolean algebra and Karnaugh maps (simple)

> [!lede]
> Chapter 9 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 9, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 9})
```

> [!oneline] In one sentence
> Boolean algebra is a set of rules for rewriting true/false statements in a shorter way without changing their meaning.

People do this all the time. "You can come in if you have a ticket, or if you have a ticket and a hat" just means "you can come in if you have a ticket". The hat makes no difference. That is the absorption law, $A + AB = A$.

A Karnaugh map does the same with a picture. You lay out the truth table so that cases that are nearly the same sit next to each other. When two neighbours are both 1, the thing that differs between them cannot matter, so you cross it out. Bigger blocks let you cross out more.

## The laws (9.1)
- A bar means NOT, $+$ means OR and a dot means AND.
- $A + \overline{A} = 1$ and $A \cdot \overline{A} = 0$.
- The [[09 Definitions#Absorption law|absorption law]] removes a longer term that contains a shorter one.

## De Morgan (9.2)
- Break the bar, change the sign: see [[09 Definitions#De Morgan's laws|De Morgan's laws]].
- Keep brackets round what was under the bar.
- Do one bar at a time, from the outside in.

## Simplifying (9.3)
- Bars first, then expand, then cancel, then take out common factors.
- You may repeat a term, because $X + X = X$.
- Write the name of the law beside each step.

## Karnaugh maps (9.4 and 9.5)
- Label the edges 00, 01, 11, 10, which is [[09 Definitions#Gray code|Gray code]].
- Group 1s in blocks of 1, 2, 4 or 8, as large as you can.
- The edges wrap round, so the four corners can be one group.
- Keep only the letters that stay the same in the group.

## Common mistakes
- Splitting a bar without changing the sign.
- Making groups of 3 or 6.
- Labelling the map 00, 01, 10, 11.

## Links to related chapters
- [[08 Simple Notes|8 · Logic gates and circuits]]: the circuits that these expressions describe.
- [[19 Simple Notes|19 · Logic, sets and relations]]: the same laws in logic and in sets.
- [[27 Simple Notes|27 · Combinational and sequential logic]]: minimising larger circuits.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 9})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 9, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
