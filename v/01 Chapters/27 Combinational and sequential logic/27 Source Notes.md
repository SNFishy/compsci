---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 27
page: "source"
tags: ["oc/ch27", "oc/source"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 27"]]})
```

> [!tabs]
> **Source** [[27 Simple Notes|Simple]] [[27 Derivations|Proofs]] [[27 Flashcards|Flashcards]] [[27 Practice Questions|Questions]] [[27 Exam Paper|Paper]] [[27 Definitions|Defs]] [[27 Equations|Eqns]] [[26 Source Notes|◀ 26]] [[28 Source Notes|28 ▶]]

# 27 · Combinational and sequential logic

> [!lede]
> The full notes for chapter 27, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 27 · Source Notes
> Written for this site from read alongside *Basic Computer Architecture* (Sarangi) and *Dive Into Systems* (Matthews, Newhall, Webb), with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 27, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 27})
```

## Contents
[[#27.1 Multiplexers and decoders|27.1]] · [[#27.2 Adders|27.2]] · [[#27.3 Propagation delay|27.3]] · [[#27.4 Latches|27.4]] · [[#27.5 Flip-flops, registers and counters|27.5]] · [[#27.6 Timing a synchronous circuit|27.6]]

## 27.1 Multiplexers and decoders

> [!sec]- Read 27.1
> A **combinational circuit** has outputs that depend only on its present inputs. It has no memory and no feedback loops, so a truth table describes it completely. Two blocks appear in almost every processor.
>
> A **multiplexer** (or mux) selects one of several data inputs. With $n$ select lines it chooses between $2^n$ inputs. A 2-to-1 multiplexer has the equation $Y = \overline{S}\cdot D_0 + S\cdot D_1$. Larger ones can be built as a tree: a 4-to-1 multiplexer needs three 2-to-1 multiplexers.
>
> A **decoder** takes an $n$-bit number and turns on exactly one of its $2^n$ outputs. Each output is a single AND gate that recognises one input pattern, which is a minterm. Memory chips use decoders to turn an address into the one row that must be selected. An encoder does the opposite job.
>
> A multiplexer can implement any Boolean function: connect the variables to the select lines and wire the truth-table column to the data inputs. This is how the **lookup tables** inside an FPGA work.
>
> ```python
> def mux2(s, d0, d1): return (d0 & (1 - s)) | (d1 & s)
>
> def mux4(s1, s0, d):                      # three 2-to-1 muxes
>     return mux2(s1, mux2(s0, d[0], d[1]), mux2(s0, d[2], d[3]))
>
> def decoder(bits):                        # most significant bit first
>     n = int("".join(map(str, bits)), 2)
>     return [int(i == n) for i in range(2 ** len(bits))]
>
> xor_table = [0, 1, 1, 0]
> print([mux4(a, b, xor_table) for a in (0, 1) for b in (0, 1)])   # [0, 1, 1, 0]
> print(decoder([1, 0]))                                           # [0, 0, 1, 0]
> ```


## 27.2 Adders

> [!sec]- Read 27.2
> A **half adder** adds two bits: the sum is $A\oplus B$ and the carry is $A\cdot B$. A **full adder** also takes a carry in from the column to the right:
> $$S = A\oplus B\oplus C_{in}, \qquad C_{out} = A\cdot B + C_{in}\cdot(A\oplus B).$$
>
> Connecting $n$ full adders in a row, with each carry out feeding the next carry in, gives a **ripple-carry adder**. It works exactly like column addition on paper.
>
> The same hardware also subtracts. In two's complement $A-B = A + \overline{B} + 1$. Put an XOR gate on each bit of $B$ with a control line $Sub$ as its other input, and also connect $Sub$ to the first carry in. When $Sub=0$ the circuit adds. When $Sub=1$ every bit of $B$ is inverted and the extra 1 is added.
>
> ```python
> def full_adder(a, b, c):
>     p = a ^ b
>     return p ^ c, (a & b) | (c & p)
>
> def add_sub(a, b, sub, n=4):
>     out, c = 0, sub
>     for i in range(n):
>         prev = c
>         s, c = full_adder(a >> i & 1, (b >> i & 1) ^ sub, c)
>         out |= s << i
>     return format(out, f"0{n}b"), c, prev ^ c      # result, carry out, overflow
>
> print(add_sub(0b0101, 0b0011, 0))    # 5 + 3
> print(add_sub(0b0101, 0b0011, 1))    # 5 - 3
> # ('1000', 0, 1)
> # ('0010', 1, 0)
> ```
>
> The first result, 1000, is correct for unsigned numbers (8) but wrong for signed ones ($-8$). **Signed overflow** happens when the carry into the top bit differs from the carry out of it, so one XOR gate detects it.
>
> > [!example] Building an 8-bit adder from smaller parts
> > An 8-bit ripple-carry adder uses 8 full adders.
> > A full adder is two half adders and an OR gate, so it has 2 XOR, 2 AND and 1 OR gates, which is 5 gates.
> > The whole adder has $8 \times 5 = 40$ gates.
> > To make it subtract as well, add 8 XOR gates, giving 48.


## 27.3 Propagation delay

> [!sec]- Read 27.3
> Real gates take time. The **propagation delay** of a circuit is the longest time between a change of its inputs and the outputs settling. It is set by the **critical path**, the slowest route from any input to any output.
>
> Take a simple model in which every gate has a delay of 1 unit. In a full adder the carry in passes through an AND and an OR gate on its way to the carry out, so each stage adds 2 units to the ripple. In the first stage the carry depends on $A\oplus B$ too, so it is ready after 3 units. After $n$ stages the final carry is ready at time $2n+1$. A 64-bit ripple adder then needs 129 units, which is slow: the delay is $\Theta(n)$.
>
> A **carry-lookahead adder** works out carries in parallel. For each column define generate $G_i = A_i\cdot B_i$ (this column makes a carry by itself) and propagate $P_i = A_i\oplus B_i$ (this column passes a carry on). Then $C_{i+1} = G_i + P_i\cdot C_i$. Substituting one equation in the next gives
> $$C_2 = G_1 + P_1 G_0 + P_1 P_0 C_0,$$
> which no longer has to wait for $C_1$. Combining groups of columns in a tree brings the delay down to $\Theta(\log n)$, at the price of more gates and wires. This exchange of area for speed is typical of hardware design.
>
> While signals race along paths of different lengths, an output may change briefly to a wrong value. Such a pulse is a **glitch**. It does no harm if nobody looks at the output until it has settled, and making sure of that is the purpose of a clock.


## 27.4 Latches

> [!sec]- Read 27.4
> A **sequential circuit** has outputs that depend on past inputs too. To remember a bit we need feedback, so that a value keeps itself in place.
>
> The simplest example is the **SR latch**, made from two cross-coupled NOR gates: $Q = \overline{R + \overline{Q}}$ and $\overline{Q} = \overline{S + Q}$.
>
> | S | R | Action |
> |---|---|---|
> | 0 | 0 | hold the old value |
> | 1 | 0 | set, $Q=1$ |
> | 0 | 1 | reset, $Q=0$ |
> | 1 | 1 | not allowed: both outputs are 0 |
>
> If both inputs are 1 and then drop to 0 together, the two gates race and the final value cannot be predicted.
>
> A **D latch** removes the forbidden case. It has one data input $D$ and an enable input $E$, and uses $S = D\cdot E$ and $R=\overline{D}\cdot E$. While $E=1$ the output follows $D$, and the latch is said to be transparent. When $E$ falls to 0, the last value is held.
>
> Transparency is a problem in larger circuits. Suppose that a latch output passes through some logic and back to the same latch's input, as in a counter. During the whole time that $E=1$ the new value can run round the loop and change again and again. We need a device that takes exactly one sample per clock cycle.


## 27.5 Flip-flops, registers and counters

> [!sec]- Read 27.5
> A **D flip-flop** copies its input to its output only at one moment, the rising edge of the clock. It can be made from two D latches in series with opposite enables. While the clock is 0 the first latch follows $D$ and the second holds. When the clock rises, the first latch freezes and the second passes the frozen value to the output. The rest of the time the output cannot change. It is called **edge-triggered**, while a latch is level-sensitive.
>
> A **register** is a row of $n$ flip-flops with a common clock, holding one $n$-bit word. To let a register keep its value, put a 2-to-1 multiplexer in front of each flip-flop. A **write enable** signal selects either the new data or the register's own old output.
>
> ```python
> class Register:
>     def __init__(self): self.q = 0
>     def tick(self, d, we=1):              # one rising clock edge
>         if we: self.q = d
>
> r, seen = Register(), []
> for cycle in range(6):
>     seen.append(r.q)
>     r.tick((r.q + 1) % 4)                 # an adder feeds the register
> print(seen)                               # [0, 1, 2, 3, 0, 1]
> ```
>
> This loop is a 2-bit counter. It is also a small **finite state machine**: a register holds the present state, and combinational logic works out the next state (and the outputs) from the present state and the inputs. A machine with $k$ states needs at least $\lceil \log_2 k \rceil$ flip-flops. In a Moore machine the outputs depend only on the state, while in a Mealy machine they depend on the inputs as well. A processor is a very large machine of this kind.


## 27.6 Timing a synchronous circuit

> [!sec]- Read 27.6
> In a **synchronous circuit** all flip-flops share one clock, and between them lies combinational logic. Three times describe a flip-flop:
>
> - the **setup time** $t_{su}$: how long $D$ must be stable before the edge;
> - the **hold time** $t_h$: how long $D$ must stay stable after the edge;
> - the clock-to-Q delay $t_{cq}$: how long the output takes to change after the edge.
>
> In one cycle, a value leaves a flip-flop, crosses the slowest logic path and must arrive before the setup time of the next edge. So the clock period must satisfy
> $$T_{clk} \ge t_{cq} + t_{logic} + t_{su}.$$
>
> There is also a limit at the other end. New data must not arrive so early that it disturbs the value being captured by the same edge, so the shortest path must satisfy $t_{cq} + t_{short} \ge t_h$. Slowing the clock cures a setup violation, but it does not cure a hold violation, because the hold condition does not contain $T_{clk}$.
>
> > [!example] Finding the fastest clock
> > Let $t_{cq}=50$ ps, $t_{su}=30$ ps and the slowest logic path be 420 ps.
> > The shortest period is $50+420+30=500$ ps.
> > The highest frequency is $1/(500\times10^{-12}) = 2\times10^{9}$ Hz, which is 2 GHz.
> > Splitting the logic into two equal halves with a register between them gives $50+210+30=290$ ps, or about 3.4 GHz. This is the idea behind pipelining.
>
> If an input changes inside the setup and hold window, the flip-flop may become **metastable**: its output stays between 0 and 1 for an unpredictable time. Signals from outside, such as a button, are therefore passed through two flip-flops in series, which makes a failure extremely rare but not impossible.

## Key Terms

[[27 Definitions#Combinational circuit|combinational circuit]], [[27 Definitions#Sequential circuit|sequential circuit]], [[27 Definitions#Multiplexer|multiplexer]], [[27 Definitions#Decoder|decoder]], [[27 Definitions#Full adder|full adder]], [[27 Definitions#Ripple-carry adder|ripple-carry adder]], [[27 Definitions#Propagation delay|propagation delay]], [[27 Definitions#Critical path|critical path]], [[27 Definitions#D latch|d latch]], [[27 Definitions#D flip-flop|d flip-flop]], [[27 Definitions#Register|register]], [[27 Definitions#Setup time|setup time]], [[27 Definitions#Hold time|hold time]]

## Summary

Circuits without memory calculate, circuits with feedback remember, and a clock lets the two work together safely.

---
Worked problems are in [[27 Practice Questions]] and the chapter paper is [[27 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 27})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 27, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
