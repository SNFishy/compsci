---
cssclasses: ["oc-dash", "oc-site", "oc-home"]
tags: ["oc/home"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/decks", {silent: true})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/zhome")
```

## Exam countdown and weak spots
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/countdown")
```

## Everything in CompSci
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/cards", {"items": [["Chapters", "📚", "46 chapters, A-level to Year 3"], ["Trainers", "🎯", "46 trainers · 45,448 drill questions"], ["Explore", "🧭", "Sorting, logic and CPU labs"], ["Exam Prep", "📝", "116 papers, 240 mini papers"], ["Look Up", "🔎", "Formula book, tables, free books"], ["Progress", "🏆", "Level, badges, quests"]]})
```
