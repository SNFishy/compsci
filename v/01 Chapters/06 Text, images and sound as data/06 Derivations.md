---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 6
page: "derivations"
tags: ["oc/ch06", "oc/derivations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 6"]]})
```

> [!tabs]
> [[06 Source Notes|Source]] [[06 Simple Notes|Simple]] **Proofs** [[06 Flashcards|Flashcards]] [[06 Practice Questions|Questions]] [[06 Exam Paper|Paper]] [[06 Definitions|Defs]] [[06 Equations|Eqns]] [[05 Derivations|◀ 5]] [[07 Derivations|7 ▶]]

# 6 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 6, step by step. Practise putting the steps in order in [[Build the Proof]].

## The storage needed for a sound recording

> [!given] Start
> 3 minutes of stereo sound is recorded at 48 kHz with 16 bits per sample. Find the size in MB, where 1 MB is $10^6$ bytes.

1. Time in seconds: $3 \times 60 = 180$.
2. Samples per channel: $48\,000 \times 180 = 8\,640\,000$.
3. Both channels: $8\,640\,000 \times 2 = 17\,280\,000$ samples.
4. Bits: $17\,280\,000 \times 16 = 276\,480\,000$.
5. Bytes: $276\,480\,000 \div 8 = 34\,560\,000$.

> [!result] Result
> The recording needs 34.56 MB before compression.

## Finding an ISBN-13 check digit

> [!given] Start
> The first 12 digits are 978030640615. Digits are multiplied by 1 and 3 in turn, starting with 1.

1. Digits with weight 1 are 9, 8, 3, 6, 0, 1, which add up to 27.
2. Digits with weight 3 are 7, 0, 0, 4, 6, 5, which add up to 22.
3. Weighted total: $27 + 3 \times 22 = 93$.
4. $93 \operatorname{MOD} 10 = 3$.
5. The check digit brings the total to a multiple of 10: $10 - 3 = 7$.

> [!result] Result
> The check digit is 7, and the full code is 9780306406157.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
