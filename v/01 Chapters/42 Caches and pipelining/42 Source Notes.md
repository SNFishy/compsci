---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 42
page: "source"
tags: ["oc/ch42", "oc/source"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 42"]]})
```

> [!tabs]
> **Source** [[42 Simple Notes|Simple]] [[42 Derivations|Proofs]] [[42 Flashcards|Flashcards]] [[42 Practice Questions|Questions]] [[42 Exam Paper|Paper]] [[42 Definitions|Defs]] [[42 Equations|Eqns]] [[41 Source Notes|◀ 41]] [[43 Source Notes|43 ▶]]

# 42 · Caches and pipelining

> [!lede]
> The full notes for chapter 42, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 42 · Source Notes
> Written for this site from read alongside *Dive Into Systems* (Matthews, Newhall, Webb) and *Basic Computer Architecture* (Sarangi), with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 42, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 42})
```

## Contents
[[#42.1 The memory hierarchy and locality|42.1]] · [[#42.2 Finding data: tag, index and offset|42.2]] · [[#42.3 Misses, replacement and AMAT|42.3]] · [[#42.4 Writes|42.4]] · [[#42.5 Pipelining|42.5]] · [[#42.6 Data hazards and forwarding|42.6]] · [[#42.7 Branches and going further|42.7]]

## 42.1 The memory hierarchy and locality

> [!sec]- Read 42.1
> Main memory takes roughly 100 ns to answer, while a processor core running at 4 GHz completes a cycle in 0.25 ns. Without help it would spend nearly all its time waiting. Small memories can be made fast, and large ones are slow, so machines use a **hierarchy**. These figures are typical orders of magnitude:
>
> | Level | Typical size | Typical access time |
> |---|---|---|
> | Registers | under 1 KiB | under 1 cycle |
> | L1 cache | 32 to 64 KiB | about 4 cycles |
> | L2 cache | 256 KiB to 2 MiB | about 12 to 15 cycles |
> | L3 cache | several to tens of MiB | about 40 to 70 cycles |
> | Main memory | many GiB | about 200 to 400 cycles |
>
> Each level keeps copies of recently used data from the level below. This works because real programs show **locality**. **Temporal locality** means that data used recently is likely to be used again soon, such as a loop counter. **Spatial locality** means that data near a recent access is likely to be used soon, such as the next element of an array.
>
> Caches use spatial locality by moving data in fixed-size **blocks**, also called lines, usually 64 bytes. So the order of access matters. Walking along the rows of a matrix stored by rows misses once per block. Walking down its columns may miss on every access. Both loops do the same number of additions, yet on large matrices one can be many times slower than the other.


## 42.2 Finding data: tag, index and offset

> [!sec]- Read 42.2
> A cache with **associativity** $E$ is divided into sets of $E$ lines. A block may live only in one set, but in any line of it. The address is split into three fields:
>
> - the **offset**, the lowest bits, gives the byte within the block: $b = \log_2 B$ bits;
> - the **index**, the next bits, gives the set: $s = \log_2 S$ bits, where $S = C/(B \times E)$;
> - the **tag**, all the remaining bits, is stored with the block to say which one it is.
>
> > [!example] Splitting an address
> > A 32 KiB cache is 4-way with 64-byte blocks, and addresses have 32 bits.
> > Offset: $\log_2 64 = 6$ bits.
> > Sets: $32768/(64 \times 4) = 128$, so the index has 7 bits.
> > Tag: $32 - 7 - 6 = 19$ bits.
>
> With $E = 1$ the cache is **direct mapped**: simple and quick, but two busy blocks with the same index keep evicting each other. With one set it is **fully associative**: a block may go anywhere, but every tag must be compared. Real caches sit in between.
>
> ```python
> def simulate(addresses, block, sets, ways):
>     cache = [[] for _ in range(sets)]        # each set is kept in LRU order
>     out = ""
>     for a in addresses:
>         b = a // block
>         s, tag = cache[b % sets], b // sets
>         out += "H" if tag in s else "M"
>         if tag in s:
>             s.remove(tag)
>         elif len(s) == ways:
>             s.pop(0)                         # evict the least recently used
>         s.append(tag)
>     return out
>
> trace = [0, 4, 64, 0, 64, 32]
> print(simulate(trace, 16, 4, 1))   # MHMMMM
> print(simulate(trace, 16, 2, 2))   # MHMHHM
> ```
>
> Both caches hold 64 bytes. In the first, addresses 0 and 64 fight over one line. In the second, they share a set with room for two.


## 42.3 Misses, replacement and AMAT

> [!sec]- Read 42.3
> Misses are often sorted into three kinds. A **compulsory miss** is the first ever access to a block. A **capacity miss** happens because the program's working set is larger than the cache. A **conflict miss** happens because too many blocks map to the same set, although there is room elsewhere. Larger blocks reduce compulsory misses, a larger cache reduces capacity misses, and more associativity reduces conflict misses. Each change has a cost: big blocks waste bandwidth and evict more, while big or highly associative caches are slower to search.
>
> When a set is full, something must go. **LRU** evicts the least recently used line. Exact LRU is costly for many ways, so hardware usually approximates it.
>
> The **average memory access time** is
> $$AMAT = t_{hit} + m \times t_{penalty}$$
> where $m$ is the miss rate. With several levels, the penalty of one level is the AMAT of the next.
>
> > [!example] Two levels of cache
> > L1: 4 cycles, 5% miss rate. L2: 12 cycles, 20% of its accesses miss. Memory: 200 cycles.
> > L2 AMAT: $12 + 0.2 \times 200 = 52$ cycles.
> > Overall: $4 + 0.05 \times 52 = 6.6$ cycles.
> > Without L2 it would be $4 + 0.05 \times 200 = 14$ cycles.
>
> Miss rates here are **local**: misses divided by accesses to that level. The global L2 miss rate is $0.05 \times 0.2 = 1\%$. Small changes matter. Going from a 97% to a 99% hit rate cuts the misses to a third.


## 42.4 Writes

> [!sec]- Read 42.4
> A read can simply copy data into the cache. A write leaves the cache and memory different, so a policy is needed.
>
> - **Write-through**: write to the cache and to the next level every time. The next level is always up to date, but every store uses bandwidth. A write buffer lets the processor continue while the writes drain.
> - **Write-back**: write only to the cache and set the line's **dirty bit**. The block is written to the next level only when it is evicted, so many writes to one block cost one transfer. This needs less bandwidth but more care.
>
> On a write miss there is a second choice. **Write-allocate** loads the block and then writes to it, expecting more accesses nearby. No-write-allocate sends the write straight on without loading the block. The usual pairings are write-back with write-allocate and write-through with no-write-allocate.
>
> > [!example] Counting transfers
> > A loop writes 1000 times to the same 8-byte variable, starting with an empty cache.
> > Write-through: 1000 writes go to the next level.
> > Write-back with write-allocate: 1 block is read in on the first miss, and 1 block is written back when it is evicted.
>
> Write-back makes life harder in other places. Before a device reads memory directly, dirty data may have to be flushed or snooped. In a multicore chip, one core may hold the only current copy of a block, so caches must follow a **coherence** protocol, which is the subject of the next chapter.


## 42.5 Pipelining

> [!sec]- Read 42.5
> A pipeline splits the work on each instruction into stages, like an assembly line. The classic five are:
>
> | Stage | Work |
> |---|---|
> | IF | Fetch the instruction |
> | ID | Decode it and read registers |
> | EX | Do the arithmetic or work out an address |
> | MEM | Read or write data memory |
> | WB | Write the result to a register |
>
> Pipelining does not make one instruction faster. It raises **throughput**. With $k$ stages and $n$ instructions the pipeline needs $k + (n-1)$ cycles if nothing goes wrong: $k$ for the first and one more for each of the others.
>
> > [!example] Ideal speedup
> > The stages take 200, 150, 200, 250 and 100 ps, and each pipeline register adds 20 ps.
> > Without a pipeline, one instruction takes $200+150+200+250+100 = 900$ ps.
> > The pipelined clock must fit the slowest stage: $250 + 20 = 270$ ps.
> > For a long program the speedup approaches $900/270 = 3.33$, not 5.
>
> Two things keep the speedup below the number of stages: unequal stages, and the overhead of the registers between them. A third is hazards. Performance is summed up by the **CPI**, the average number of cycles per instruction:
> $$\text{time} = \text{instructions} \times CPI \times \text{cycle time}, \qquad CPI = 1 + \text{stall cycles per instruction}$$
>
> Splitting the work into more stages shortens the cycle, but each hazard then wastes more cycles, so very deep pipelines stop paying off.


## 42.6 Data hazards and forwarding

> [!sec]- Read 42.6
> A **hazard** is a situation that would give a wrong result, or needs a resource that is busy, if the next instruction simply carried on.
>
> - **Structural hazard**: two instructions need the same hardware at once. Separate L1 caches for instructions and data avoid the most common case.
> - **Data hazard**: an instruction needs a result that has not been written yet.
> - **Control hazard**: the next instruction to fetch is not known because of a branch.
>
> Consider `add r1, r2, r3` followed by `sub r4, r1, r5`. The `sub` reads its registers in ID while the `add` is still in EX. One answer is to **stall**, letting bubbles through until the value is written. If registers are written in the first half of a cycle and read in the second half, this costs two cycles.
>
> **Forwarding** (bypassing) is better. The result of `add` exists at the end of its EX stage, so extra wires send it straight to the input of EX for the next instruction. No stall is needed. One case remains: a load gets its value only at the end of MEM, too late for an instruction directly behind it. This **load-use hazard** costs one stall even with forwarding.
>
> ```python
> def stalls(prog, forwarding=True):
>     """prog: (op, destination, sources). Five stages, at most one instruction issued per cycle."""
>     ready, cycle, total = {}, 0, 0
>     for op, dst, src in prog:
>         start = max([cycle] + [ready.get(r, 0) for r in src])
>         total += start - cycle
>         gap = (2 if op == "load" else 1) if forwarding else 3
>         ready[dst] = start + gap
>         cycle = start + 1
>     return total
>
> prog = [("load", "r1", ["r9"]), ("add", "r2", ["r1", "r3"]), ("sub", "r4", ["r2", "r5"])]
> print(stalls(prog), stalls(prog, forwarding=False))   # 1 4
> ```
>
> Compilers help by moving an unrelated instruction into the gap after a load.


## 42.7 Branches and going further

> [!sec]- Read 42.7
> If a branch is settled in EX, the two instructions fetched after it may be wrong and must be thrown away. With 20% branches and a cost of 2 cycles each time, the CPI rises from 1 to 1.4. In deep modern pipelines a wrong path costs around 10 to 20 cycles, so processors **predict** and carry on speculatively. If the guess was wrong, the speculative work is discarded.
>
> - **Static prediction** uses a fixed rule, for example that backward branches (loops) are taken.
> - A **1-bit predictor** repeats the last outcome. For a loop it is wrong twice: at the exit, and again on the next entry.
> - A **2-bit counter** has four states from strongly not taken to strongly taken. It must be wrong twice in a row before a strong prediction changes, so an ordinary loop costs only one wrong guess, at the exit.
> - Modern predictors use the recent history of many branches and are commonly right well over 90% of the time.
>
> $$CPI = 1 + f_{branch} \times m_{predict} \times \text{penalty}$$
>
> > [!example] The value of better prediction
> > 20% of instructions are branches, and the penalty is 15 cycles.
> > With 90% accuracy: $CPI = 1 + 0.2 \times 0.1 \times 15 = 1.3$.
> > With 98% accuracy: $CPI = 1 + 0.2 \times 0.02 \times 15 = 1.06$.
>
> **Superscalar** processors start several instructions per cycle, and **out-of-order** execution runs any instruction whose inputs are ready while committing results in program order. Speculation has a security cost. Discarded work still leaves traces in the cache, and attacks of the Spectre family showed that these traces can reveal data.

## Key Terms

[[42 Definitions#Temporal locality|temporal locality]], [[42 Definitions#Spatial locality|spatial locality]], [[42 Definitions#Cache block|cache block]], [[42 Definitions#Tag|tag]], [[42 Definitions#Associativity|associativity]], [[42 Definitions#Conflict miss|conflict miss]], [[42 Definitions#AMAT|AMAT]], [[42 Definitions#Write-back|write-back]], [[42 Definitions#Write-through|write-through]], [[42 Definitions#Dirty bit|dirty bit]], [[42 Definitions#Data hazard|data hazard]], [[42 Definitions#Forwarding|forwarding]], [[42 Definitions#Load-use hazard|load-use hazard]], [[42 Definitions#Branch prediction|branch prediction]], [[42 Definitions#CPI|CPI]]

## Summary

Processors are fast because they keep nearby data close at hand and work on several instructions at once.

---
Worked problems are in [[42 Practice Questions]] and the chapter paper is [[42 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 42})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 42, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
