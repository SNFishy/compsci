---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 44
page: "simple"
tags: ["oc/ch44", "oc/simple"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 44"]]})
```

> [!tabs]
> [[44 Source Notes|Source]] **Simple** [[44 Derivations|Proofs]] [[44 Flashcards|Flashcards]] [[44 Practice Questions|Questions]] [[44 Exam Paper|Paper]] [[44 Definitions|Defs]] [[44 Equations|Eqns]] [[43 Simple Notes|◀ 43]] [[45 Simple Notes|45 ▶]]

# 44 · Kernels, protection and virtualisation (simple)

> [!lede]
> Chapter 44 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 44, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 44})
```

> [!oneline] In one sentence
> The kernel is the only one with the master keys, and everyone else must ask at the desk.

Think of a hotel. Guests can do as they like in their own rooms, but only the staff can open other rooms or switch off the power. To get something done, a guest rings the front desk. The desk checks the request before acting. The guest is a program in user mode, the desk is the system call interface, and the staff are the kernel.

A virtual machine is like building a complete separate house in the garden: private and sturdy, but costly. A container is a rented room in the same building. It is quick and cheap, but everyone relies on the same walls.

## Two modes (44.1)
- User programs cannot touch the hardware directly.
- A [[44 Definitions#System call|system call]] asks the kernel to do something.
- A timer makes sure that the kernel always gets control back.

## Big kernels and small kernels (44.2)
- A [[44 Definitions#Monolithic kernel|monolithic kernel]] keeps everything inside. It is fast, but one bug can bring it all down.
- A [[44 Definitions#Microkernel|microkernel]] keeps only the essentials. It is safer, with more messages.

## Who may do what (44.3, 44.4)
- An access control list belongs to the object. A [[44 Definitions#Capability|capability]] belongs to the user.
- Unix gives read, write and execute rights to the owner, the group and others.
- Give each program the fewest rights that it can work with.

## Machines inside machines (44.5 to 44.7)
- A [[44 Definitions#Hypervisor|hypervisor]] runs several guest systems on one computer.
- Memory addresses are translated twice.
- A [[44 Definitions#Container|container]] shares the host's kernel, so it is lighter but less isolated.

## Common mistakes
- Saying that a system call is just a function call. It changes the processor's mode.
- Calling a container a lightweight virtual machine. It has no kernel of its own.
- Checking the group bits for a user who is the owner.

## Links to related chapters
- [[32 Simple Notes|32 · Processes and system calls]]: what happens on a trap.
- [[34 Simple Notes|34 · Virtual memory]]: the page tables that are nested here.
- [[45 Simple Notes|45 · Cryptography and network security]]: protecting data once it leaves the machine.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 44})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 44, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
