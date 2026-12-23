---
cssclasses: ["oc-wide", "oc-tool", "oc-explore", "oc-site"]
tags: ["oc/explore"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] **[[Explore|Labs]]** [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Explore", "Labs"], [null, "Logic Lab"]]})
```

> [!subnav]
> [[Explore|Overview]] [[Sorting Lab|Sorting]] **Logic gates** [[CPU Lab|CPU]] [[Chapter Mind Maps|Mind Maps]] [[Course Map|Course Map]] [[Study Ambience|Ambience]]

# Logic Lab

> [!lede]
> Build logic circuits that really work: drag gates, join them with wires and flip the switches.

> [!about]- How this page works
> Tap a gate in the tray to add it, then drag it into place. To wire, tap an output dot (right side) and then an input dot (left side). Tap a switch to flip it; tap a wire to remove it. The truth table and Boolean expression update as you build. **Builds** gives you ten target truth tables to match. Feedback loops work too: load the SR latch to see a circuit remember. Goes with [[08 Source Notes|chapter 8]], [[09 Source Notes|chapter 9]] and [[27 Source Notes|chapter 27]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/gatelab")
```

> [!pagefoot]
> [[Explore|← Back to Labs]] [[00 Home|⌂ Home]]
