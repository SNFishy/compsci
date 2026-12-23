---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 10
page: "questions"
tags: ["oc/ch10", "oc/questions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 10"]]})
```

> [!tabs]
> [[10 Source Notes|Source]] [[10 Simple Notes|Simple]] [[10 Derivations|Proofs]] [[10 Flashcards|Flashcards]] **Questions** [[10 Exam Paper|Paper]] [[10 Definitions|Defs]] [[10 Equations|Eqns]] [[09 Practice Questions|◀ 9]] [[11 Practice Questions|11 ▶]]

# 10 · Practice Questions

> [!lede]
> 30 questions for chapter 10

> [!about]- How this page works
> 16 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 10})
```

> [!list]- Show all 30 questions as one long list (for searching or printing)
> ### Question 10-1
> Describe how the PC, MAR, MDR and CIR are used in the fetch stage. [4]
>
> > [!mine]- Mark scheme
> > - The address in the PC is copied to the MAR ✓
> > - The instruction at that address is read into the MDR ✓
> > - The PC is incremented ✓
> > - The instruction is copied from the MDR to the CIR ✓
>
>
> ### Question 10-2
> Compare the von Neumann and Harvard architectures. [3]
>
> > [!mine]- Mark scheme
> > - Von Neumann uses one memory for instructions and data while Harvard uses separate memories ✓
> > - Harvard can fetch an instruction and data at the same time, but von Neumann cannot because the bus is shared ✓
> > - Von Neumann is simpler and cheaper and is used in general-purpose computers, while Harvard is common in embedded systems ✓
>
>
> ### Question 10-3
> Explain how pipelining improves performance and why a branch can reduce the benefit. [4]
>
> > [!mine]- Mark scheme
> > - The stages of different instructions are overlapped ✓
> > - so an instruction can finish on every cycle once the pipeline is full ✓
> > - When a branch is taken, the instructions already fetched are not the ones needed ✓
> > - so the pipeline is flushed and time is lost ✓
>
>
> ### Question 10-4
> State what is meant by immediate addressing and by direct addressing. [2]
>
> > [!mine]- Mark scheme
> > - In immediate addressing the operand is the value to be used ✓
> > - In direct addressing the operand is the address of the value ✓
>
>
> ### Question 10-5
> Why is the address bus one-way? [2]
>
> > [!mine]- Model answer
> > Only the processor chooses which location to use, so addresses always travel from the processor to memory.
>
>
> ### Question 10-6
> Why does a branch reduce the benefit of pipelining? [2]
>
> > [!mine]- Model answer
> > The instructions already fetched after the branch may be the wrong ones, and have to be thrown away and replaced.
>
>
> ### Question 10-7
> Why does adding cache improve performance? [2]
>
> > [!mine]- Model answer
> > Recently used data and instructions can be read from fast memory near the processor rather than from slower main memory.
>
>
> ### Question 10-8
> Why does doubling the number of cores not always halve the running time? [2]
>
> > [!mine]- Model answer
> > Some parts of a program must run in sequence, and the cores need time to share work and data.
>
>
> ### Question 10-9
> Why can indirect addressing reach more memory than direct addressing? [2]
>
> > [!mine]- Model answer
> > The operand is short, but the location it points to can hold a full-length address.
>
>
> ### Question 10-10
> True or false? The MDR can hold either an instruction or data. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Everything read from memory passes through it.
>
>
> ### Question 10-11
> True or false? The accumulator holds the address of the next instruction. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** That is the program counter. The accumulator holds the latest result.
>
>
> ### Question 10-12
> True or false? One line of assembly language usually becomes one machine code instruction. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** This is the main difference from a high-level language.
>
>
> ### Question 10-13
> True or false? Pipelining makes each single instruction finish in fewer cycles. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Each still passes through all the stages; more instructions finish per second overall.
>
>
> ### Question 10-14
> True or false? In immediate addressing the operand is the data itself. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** No memory access is needed to get the value.
>
>
> ### Question 10-15
> True or false? `BRP` branches when the accumulator is 0. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** It branches when the accumulator is zero or positive.
>
>
> ### Question 10-16
> True or false? A processor with a higher clock speed is always faster. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Cores, cache, and the work done per cycle also matter.
>
>
> ### Question 10-17
> This program uses the Little Man Computer instructions.
> ```text
>        LDA  x
>        SUB  y
>        STA  z
>        SUB  y
>        ADD  y
>        OUT
>        HLT
> x      DAT  56
> y      DAT  6
> z      DAT  18
> ```
>
> What number is output? [3]
>
> > [!mine]- Worked answer
> > LDA x loads 56.
> > SUB y gives 50.
> > STA z changes z to 50.
> > SUB y gives 44.
> > ADD y gives 50.
> > The output is 50.
> > **Answer: $50$**
>
>
> ### Question 10-18
> This program uses the Little Man Computer instructions.
> ```text
> loop   LDA  n
>        BRZ  end
>        SUB  one
>        STA  n
>        LDA  t
>        ADD  a
>        STA  t
>        BRA  loop
> end    LDA  t
>        OUT
>        HLT
> n      DAT  6
> a      DAT  14
> t      DAT  4
> one    DAT  1
> ```
>
> What number is output? [3]
>
> > [!mine]- Worked answer
> > The loop runs until n reaches 0, which is 6 times.
> > Each pass adds 14 to t.
> > $4 + 6 \times 14 = 88$, so the output is 88.
> > **Answer: $88$**
>
>
> ### Question 10-19
> This program uses the Little Man Computer instructions. BRP branches when the accumulator is zero or positive.
> ```text
>        INP
> top    SUB  d
>        BRP  show
>        HLT
> show   OUT
>        BRA  top
> d      DAT  4
> ```
>
> The input is 13. List the numbers output, in order, separated by commas. [3]
>
> > [!mine]- Worked answer
> > Each pass takes 4 from the accumulator.
> > The values are 9, 5, 1 and then -3, which is negative, so the program halts.
> > The output is 9, 5, 1.
> > **Answer: $\texttt{9,\ 5,\ 1}$**
>
>
> ### Question 10-20
> In this program # marks an immediate value, and BNE branches if the values compared are not equal. The first register named in ADD, SUB and LSL receives the result.
> ```text
>         MOV R0, #3
>         MOV R1, #7
>         MOV R2, #4
> loop:   ADD R0, R0, R1
>         SUB R2, R2, #1
>         CMP R2, #0
>         BNE loop
>         HALT
> ```
>
> What value is in R0 at the end? [3]
>
> > [!mine]- Worked answer
> > The loop runs 4 times, until R2 is 0.
> > Each pass adds R1 = 7 to R0.
> > R0 ends as 31.
> > **Answer: $31$**
>
>
> ### Question 10-21
> In memory, location 33 holds 49, location 36 holds 69, location 49 holds 12, location 64 holds 7. The index register holds 3. A load instruction has the operand 33. What value is loaded with indexed addressing? [2]
>
> > [!mine]- Worked answer
> > The address is $33 + 3 = 36$.
> > Location 36 holds 69.
> > **Answer: $69$**
>
>
> ### Question 10-22
> A data bus is 32 bits wide. How many transfers are needed to move 96 bytes? [2]
>
> > [!mine]- Worked answer
> > Each transfer moves $32 \div 8 = 4$ bytes.
> > $96 \div 4$, rounded up if needed, is 24 transfers.
> > **Answer: $24$**
>
>
> ### Question 10-23
> 123 instructions each need 6 stages of one clock cycle. How many cycles are saved by using a 6-stage pipeline with no stalls? [3]
>
> > [!mine]- Worked answer
> > Without a pipeline: $123 \times 6 = 738$ cycles.
> > With a pipeline: $6 + 122 = 128$ cycles.
> > $738 - 128 = 610$ cycles saved.
> > **Answer: $610$**
>
>
> ### Question 10-24
> A program executes 5 billion instructions (5 × 10⁹) at an average of 4 clock cycles each on a 1 GHz processor. How long does it take in seconds? [2]
>
> > [!mine]- Worked answer
> > Cycles needed: $5 \times 4 = 20$ billion.
> > The clock gives 1 billion cycles each second.
> > $20 \div 1 = 20$ seconds.
> > **Answer: $20$**
>
>
> ### Question 10-25
> This program uses the Little Man Computer instructions.
> ```text
>        LDA  x
>        SUB  z
>        STA  z
>        ADD  x
>        ADD  y
>        OUT
>        HLT
> x      DAT  47
> y      DAT  8
> z      DAT  17
> ```
>
> What number is output? [3]
>
> > [!mine]- Worked answer
> > LDA x loads 47.
> > SUB z gives 30.
> > STA z changes z to 30.
> > ADD x gives 77.
> > ADD y gives 85.
> > The output is 85.
> > **Answer: $85$**
>
>
> ### Question 10-26
> This program uses the Little Man Computer instructions.
> ```text
> loop   LDA  n
>        BRZ  end
>        SUB  one
>        STA  n
>        LDA  t
>        SUB  a
>        STA  t
>        BRA  loop
> end    LDA  t
>        OUT
>        HLT
> n      DAT  7
> a      DAT  12
> t      DAT  97
> one    DAT  1
> ```
>
> What number is output? [3]
>
> > [!mine]- Worked answer
> > The loop runs until n reaches 0, which is 7 times.
> > Each pass takes 12 from t.
> > $97 - 7 \times 12 = 13$, so the output is 13.
> > **Answer: $13$**
>
>
> ### Question 10-27
> This program uses the Little Man Computer instructions. BRP branches when the accumulator is zero or positive.
> ```text
>        INP
> top    SUB  d
>        BRP  show
>        HLT
> show   OUT
>        BRA  top
> d      DAT  4
> ```
>
> The input is 8. List the numbers output, in order, separated by commas. [3]
>
> > [!mine]- Worked answer
> > Each pass takes 4 from the accumulator.
> > The values are 4, 0 and then -4, which is negative, so the program halts.
> > The output is 4, 0.
> > **Answer: $\texttt{4,\ 0}$**
>
>
> ### Question 10-28
> In this program # marks an immediate value, and BNE branches if the values compared are not equal. The first register named in ADD, SUB and LSL receives the result.
> ```text
>         MOV R0, #12
>         MOV R1, #9
>         MOV R2, #2
> loop:   LSL R0, R0, #1
>         SUB R2, R2, #1
>         CMP R2, #0
>         BNE loop
>         HALT
> ```
>
> What value is in R0 at the end? [3]
>
> > [!mine]- Worked answer
> > The loop runs 2 times, until R2 is 0.
> > Each pass doubles R0 with a left shift.
> > R0 ends as 48.
> > **Answer: $48$**
>
>
> ### Question 10-29
> In memory, location 38 holds 13, location 50 holds 38, location 52 holds 86, location 58 holds 32. The index register holds 2. A load instruction has the operand 50. What value is loaded with indirect addressing? [2]
>
> > [!mine]- Worked answer
> > Location 50 holds 38, which is the address of the data.
> > Location 38 holds 13.
> > **Answer: $13$**
>
>
> ### Question 10-30
> A processor has 23 address lines. How many different memory locations can it address? [1]
>
> > [!mine]- Worked answer
> > Each line carries one bit of the address.
> > $2^{23} = 8388608$ locations.
> > **Answer: $8{,}388{,}608$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
