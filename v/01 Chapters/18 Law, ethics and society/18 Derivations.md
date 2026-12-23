---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 18
page: "derivations"
tags: ["oc/ch18", "oc/derivations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 18"]]})
```

> [!tabs]
> [[18 Source Notes|Source]] [[18 Simple Notes|Simple]] **Proofs** [[18 Flashcards|Flashcards]] [[18 Practice Questions|Questions]] [[18 Exam Paper|Paper]] [[18 Definitions|Defs]] [[18 Equations|Eqns]] [[17 Derivations|◀ 17]] [[19 Derivations|19 ▶]]

# 18 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 18, step by step. Practise putting the steps in order in [[Build the Proof]].

## Working out whether a data practice follows the principles

> [!given] Start
> a gym app records location every minute, keeps it for ever, and sells it to advertisers, and says nothing about this

1. Lawfulness, fairness and transparency: users are not told, so this fails.
2. Purpose limitation: the data was collected for exercise tracking but is used for advertising, so this fails.
3. Data minimisation: location is needed only during a workout, not every minute of the day.
4. Storage limitation: keeping it for ever is longer than needed.
5. Fixes: record only during workouts, set a deletion date, explain the use clearly, and have a valid legal basis such as consent before sharing.

> [!result] Result
> a practice that respects each principle and can be shown to do so (accountability)

## Checking an algorithm for unequal results

> [!given] Start
> a loan program accepts 180 of 300 applicants in group P and 60 of 200 in group Q

1. Rate for P: $180 / 300 = 0.6$.
2. Rate for Q: $60 / 200 = 0.3$.
3. Ratio of the lower rate to the higher: $0.3 / 0.6 = 0.5$.
4. Group Q is accepted half as often, so look for a cause: biased training data, or a feature that stands in for the group, such as postcode.

> [!result] Result
> evidence of unequal results that needs investigation, not yet proof of unfairness

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
