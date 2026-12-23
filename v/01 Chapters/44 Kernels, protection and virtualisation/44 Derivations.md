---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 44
page: "derivations"
tags: ["oc/ch44", "oc/derivations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 44"]]})
```

> [!tabs]
> [[44 Source Notes|Source]] [[44 Simple Notes|Simple]] **Proofs** [[44 Flashcards|Flashcards]] [[44 Practice Questions|Questions]] [[44 Exam Paper|Paper]] [[44 Definitions|Defs]] [[44 Equations|Eqns]] [[43 Derivations|◀ 43]] [[45 Derivations|45 ▶]]

# 44 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 44, step by step. Practise putting the steps in order in [[Build the Proof]].

## The cost of a nested page walk

> [!given] Start
> the guest page table has $g$ levels, the host page table has $h$ levels, and the TLB has missed.

1. The guest's page table pointer and each guest table entry hold guest physical addresses.
2. Before the hardware can read a guest table entry, it must translate its address with a host walk of $h$ references.
3. Reading the entry itself is 1 more reference, so each guest level costs $h + 1$.
4. The $g$ levels cost $g(h+1)$.
5. The result is a guest physical address for the data, which needs a last host walk of $h$ references.
6. The total is $g(h+1) + h = (g+1)(h+1) - 1$.

> [!result] Result
> $R = (g+1)(h+1) - 1$, which is 24 when $g = h = 4$

## Trap and emulate for one privileged instruction

> [!given] Start
> a guest kernel, running with reduced privilege, tries to turn off interrupts.

1. The instruction is privileged, so the processor traps to the hypervisor.
2. The hypervisor sees that the trap came from the guest's kernel, not from a guest program.
3. It does not turn off the real interrupts, since other guests depend on them.
4. It sets the guest's virtual interrupt flag to off and holds back virtual interrupts for that guest.
5. It moves the guest's program counter past the instruction and resumes the guest.

> [!result] Result
> the guest sees the effect it expects, and the hypervisor keeps control of the machine

## No information flows down under Bell-LaPadula

> [!given] Start
> subjects and objects have levels, with no read up and no write down.

1. Suppose that information in object $A$ reaches object $B$ through subject $S$.
2. $S$ must have read $A$, so level($A$) $\le$ level($S$).
3. $S$ must have written $B$, so level($S$) $\le$ level($B$).
4. Together, level($A$) $\le$ level($B$).
5. By induction, the same holds along any chain of subjects and objects.

> [!result] Result
> information can move only to the same level or a higher one, assuming levels do not change

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
