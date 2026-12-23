---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 21
page: "simple"
tags: ["oc/ch21", "oc/simple"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 21"]]})
```

> [!tabs]
> [[21 Source Notes|Source]] **Simple** [[21 Derivations|Proofs]] [[21 Flashcards|Flashcards]] [[21 Practice Questions|Questions]] [[21 Exam Paper|Paper]] [[21 Definitions|Defs]] [[21 Equations|Eqns]] [[20 Simple Notes|◀ 20]] [[22 Simple Notes|22 ▶]]

# 21 · Counting and probability (simple)

> [!lede]
> Chapter 21 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 21, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 21})
```

> [!oneline] In one sentence
> Counting tells you how many possibilities there are, and probability tells you how likely each kind of result is.

Suppose you have 3 shirts and 4 pairs of trousers. You do not need to list the outfits: there are 3 × 4 = 12. If you pick 2 books from 5 to take on holiday, the order does not matter, so you count the ordered picks and divide by the number of orders. Most counting problems are built from these two ideas.

Probability with equal chances is then just a fraction: the number of results you want over the number of possible results. The surprises come from our intuition. In a class of only 23 people, it is slightly more likely than not that two share a birthday.

## Counting (21.1, 21.2)
- Stages multiply. Separate groups add.
- [[21 Definitions#Permutation|Permutation]]: order matters. [[21 Definitions#Combination|Combination]]: order does not.
- For "at least one", count everything and subtract "none".

## Forced results (21.3)
- [[21 Definitions#Pigeonhole principle|Pigeonhole principle]]: 13 people must include two born in the same month.
- It says that something exists, not where it is.

## Chance (21.4)
- [[21 Definitions#Conditional probability|Conditional probability]]: the chance of one thing when you know that another happened.
- [[21 Definitions#Bayes' theorem|Bayes' theorem]] turns the condition round.
- A good test for a rare problem can still give mostly false alarms.

## Averages in algorithms (21.5, 21.6)
- The [[21 Definitions#Expected value|expected value]] is the long-run average.
- You can always add expected values, even for events that affect each other.
- Collisions in a hash table appear much sooner than most people think.

## Common mistakes
- Using permutations when the order does not matter.
- Adding probabilities of events that overlap.
- Mixing up the chance of A given B with the chance of B given A.

## Links to related chapters
- [[19 Simple Notes|19 · Logic, sets and relations]]: events are sets, and the same laws apply.
- [[23 Simple Notes|23 · Lists, amortisation and hash tables]]: uses expected values to analyse collisions.
- [[45 Simple Notes|45 · Cryptography and network security]]: uses birthday attacks and random keys.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 21})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 21, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
