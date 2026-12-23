---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 32
page: "simple"
tags: ["oc/ch32", "oc/simple"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 32"]]})
```

> [!tabs]
> [[32 Source Notes|Source]] **Simple** [[32 Derivations|Proofs]] [[32 Flashcards|Flashcards]] [[32 Practice Questions|Questions]] [[32 Exam Paper|Paper]] [[32 Definitions|Defs]] [[32 Equations|Eqns]] [[31 Simple Notes|◀ 31]] [[33 Simple Notes|33 ▶]]

# 32 · Processes and system calls (simple)

> [!lede]
> Chapter 32 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 32, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 32})
```

> [!oneline] In one sentence
> A process is a running program in its own sealed room, and it must ask the kernel, through system calls, for anything outside that room.

Think of a hotel. Each guest (process) has a private room (address space) and cannot walk into another guest's room. To get food, a guest cannot enter the kitchen. They ring reception, ask for something on the menu, and the staff do the work. The menu is the list of system calls, and the staff are the kernel.

On Unix, new processes are made by copying. The parent makes a twin of itself with fork, and the twin then becomes a different program with exec.

## Processes (32.1)
- A program is a file, and a [[32 Definitions#Process|process]] is that program in action.
- The kernel keeps a record of each one in a [[32 Definitions#Process control block|process control block]].

## Asking the kernel (32.2)
- Programs run in [[32 Definitions#User mode|user mode]], where dangerous instructions are blocked.
- A [[32 Definitions#System call|system call]] enters the kernel through one guarded door.

## Making new processes (32.3-32.4)
- `fork` returns twice: the child's PID in the parent and 0 in the child.
- `exec` swaps in a new program and does not return if it works.
- `wait` lets the parent collect the child's exit code.

## Switching and signals (32.5-32.6)
- A process is ready, running or blocked for most of its life.
- A [[32 Definitions#Context switch|context switch]] saves one process and loads another.
- A [[32 Definitions#Signal|signal]] is a small message such as "please stop".

## Common mistakes
- Thinking that parent and child share variables after a fork. Each has its own copy.
- Expecting the child, or the parent, always to run first.
- Moving a blocked process straight to running. It must become ready first.

## Links to related chapters
- [[11 Simple Notes|11 · Operating systems and translators]]: what an operating system is for.
- [[33 Simple Notes|33 · CPU scheduling]]: how the kernel chooses the next process.
- [[34 Simple Notes|34 · Virtual memory]]: how each process gets its own address space.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 32})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 32, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
