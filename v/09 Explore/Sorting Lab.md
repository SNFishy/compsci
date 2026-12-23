---
cssclasses: ["oc-wide", "oc-tool", "oc-explore", "oc-site"]
tags: ["oc/explore"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] **[[Explore|Labs]]** [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Explore", "Labs"], [null, "Sorting Lab"]]})
```

> [!subnav]
> [[Explore|Overview]] **Sorting** [[Logic Lab|Logic gates]] [[CPU Lab|CPU]] [[Chapter Mind Maps|Mind Maps]] [[Course Map|Course Map]] [[Study Ambience|Ambience]]

# Sorting Lab

> [!lede]
> Watch six sorting algorithms move real data, one comparison at a time, with the Python line that is running.

> [!about]- How this page works
> Press **Play**, or use the arrow keys to step. Colours: amber bars are being compared, red bars are moving, green bars are in their final place. **Race** runs every algorithm on the same data and counts the work, so you can see why O(n log n) wins. Type your own list to check homework or an exam trace. Goes with [[13 Source Notes|chapter 13]] and [[25 Source Notes|chapter 25]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/sortlab")
```

> [!pagefoot]
> [[Explore|← Back to Labs]] [[00 Home|⌂ Home]]
