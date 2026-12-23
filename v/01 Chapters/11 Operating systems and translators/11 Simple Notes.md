---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 11
page: "simple"
tags: ["oc/ch11", "oc/simple"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 11"]]})
```

> [!tabs]
> [[11 Source Notes|Source]] **Simple** [[11 Derivations|Proofs]] [[11 Flashcards|Flashcards]] [[11 Practice Questions|Questions]] [[11 Exam Paper|Paper]] [[11 Definitions|Defs]] [[11 Equations|Eqns]] [[10 Simple Notes|◀ 10]] [[12 Simple Notes|12 ▶]]

# 11 · Operating systems and translators (simple)

> [!lede]
> Chapter 11 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 11, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 11})
```

> [!oneline] In one sentence
> The operating system is the manager that shares out the computer, and a translator is the interpreter who turns your language into the machine's.

An operating system is like a hotel manager. Guests (programs) ask for rooms, food and the lift. They never see the boiler or the accounts. The manager decides who gets which room, stops guests from entering each other's rooms, and makes sure that nobody hogs the lift.

For translators, picture a speech in a foreign language. A compiler is a translator who takes the whole script away, brings back a finished translation, and then you can read it as often as you like at full speed. An interpreter stands beside the speaker and translates each sentence as it comes: you can start at once, but it is slower and they must be there every time.

## The operating system (11.1)
- It manages the processor, memory, files, devices and users.
- [[11 Definitions#Device driver|Device drivers]] tell it how to use each device.
- It hides the messy hardware from programs.

## Memory (11.2)
- [[11 Definitions#Paging|Paging]] uses equal blocks; [[11 Definitions#Segmentation|segmentation]] uses blocks that match the program.
- [[11 Definitions#Virtual memory|Virtual memory]] uses disk space when RAM is full, but it is slow.

## Interrupts and scheduling (11.3 and 11.4)
- An [[11 Definitions#Interrupt|interrupt]] says "please deal with me"; the current work is saved on a stack.
- Round robin gives everyone a short turn.
- Shortest job first gives the lowest mean time but can leave long jobs waiting.

## Translators (11.5 and 11.6)
- [[11 Definitions#Compiler|Compiler]]: all at once, fast to run.
- [[11 Definitions#Interpreter|Interpreter]]: a statement at a time, good for testing.
- Stages: lexical analysis, syntax analysis, code generation, optimisation.

## Common mistakes
- Saying that virtual memory makes a computer faster. It lets more fit, but it is slower than RAM.
- Mixing up paging (equal sizes) and segmentation (different sizes).
- Saying that a compiler runs the program. It only translates it.

## Links to related chapters
- [[10 Simple Notes|10 · The CPU and assembly language]]: the cycle that an interrupt breaks into.
- [[32 Simple Notes|32 · Processes and system calls]]: how programs ask the operating system for help.
- [[33 Simple Notes|33 · CPU scheduling]]: scheduling algorithms in depth.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 11})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 11, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
