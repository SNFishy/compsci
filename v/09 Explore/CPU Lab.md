---
cssclasses: ["oc-wide", "oc-tool", "oc-explore", "oc-site"]
tags: ["oc/explore"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] **[[Explore|Labs]]** [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Explore", "Labs"], [null, "CPU Lab"]]})
```

> [!subnav]
> [[Explore|Overview]] [[Sorting Lab|Sorting]] [[Logic Lab|Logic gates]] **CPU** [[Chapter Mind Maps|Mind Maps]] [[Course Map|Course Map]] [[Study Ambience|Ambience]]

# CPU Lab

> [!lede]
> A small processor you can program: write assembly, then watch each instruction being fetched, decoded and executed.

> [!about]- How this page works
> The instruction set is the Little Man Computer style used at A-level. Pick an example or write your own, press **Assemble**, then **Step** through each stage or **Run**. `BRZ` branches when the accumulator is 0; `BRP` branches when it is 0 or more. Values can be from −999 to 999. Goes with [[10 Source Notes|chapter 10]] and [[28 Source Notes|chapter 28]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/cpulab")
```

> [!pagefoot]
> [[Explore|← Back to Labs]] [[00 Home|⌂ Home]]
