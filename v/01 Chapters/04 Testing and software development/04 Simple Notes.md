---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 4
page: "simple"
tags: ["oc/ch04", "oc/simple"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 4"]]})
```

> [!tabs]
> [[04 Source Notes|Source]] **Simple** [[04 Derivations|Proofs]] [[04 Flashcards|Flashcards]] [[04 Practice Questions|Questions]] [[04 Exam Paper|Paper]] [[04 Definitions|Defs]] [[04 Equations|Eqns]] [[03 Simple Notes|◀ 3]] [[05 Simple Notes|5 ▶]]

# 4 · Testing and software development (simple)

> [!lede]
> Chapter 4 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 4, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 4})
```

> [!oneline] In one sentence
> Work out exactly what is needed, plan it, build it, then try hard to break it before anyone else does.

Building software is like building a house. You ask the owners what they want (analysis), draw plans (design), put it up (implementation), inspect it (testing) and check that the owners are happy (evaluation). Finding out that the kitchen is in the wrong place is cheap on paper and very expensive once the walls are up.

Testing is like checking a height limit for a fairground ride set at 120 cm. Someone who is 150 cm tells you little. The useful people are those who are 119, 120 and 121 cm, because that is where a mistake in the rule would show.

## Understanding the problem (4.1)
- [[04 Definitions#Abstraction|Abstraction]]: leave out what does not matter.
- [[04 Definitions#Decomposition|Decomposition]]: split it into smaller jobs.
- Know your inputs, outputs and preconditions first.

## Ways to run a project (4.2 and 4.3)
- [[04 Definitions#Waterfall model|Waterfall]]: one stage after another, best when needs are fixed.
- [[04 Definitions#Agile method|Agile]]: small working versions, best when needs change.
- Spiral: built around managing risk.
- RAD: keep improving a prototype with the user.

## Errors (4.4)
- [[04 Definitions#Syntax error|Syntax error]]: breaks the language rules, so it will not run.
- [[04 Definitions#Runtime error|Runtime error]]: crashes part way through.
- [[04 Definitions#Logic error|Logic error]]: runs but gives the wrong answer.

## Testing (4.5 to 4.7)
- Use normal, boundary and erroneous data.
- Black box looks only at inputs and outputs; white box looks at the code.
- Alpha is in-house; beta is with real users.
- A [[04 Definitions#Trace table|trace table]] follows the variables by hand.

## Common mistakes
- Giving test data without the expected result.
- Calling a wrong answer a runtime error; if the program did not crash it is a logic error.
- Saying that testing proves a program is correct.

## Links to related chapters
- [[01 Simple Notes|1 · Programming fundamentals]]: validation and exception handling.
- [[11 Simple Notes|11 · Operating systems and translators]]: which translator reports which errors.
- [[20 Simple Notes|20 · Proof and induction for algorithms]]: how to prove an algorithm correct, which testing cannot do.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 4})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 4, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
