"""Generators for chapters 42 to 46."""
from .core import *
from itertools import product, combinations


def lg(x):
    return x.bit_length() - 1


# ================================================================ 42 caches and pipelining
@gen(42, "Tag, index and offset")
def cache_bits(r):
    C, B, E, A = r.choice([4, 8, 16, 32, 64, 128, 256]), r.choice([16, 32, 64, 128]), r.choice([1, 2, 4, 8]), r.choice([32, 32, 40, 48])
    S = C * 1024 // (B * E)
    if S < 2:
        return None
    b, s = lg(B), lg(S)
    t = A - b - s
    what, v = r.choice([("offset", b), ("index", s), ("tag", t), ("tag", t), ("index", s)])
    kind = "direct-mapped" if E == 1 else f"{E}-way set-associative"
    return Q(f"A {C} KiB {kind} cache has {B}-byte blocks. Addresses have {A} bits and 1 KiB = 1024 bytes. How many bits are in the {what} field?", ansint(v),
             [f"Offset: {B} = $2^{{{b}}}$, so {b} bits.", f"Sets: {C*1024} / ({B} × {E}) = {S} = $2^{{{s}}}$, so the index has {s} bits.", f"Tag: {A} - {s} - {b} = {t} bits.", f"The {what} field has {v} bits."], marks=3)


@gen(42, "Splitting an address")
def cache_split(r):
    B, S = r.choice([8, 16, 32]), r.choice([4, 8, 16, 32])
    a = r.randrange(200, 5000)
    blk = a // B
    what, v = r.choice([("set index", blk % S), ("tag", blk // S), ("block offset", a % B)])
    return Q(f"A cache has {S} sets and {B}-byte blocks. For the byte address {a} (decimal), what is the {what}, in decimal?", ansint(v),
             [f"Block number: {a} // {B} = {blk}, with offset {a % B}.", f"Set index: {blk} mod {S} = {blk % S}.", f"Tag: {blk} // {S} = {blk // S}.", f"The {what} is {v}."], marks=2)


def cache_sim(tr, B, S, E):
    sets, out = [[] for _ in range(S)], []
    for a in tr:
        b = a // B
        s, t = sets[b % S], b // S
        out.append("H" if t in s else "M")
        if t in s:
            s.remove(t)
        elif len(s) == E:
            s.pop(0)
        s.append(t)
    return out


@gen(42, "Cache traces", 2)
def cache_trace(r):
    B, S, E = r.choice([8, 16, 32]), r.choice([2, 4]), r.choice([1, 1, 2])
    base = [r.randrange(0, 6 * S) for _ in range(4)]
    tr = [r.choice(base) * B + r.randrange(0, B // 4) * 4 for _ in range(r.choice([7, 8]))]
    o = cache_sim(tr, B, S, E)
    if o.count("H") < 2 or o.count("M") < 3:
        return None
    kind = f"direct-mapped cache with {S} lines" if E == 1 else f"2-way set-associative cache with {S} sets and LRU replacement"
    q = f"A {kind} has {B}-byte blocks and starts empty. The byte addresses {', '.join(map(str, tr))} are read in that order. "
    w = ["Block numbers: " + ", ".join(str(a // B) for a in tr) + ".", f"Set for each (block mod {S}): " + ", ".join(str(a // B % S) for a in tr) + ".", "Result of each access: " + ", ".join(o) + "."]
    if r.random() < .5:
        return Q(q + "Write H for a hit or M for a miss for each access, separated by commas.", ansseq(o), w, marks=4)
    return Q(q + "How many of the accesses are hits?", ansint(o.count("H")), w + [f"Hits: {o.count('H')}."], marks=4)


@gen(42, "Average memory access time")
def amat_q(r):
    h1, m1, M = r.choice([1, 2, 3, 4]), r.choice([2, 3, 4, 5, 8, 10]), r.choice([100, 120, 150, 200, 250, 300])
    if r.random() < .4:
        v = h1 + m1 / 100 * M
        return Q(f"A cache has a hit time of {h1} cycles and a miss rate of {m1}%. A miss costs a further {M} cycles. What is the average memory access time in cycles?", ansnum(v), [f"Cost of misses: {m1/100} × {M} = {fmt(m1/100*M, 4)}.", f"AMAT = {h1} + {fmt(m1/100*M, 4)} = {fmt(v, 4)} cycles."], marks=2)
    h2, m2 = r.choice([10, 12, 14, 16, 20]), r.choice([10, 20, 25, 30, 40, 50])
    a2 = h2 + m2 / 100 * M
    v = h1 + m1 / 100 * a2
    return Q(f"L1 has a hit time of {h1} cycles and a miss rate of {m1}%. L2 has a hit time of {h2} cycles, and {m2}% of the accesses that reach it miss. Memory takes a further {M} cycles. What is the average memory access time in cycles?", ansnum(v),
             [f"L2: {h2} + {m2/100} × {M} = {fmt(a2, 4)} cycles.", f"L1: {h1} + {m1/100} × {fmt(a2, 4)}.", f"AMAT = {fmt(v, 4)} cycles."], marks=3)


@gen(42, "Pipeline timing")
def pipe_time(r):
    k = r.choice([4, 5, 6])
    st = [r.randrange(8, 31) * 10 for _ in range(k)]
    reg = r.choice([5, 10, 20])
    c = max(st) + reg
    if r.random() < .5:
        v = sum(st) / c
        return Q(f"The stages of a pipeline take {', '.join(map(str, st))} ps, and the registers between stages add {reg} ps to each cycle. Without a pipeline an instruction takes the sum of the stage times. What speedup does the pipeline approach for a very long program with no stalls?", ansnum(v),
                 [f"Without a pipeline: {sum(st)} ps per instruction.", f"Clock period: {max(st)} + {reg} = {c} ps.", f"Speedup: {sum(st)} / {c} = {fmt(v, 4)}."], marks=3)
    n, s = r.choice([20, 50, 100, 200, 1000]), r.choice([0, 5, 10, 25, 40])
    cy = k + n - 1 + s
    return Q(f"A {k}-stage pipeline runs {n} instructions with {s} stall cycles in total. How many cycles does it take from the first fetch to the end of the last instruction?", ansint(cy), [f"The first instruction takes {k} cycles.", f"The other {n-1} each finish one cycle later.", f"Total: {k} + {n-1} + {s} = {cy} cycles."], marks=2)


@gen(42, "Data hazards")
def pipe_stalls(r):
    regs = [f"r{i}" for i in range(1, 9)]
    prog, last = [], None
    for i in range(r.choice([3, 4])):
        op = r.choice(["load", "add", "sub", "load"])
        srcs = [last if last and r.random() < .65 else r.choice(regs[4:])] + ([] if op == "load" else [r.choice(regs)])
        d = r.choice(regs[:4])
        prog.append((op, d, srcs))
        last = d
    fw = r.random() < .6

    ready, cyc, tot, notes = {}, 0, 0, []
    for i, (op, d, s) in enumerate(prog):
        st = max([cyc] + [ready.get(x, 0) for x in s])
        if st > cyc:
            notes.append(f"Instruction {i+1} waits {st-cyc} cycle{'s' if st-cyc > 1 else ''} for a register.")
        tot += st - cyc
        ready[d] = st + ((2 if op == "load" else 1) if fw else 3)
        cyc = st + 1
    if tot == 0 and r.random() < .7:
        return None
    txt = "\n".join(f"{op:<5}{d}, " + (f"0({s[0]})" if op == "load" else ", ".join(s)) for op, d, s in prog)
    rule = "Results are forwarded, so only an instruction that uses a loaded value straight after the load must wait (1 cycle)." if fw else "There is no forwarding. Registers are written in the first half of a cycle and read in the second half, so an instruction directly after the one it depends on waits 2 cycles, and one with a single instruction in between waits 1 cycle."
    return Q("This code runs on the classic five-stage pipeline (IF, ID, EX, MEM, WB). The first register named is the destination." + code(txt, "text") + rule + " How many stall cycles are needed in total?", ansint(tot),
             (notes or ["No instruction needs a value before it is ready."]) + [f"Total stalls: {tot}."], marks=3)


@gen(42, "CPI")
def cpi_q(r):
    b, m, p = r.choice([10, 15, 20, 25]), r.choice([2, 4, 5, 8, 10, 20]), r.choice([2, 3, 5, 10, 12, 15, 20])
    v = 1 + b / 100 * m / 100 * p
    if r.random() < .5:
        return Q(f"{b}% of instructions are branches, {m}% of branches are predicted wrongly, and each wrong prediction costs {p} cycles. The CPI would otherwise be 1. What is the CPI?", ansnum(v, tol=0.003), [f"Stalls per instruction: {b/100} × {m/100} × {p} = {fmt(v-1, 4)}.", f"CPI = 1 + {fmt(v-1, 4)} = {fmt(v, 4)}."], marks=2)
    I, f = r.choice([1, 2, 4, 5, 10]), r.choice([1, 2, 2.5, 4])
    cpi = r.choice([1.2, 1.5, 1.6, 1.8, 2.0, 2.5])
    t = I * cpi / f
    return Q(f"A program runs {I} billion instructions (1 billion = 1000000000) with a CPI of {cpi} on a {f} GHz processor. How many seconds does it take?", ansnum(t, unit="s"), [f"Cycles: {I} × {cpi} = {fmt(I*cpi, 4)} billion.", f"Divide by {f} billion cycles per second.", f"Time = {fmt(t, 4)} s."], marks=2)


@gen(42, "Branch prediction")
def predictor(r):
    bits = r.choice([1, 2, 2])
    if r.random() < .5:
        seq = "".join(r.choice("TTN") for _ in range(8))
    else:
        k = r.choice([2, 3])
        seq = (("T" * k + "N") * 4)[:r.choice([8, 9, 10])]
    c = r.choice([0, 1]) if bits == 1 else r.choice([0, 1, 2, 3])
    c0, wrong, pr = c, 0, []
    top = 2 ** bits - 1
    for x in seq:
        g = "T" if c > top // 2 else "N"
        pr.append(g)
        wrong += g != x
        c = min(top, c + 1) if x == "T" else max(0, c - 1)
    d = f"A 1-bit predictor always predicts the last outcome. Its first prediction is {'taken' if c0 else 'not taken'}." if bits == 1 else f"A 2-bit counter (0 to 3) predicts taken when it is 2 or 3. It rises by 1 after a taken branch and falls by 1 after one that is not taken, staying between 0 and 3. It starts at {c0}."
    return Q(d + f" The outcomes of one branch are {', '.join(seq)} (T = taken, N = not taken). How many predictions are wrong?", ansint(wrong), ["Predictions: " + ", ".join(pr) + ".", "Outcomes: " + ", ".join(seq) + ".", f"They differ in {wrong} places."], marks=3)


@gen(42, "Hazards and misses")
def hazard_mcq(r):
    a, b, c = r.sample(["r1", "r2", "r3", "r4", "r5", "r6"], 3)
    items = [(f"`load {a}, 0({b})` is followed at once by `add {c}, {a}, {b}`", "Data hazard"), (f"`add {a}, {b}, {c}` is followed at once by `sub {b}, {a}, {c}`", "Data hazard"),
             (f"The processor does not yet know whether `beq {a}, {b}, loop` will jump", "Control hazard"), (f"A fetch and the memory access of `load {a}, 0({b})` need the same single-port memory in one cycle", "Structural hazard"),
             (f"`div {a}, {b}, {c}` occupies the only divider when another division is ready to start", "Structural hazard"), (f"The guess for `bne {a}, {c}, top` was wrong, so fetched instructions are thrown away", "Control hazard")]
    q, x = r.choice(items)
    return mcq(r, f"What kind of pipeline problem is this? {q}.", x, [y for y in ["Data hazard", "Control hazard", "Structural hazard", "Capacity miss", "Conflict miss"] if y != x], {"D": "An instruction needs a value that is not ready.", "C": "The address of the next instruction is not certain.", "S": "Two instructions want the same hardware at once."}[x[0]])


# ================================================================ 43 multicore
@gen(43, "Amdahl's law")
def amdahl_q(r):
    s, p = r.choice([1, 2, 4, 5, 8, 10, 15, 20, 25, 30]), r.choice([2, 4, 6, 8, 12, 16, 32, 64])
    k = r.choice([0, 0, 1])
    if k == 0:
        v = 1 / (s / 100 + (1 - s / 100) / p)
        return Q(f"{100-s}% of a program's running time can be divided perfectly among cores, and the rest is serial. What speedup does Amdahl's law give for {p} cores?", ansnum(v), [f"Serial fraction: {s/100}.", f"S = 1 / ({s/100} + {(100-s)/100} / {p}).", f"S = {fmt(v, 4)}."], marks=2)
    v = 100 / s
    return Q(f"{s}% of a program's running time is serial. What is the limit on its speedup for a fixed problem size, however many cores are used?", ansnum(v), ["With many cores the parallel part tends to 0.", f"Limit: 1 / {s/100} = {fmt(v, 4)}."], marks=2)


@gen(43, "Using Amdahl backwards")
def amdahl_inv(r):
    if r.random() < .5:
        s, p = r.choice([2, 4, 5, 8, 10, 12]), r.choice([10, 15, 20, 25, 30, 40, 50, 60, 80])
        S = 1 / (s / 100 + (1 - s / 100) / p)
        S2 = round(S, 2)
        v = (1 / S2 - 1 / p) / (1 - 1 / p)
        return Q(f"A program has a measured speedup of {S2} on {p} cores. Use Amdahl's law to estimate its serial fraction as a percentage.", ansnum(v * 100, tol=0.02), [f"s = (1/S - 1/p) / (1 - 1/p) with S = {S2} and p = {p}.", f"1/S = {fmt(1/S2, 4)} and 1/p = {fmt(1/p, 4)}.", f"s = {fmt(v, 4)}, which is {fmt(v*100, 4)}%."], marks=3)
    f, k = r.choice([20, 30, 40, 50, 60, 75, 80]), r.choice([2, 3, 4, 5, 10])
    v = 1 / (1 - f / 100 + f / 100 / k)
    return Q(f"A function takes {f}% of a program's running time. It is rewritten to run {k} times as fast and nothing else changes. What is the speedup of the whole program?", ansnum(v), [f"New time: {fmt(1-f/100)} + {f/100} / {k} = {fmt(1/v, 4)} of the old time.", f"Speedup: 1 / {fmt(1/v, 4)} = {fmt(v, 4)}."], marks=2)


@gen(43, "Gustafson's law and efficiency")
def gustafson_q(r):
    p = r.choice([4, 8, 10, 16, 20, 32, 64, 100])
    if r.random() < .5:
        s = r.choice([2, 5, 10, 15, 20, 25])
        v = p - s / 100 * (p - 1)
        return Q(f"On {p} cores, a program spends {s}% of its time in serial code and the rest with all the cores busy. What scaled speedup does Gustafson's law give?", ansnum(v), [f"S = p - s(p - 1) with s = {s/100} and p = {p}.", f"S = {p} - {s/100} × {p-1} = {fmt(v, 4)}."], marks=2)
    T, tp = r.choice([60, 90, 120, 200, 240, 300, 600]), r.choice([5, 8, 10, 12, 15, 20, 25, 30, 40])
    if T / tp > p or T / tp <= 1:
        return None
    v = T / tp / p * 100
    return Q(f"A job takes {T} s on one core and {tp} s on {p} cores. What is its efficiency as a percentage?", ansnum(v), [f"Speedup: {T} / {tp} = {fmt(T/tp, 4)}.", f"Efficiency: {fmt(T/tp, 4)} / {p} = {fmt(v, 4)}%."], marks=2)


@gen(43, "Work and span")
def brent_q(r):
    if r.random() < .4:
        k, p = r.choice([6, 7, 8, 9, 10, 11, 12]), 0
        n = 2 ** k
        return Q(f"{n} numbers are added using a balanced tree of additions, each taking 1 step. What is the span, in steps?", ansint(k), ["Each level of the tree halves the number of values.", f"{n} = $2^{{{k}}}$, so there are {k} levels, and the span is {k} steps."], marks=2)
    W, sp, p = r.choice([500, 800, 1000, 1200, 2000, 5000, 6000]), r.choice([10, 20, 25, 40, 50, 100]), r.choice([4, 5, 8, 10, 20, 25])
    k = r.choice([0, 1])
    if k == 0:
        return Q(f"A computation has work {W} and span {sp} (in steps). What upper bound does Brent's theorem give for its time on {p} cores with a greedy scheduler?", ansnum(W / p + sp), [f"$T_p \\le T_1/p + T_\\infty$.", f"{W} / {p} + {sp} = {fmt(W/p+sp, 5)} steps."], marks=2)
    return Q(f"A computation has work {W} and span {sp} (in steps). What is its parallelism, the largest speedup possible with any number of cores?", ansnum(W / sp), ["Parallelism is work divided by span.", f"{W} / {sp} = {fmt(W/sp, 4)}."], marks=2)


def mesi(st, c, op):
    oth = [i for i in range(len(st)) if i != c]
    if op == "writes":
        for i in oth:
            st[i] = "I"
        st[c] = "M"
    elif st[c] == "I":
        sh = any(st[i] != "I" for i in oth)
        for i in oth:
            if st[i] != "I":
                st[i] = "S"
        st[c] = "S" if sh else "E"


@gen(43, "MESI states", 2)
def mesi_trace(r):
    n = r.choice([2, 3])
    st, tr = ["I"] * n, []
    for _ in range(r.choice([3, 4, 5])):
        c, op = r.randrange(n), r.choice(["reads", "reads", "writes"])
        mesi(st, c, op)
        tr.append((f"core {c} {op}", "".join(st)))
    if len({s for _, s in tr}) < 3:
        return None
    return Q(f"{n} cores follow the MESI protocol. One block starts Invalid in every cache. These accesses to it happen in order: {', '.join(a for a, _ in tr)}. A block changed by one core and read by another becomes Shared in both. Give the final state in each core, in the order " + ", ".join(f"core {i}" for i in range(n)) + ", as letters separated by commas.",
             ansseq(st), [f"After {a}: {', '.join(s)}." for a, s in tr] + ["Final states: " + ", ".join(st) + "."], marks=3)


@gen(43, "False sharing")
def false_share(r):
    B, e = r.choice([32, 64, 128]), r.choice([4, 8, 16])
    i, j = r.randrange(0, 40), r.randrange(0, 40)
    if i == j:
        return None
    if r.random() < .5:
        n = r.choice([8, 12, 16, 20, 24, 32, 48])
        v = math.ceil(n * e / B)
        return Q(f"An array of {n} counters, {e} bytes each, starts at the beginning of a {B}-byte cache block. Each thread updates its own counter. How many different cache blocks hold the counters?", ansint(v), [f"Total size: {n} × {e} = {n*e} bytes.", f"{n*e} / {B}, rounded up, is {v}, so up to {B//e} threads share one block: {v} block{'s' if v > 1 else ''}."], marks=2)
    a, b = i * e // B, j * e // B
    same = a == b
    return Q(f"An array of {e}-byte integers starts at the beginning of a {B}-byte cache block. Thread 1 keeps writing element {i} and thread 2 keeps writing element {j}. Do they suffer from false sharing? Answer yes or no.", anstext("yes" if same else "no"),
             [f"Element {i} starts at byte {i*e}, in block {a}.", f"Element {j} starts at byte {j*e}, in block {b}.", f"The blocks are {'the same, so the answer is yes' if same else 'different, so the answer is no'}."], marks=2)


@gen(43, "Memory consistency")
def sc_mcq(r):
    x, y = r.sample(["x", "y", "a", "b", "flag", "data"], 2)
    v, w = r.randrange(1, 9), r.randrange(1, 9)
    tests = {
        "sb": ([f"{x} = {v}", f"r1 = {y}"], [f"{y} = {w}", f"r2 = {x}"]),
        "mp": ([f"{x} = {v}", f"{y} = {w}"], [f"r1 = {y}", f"r2 = {x}"]),
        "lb": ([f"r1 = {x}", f"{y} = {w}"], [f"r2 = {y}", f"{x} = {v}"]),
    }
    A, B = tests[r.choice(list(tests))]
    res = set()
    for pos in combinations(range(4), 2):
        ia, ib, m = iter(A), iter(B), {x: 0, y: 0}
        for i in range(4):
            exec(next(ia) if i in pos else next(ib), {}, m)
        res.add((m["r1"], m["r2"]))
    v1 = {int(s.split("= ")[1]) if s.split("= ")[1].isdigit() else None for s in A + B} - {None}
    r1vals = [0, w if f"r1 = {y}" in A + B else v]
    r2vals = [0, v if f"r2 = {x}" in A + B else w]
    allp = set(product(r1vals, r2vals))
    bad = sorted(allp - res)
    if len(bad) != 1 or len(res) != 3:
        return None
    f = lambda t: f"r1 = {t[0]} and r2 = {t[1]}"
    return mcq(r, f"`{x}` and `{y}` start at 0. Thread 1 runs `{A[0]}` then `{A[1]}`. Thread 2 runs `{B[0]}` then `{B[1]}`. Which result is impossible under sequential consistency?", f(bad[0]), [f(t) for t in sorted(res)], "No single order of the four operations that keeps each thread's order gives this result. Hardware with weaker ordering may allow it.")


@gen(43, "Threads and processes in Python")
def gil_mcq(r):
    n = r.choice([50, 100, 200, 500, 1000])
    io_ = [f"download {n} web pages", f"wait for replies from {n} sensors on a network", f"read {n} files from a slow network drive", f"send {n} requests to a payment service"]
    cpu = [f"test {n} large numbers for primality in pure Python", f"run {n} simulations written in pure Python", f"parse {n} huge log strings already in memory with pure Python loops", f"solve {n} sudoku puzzles with pure Python code"]
    if r.random() < .5:
        return mcq(r, f"A script for the ordinary CPython build must {r.choice(io_)}. Which approach is sensible, and why?", "Threads, because the GIL is released while they wait", ["Threads, because they run Python bytecode in parallel", "Processes, because threads cannot wait for input", "One thread, because nothing can overlap in Python", "Processes, because threads each need their own interpreter"], "The time is spent waiting, and waiting threads do not hold the GIL.")
    return mcq(r, f"A script for the ordinary CPython build must {r.choice(cpu)}. Which approach can use several cores?", "Several processes, because each has its own interpreter and GIL", ["Several threads, because the GIL lets them all run bytecode at once", "Several threads, because calculations release the GIL", "An event loop such as `asyncio`, because it uses every core", "One thread with a lock, because locks add cores"], "The work is pure Python computation, so threads would take turns.")


# ================================================================ 44 kernels
def rwx(d):
    return "".join(c if d & b else "-" for c, b in (("r", 4), ("w", 2), ("x", 1)))


@gen(44, "Permission bits")
def perm_convert(r):
    d = [r.choice([4, 5, 6, 7]), r.choice([0, 4, 5, 6, 7, 1, 2]), r.choice([0, 0, 1, 4, 5])]
    o, s = "".join(map(str, d)), "".join(map(rwx, d))
    if r.random() < .5:
        return Q(f"A file's permissions are shown as `{s}` (owner, group, others). What is the mode as three octal digits?", ansstr(o), ["Use r = 4, w = 2 and x = 1.", *[f"{n}: {rwx(x)} = {x}." for n, x in zip(("Owner", "Group", "Others"), d)], f"Mode: {o}."], marks=2)
    who, i = r.choice([("group", 1), ("owner", 0), ("others", 2)])
    b = format(int(o, 8), "09b")
    return Q(f"A file has the octal mode {o}. Write the mode as nine binary digits (owner, group, others).", ansbits(b), [f"{x} is {format(x, '03b')}." for x in d] + [f"Mode: {b}."], marks=2)


@gen(44, "Checking access")
def perm_check(r):
    d = [r.randrange(8) for _ in range(3)]
    if len(set(d)) < 2:
        return None
    people = r.sample(["ana", "ben", "cy", "dee", "eli"], 3)
    g, g2 = r.sample(["staff", "dev", "admin", "sales"], 2)
    who = r.randrange(3)
    desc = [f"{people[0]}, who owns the file and is in group {g}", f"{people[1]}, who is not the owner but is in group {g}", f"{people[2]}, who is not the owner and is only in group {g2}"][who]
    i, (w, b) = who, r.choice([("read", 4), ("write", 2), ("execute", 1)])
    ok = bool(d[i] & b)
    cls = ["owner", "group", "others"][i]
    return Q(f"A file has mode {''.join(map(str, d))}, and its group is {g}. Can {desc}, {w} it? Only the first matching class (owner, group, others) is checked, and nobody is the superuser. Answer yes or no.", anstext("yes" if ok else "no"),
             [f"The first matching class is {cls}.", f"The digit is {d[i]}, which is {rwx(d[i])}.", f"The {w} bit is {'set, so the answer is yes' if ok else 'not set, so the answer is no'}."], marks=2)


@gen(44, "Default permissions")
def umask_q(r):
    base = r.choice([0o666, 0o777])
    um = r.choice([0o022, 0o027, 0o077, 0o002, 0o007, 0o026, 0o037, 0o033, 0o023, 0o072, 0o066, 0o017])
    v = base & ~um
    what = "file" if base == 0o666 else "directory"
    return Q(f"A program creates a {what} asking for mode {base:03o}, and its umask is {um:03o}. Every bit set in the umask is cleared from the mode. What mode does the {what} get, as three octal digits?", ansstr(f"{v:03o}"),
             [f"Requested: {base:09b}.", f"Umask: {um:09b}. Clear these bits.", f"Result: {v:09b}, which is {v:03o}."], marks=2)


@gen(44, "Nested page walks")
def nested_walk(r):
    g, h = r.choice([2, 3, 4, 5]), r.choice([2, 3, 4, 5])
    v = (g + 1) * (h + 1) - 1
    if r.random() < .6:
        return Q(f"A guest uses {g}-level page tables and the host uses {h}-level nested page tables. With no caching of any kind, how many memory references does one address translation need?", ansint(v),
                 [f"Each guest level needs a host walk ({h}) and then a read of the entry (1): {g} × {h+1} = {g*(h+1)}.", f"The final guest physical address needs another host walk: {h}.", f"Total: {g*(h+1)} + {h} = {v}."], marks=3)
    t, m = r.choice([50, 80, 100]), r.choice([1, 2, 5])
    ex = m / 100 * v * t
    return Q(f"A guest uses {g}-level page tables and the host uses {h}-level nested tables. {m}% of memory accesses miss the TLB, and each miss needs a full nested walk with no caching, at {t} ns for each reference. How many ns does translation add to an average access?", ansnum(ex, unit="ns"),
             [f"References in one walk: ({g} + 1)({h} + 1) - 1 = {v}.", f"One walk takes {v} × {t} = {v*t} ns.", f"Average: {m/100} × {v*t} = {fmt(ex, 4)} ns."], marks=3)


@gen(44, "Cost of traps")
def trap_cost(r):
    n, t = r.choice([5000, 10000, 20000, 50000, 80000, 100000, 200000]), r.choice([0.1, 0.2, 0.5, 1, 1.5, 2])
    v = n * t * 1e-6 * 100
    if v > 60:
        return None
    a = r.choice(["system calls", "virtual machine exits", "interrupts"])
    if r.random() < .5:
        return Q(f"A server handles {n} {a} per second, and each costs {t} microseconds of overhead. What percentage of one core is lost?", ansnum(v), [f"Time per second: {n} × {t} = {fmt(n*t, 6)} microseconds.", f"One second is 1000000 microseconds, so the share is {fmt(v, 4)}%."], marks=2)
    k = r.choice([4, 5, 8, 10])
    return Q(f"A server handles {n} {a} per second, and each costs {t} microseconds of overhead. Batching cuts their number to one {['quarter', 'fifth', 'eighth', 'tenth'][[4, 5, 8, 10].index(k)]}. What percentage of one core is then lost?", ansnum(v / k), [f"Before: {n} × {t} = {fmt(n*t, 6)} microseconds per second, or {fmt(v, 4)}%.", f"After: {fmt(v, 4)} / {k} = {fmt(v/k, 4)}%."], marks=2)


@gen(44, "Mandatory access control")
def blp_mcq(r):
    L = ["public", "internal", "secret", "top secret"]
    s, o = r.choice(L), r.choice(L)
    i, j = L.index(s), L.index(o)
    rd, wr = i >= j, i <= j
    opts = ["Read and write", "Read only", "Write only", "Neither read nor write"]
    a = opts[0] if rd and wr else opts[1] if rd else opts[2]
    who = r.choice(["process", "user", "program"])
    return mcq(r, f"Levels from low to high are public, internal, secret, top secret. Under Bell-LaPadula (no read up, no write down), what may a {who} at level {s} do to a {r.choice(['file', 'record', 'document'])} at level {o}?", a, [x for x in opts if x != a], f"Reading needs the subject's level to be at least the object's. Writing needs it to be at most the object's. Here the subject is {'at the same level' if i == j else 'higher' if i > j else 'lower'}.")


@gen(44, "Choosing an isolation method")
def virt_mcq(r):
    F = {"Its own guest kernel": "virtual machine", "Namespaces": "container", "Control groups": "container", "A hypervisor": "virtual machine", "Nested paging": "virtual machine", "Sharing the host's kernel": "container", "Image layers with a thin writable top layer": "container", "Exits to handle sensitive instructions": "virtual machine"}
    k = r.choice(list(F))
    t = F[k]
    n = r.choice([5, 10, 20, 40, 60, 100])
    if r.random() < .5:
        o = [x for x in F if F[x] != t]
        return mcq(r, f"A company runs {n} isolated services, each in its own {t}. Which of these is a normal part of how each {t} works?", k, r.sample(o, 4), f"The others belong to {'containers' if t == 'virtual machine' else 'virtual machines'}.")
    a, b = r.choice([(f"run {n} copies of one Linux service with little memory overhead and fast start-up on a Linux host", "Containers"), (f"run {n} customers' untrusted programs with a separate kernel for each", "Virtual machines"), (f"run {n} test systems that each need a different operating system", "Virtual machines"), (f"start {n} short jobs per minute from one trusted Linux image", "Containers")])
    return mcq(r, f"You need to {a}. Which is the best fit?", b, [x for x in ["Containers", "Virtual machines", "Threads in one process", "A setuid program", "A loadable kernel module"] if x != b], "Containers are light and share a kernel. Virtual machines are heavier, but have their own kernels and stronger isolation.")


# ================================================================ 45 cryptography
PR = [5, 7, 11, 13, 17, 19, 23, 29]


def rsa_key(r):
    p, q = sorted(r.sample(PR, 2))
    ph = (p - 1) * (q - 1)
    es = [e for e in (3, 5, 7, 11, 13, 17) if math.gcd(e, ph) == 1 and e < ph]
    e = r.choice(es)
    return p, q, p * q, ph, e, pow(e, -1, ph)


@gen(45, "RSA keys")
def rsa_make(r):
    p, q, n, ph, e, d = rsa_key(r)
    if r.random() < .3:
        return Q(f"An RSA key uses the primes {p} and {q}. What is $\\varphi(n)$?", ansint(ph), [f"$\\varphi(n) = (p-1)(q-1)$.", f"{p-1} × {q-1} = {ph}."], marks=2)
    return Q(f"An RSA key uses the primes {p} and {q}, and the public exponent $e = {e}$. Find the private exponent $d$, the smallest positive number with $ed \\equiv 1 \\pmod{{\\varphi(n)}}$.", ansint(d),
             [f"$\\varphi(n)$ = {p-1} × {q-1} = {ph}.", f"Find d so that {e}d leaves remainder 1 on division by {ph}.", f"{e} × {d} = {e*d} = {(e*d-1)//ph} × {ph} + 1, so d = {d}."], marks=3)


def sq_steps(b, e, n):
    out, bits, v = [], bin(e)[2:], 1
    for c in bits:
        old = v
        v = v * v % n
        if c == "1":
            v = v * b % n
        out.append(v)
    return out


@gen(45, "RSA encryption")
def rsa_crypt(r):
    p, q, n, ph, e, d = rsa_key(r)
    m = r.randrange(2, n - 1)
    if math.gcd(m, n) > 1:
        return None
    c = pow(m, e, n)
    if c == m:
        return None
    if r.random() < .6:
        return Q(f"Encrypt the message $m = {m}$ with the RSA public key $n = {n}$, $e = {e}$ (no padding).", ansint(c), [f"$c = m^e \\bmod n = {m}^{{{e}}} \\bmod {n}$.", "Square and multiply, reducing each time: " + ", ".join(map(str, sq_steps(m, e, n))) + ".", f"c = {c}."], marks=3)
    return Q(f"An RSA key has $n = {n}$ and private exponent $d = {d}$ (no padding). Decrypt the ciphertext $c = {c}$. You may use a calculator or Python's `pow`.", ansint(m), [f"$m = c^d \\bmod n = {c}^{{{d}}} \\bmod {n}$.", "Square and multiply, reducing each time: " + ", ".join(map(str, sq_steps(c, d, n))) + ".", f"m = {m}."], marks=3)


ROOTS = {11: [2, 6, 7, 8], 13: [2, 6, 7, 11], 17: [3, 5, 6, 7], 19: [2, 3, 10], 23: [5, 7, 10, 11], 29: [2, 3, 8, 10], 31: [3, 11, 12]}


@gen(45, "Diffie-Hellman")
def dh_q(r):
    p = r.choice(list(ROOTS))
    g = r.choice(ROOTS[p])
    a, b = r.randrange(2, p - 1), r.randrange(2, p - 1)
    A, B = pow(g, a, p), pow(g, b, p)
    if a == b or A == 1 or B == 1:
        return None
    if r.random() < .35:
        return Q(f"In a Diffie-Hellman exchange $p = {p}$ and $g = {g}$. Alice's secret is {a}. What public value does she send?", ansint(A), [f"$A = {g}^{{{a}}} \\bmod {p}$.", "Square and multiply: " + ", ".join(map(str, sq_steps(g, a, p))) + ".", f"A = {A}."], marks=2)
    k = pow(B, a, p)
    return Q(f"In a Diffie-Hellman exchange $p = {p}$ and $g = {g}$. Alice's secret is {a}, and she receives {B} from Bob. What is the shared secret?", ansint(k), [f"$K = B^a \\bmod p = {B}^{{{a}}} \\bmod {p}$.", "Square and multiply: " + ", ".join(map(str, sq_steps(B, a, p))) + ".", f"K = {k}."], marks=3)


@gen(45, "XOR and the one-time pad")
def otp_q(r):
    w = 8
    m, k = r.randrange(1, 256), r.randrange(1, 256)
    f = lambda x: format(x, "08b")
    t = r.choice([0, 1, 2])
    if t == 0:
        return Q(f"Encrypt the message `{f(m)}` with the one-time pad key `{f(k)}`.", ansbits(f(m ^ k)), ["XOR the bits in each position: equal bits give 0 and different bits give 1.", f"`{f(m)}` XOR `{f(k)}` = `{f(m^k)}`."], marks=2)
    if t == 1:
        return Q(f"The ciphertext `{f(m ^ k)}` was made with the one-time pad key `{f(k)}`. What was the message?", ansbits(f(m)), ["XOR with the key again to undo the encryption.", f"`{f(m^k)}` XOR `{f(k)}` = `{f(m)}`."], marks=2)
    m2 = r.randrange(1, 256)
    if m2 == m:
        return None
    return Q(f"Two messages were wrongly encrypted with the same one-time pad key. The ciphertexts are `{f(m ^ k)}` and `{f(m2 ^ k)}`, and the first message is known to be `{f(m)}`. Find the second message.", ansbits(f(m2)), [f"XOR the ciphertexts. The key cancels: `{f(m ^ m2)}` is the XOR of the two messages.", f"XOR this with the first message: `{f(m ^ m2)}` XOR `{f(m)}`.", f"Second message: `{f(m2)}`."], marks=3)


@gen(45, "Counting keys")
def key_count(r):
    n = r.randrange(5, 121)
    if r.random() < .5:
        return Q(f"{n} people each want a separate secret key with every other person, using symmetric encryption only. How many keys are needed in total?", ansint(n * (n - 1) // 2), ["Each pair of people needs one key.", f"{n} × {n-1} / 2 = {n*(n-1)//2}."], marks=2)
    m = r.choice([2, 3, 5, 10])
    v = n * m + m * (m - 1) // 2
    return Q(f"{n} people already share a separate symmetric key for every pair. {m} more people join. How many new keys are needed so that every pair still has its own key?", ansint(v), [f"Each new person needs a key with each of the {n} others: {m} × {n} = {m*n}.", f"The new people also need keys between themselves: {m} × {m-1} / 2 = {m*(m-1)//2}.", f"Total: {v}."], marks=3)


@gen(45, "Security levels")
def brute_bits(r):
    if r.random() < .5:
        k, rate = r.choice([32, 40, 44, 48, 52, 56, 60]), r.choice([6, 8, 9, 10, 12])
        t = 2 ** (k - 1) / 10 ** rate
        return Q(f"An attacker tests $10^{{{rate}}}$ keys per second. How many seconds, on average, does it take to find a {k}-bit key by brute force? (On average, half of the keys are tried.)", ansnum(t, unit="s"), [f"Average number of tries: $2^{{{k-1}}}$ = {2**(k-1)}.", f"Divide by $10^{{{rate}}}$: {fmt(t, 4)} s."], marks=2)
    n = r.choice([32, 40, 48, 64, 80, 96, 128, 160, 224, 256, 384, 512])
    kind = r.choice(["collision (any two inputs with the same digest)", "preimage (an input with one given digest)"])
    v = n // 2 if kind[0] == "c" else n
    return Q(f"An ideal hash function has {n}-bit digests. Finding a {kind} takes about $2^k$ tries. What is $k$?", ansint(v), ["For collisions the birthday bound gives half the digest length. For a preimage, every try matches with probability $1/2^n$.", f"k = {v}."], marks=2)


@gen(45, "Which key?")
def which_key(r):
    a, b = r.sample(["Alice", "Bob", "Carol", "Dan", "Erin", "Farid"], 2)
    act, k, ex = r.choice([(f"{a} encrypts a message so that only {b} can read it", f"{b}'s public key", f"Only {b}'s private key can undo it."), (f"{a} signs a contract that {b} will check", f"{a}'s private key", f"Only {a} holds it, so nobody else could have made the signature."),
                           (f"{b} checks a signature made by {a}", f"{a}'s public key", "Anyone can check a signature with the signer's public key."), (f"{b} decrypts a message that {a} encrypted for {b} with a public-key method", f"{b}'s private key", "It is the partner of the public key that was used to encrypt.")])
    return mcq(r, f"{act}. Which key is used?", k, [x for x in (f"{a}'s public key", f"{a}'s private key", f"{b}'s public key", f"{b}'s private key") if x != k], ex)


@gen(45, "Attacks and defences")
def attack_mcq(r):
    T = {"Parameterised queries": ["text typed into a search box is run as part of a database query", "a login form lets input change the meaning of an SQL statement"],
         "Checking the server's certificate": ["someone on public Wi-Fi poses as the bank's server and relays traffic", "a fake server answers in place of the real one"],
         "A nonce or counter in every message": ["a recorded payment message is sent a second time", "an old unlock signal for a door is recorded and played back"],
         "A salt and a slow password hash": ["a stolen password table is compared with a list of hashes computed in advance", "a stolen password table shows which users have the same password"],
         "Escaping output and a content security policy": ["a comment on a page contains script that runs in other visitors' browsers", "a profile name is run as code when others view it"],
         "SYN cookies and rate limits": ["a server's table of half-open connections is filled with fake requests", "a flood of connection requests is never completed"],
         "Multi-factor login": ["passwords leaked from one site are tried on another", "a member of staff's password is guessed"]}
    d = r.choice(list(T))
    return mcq(r, f"Which defence fits this attack best: {r.choice(T[d])}?", d, r.sample([x for x in T if x != d], 4), f"{d}: this deals directly with the cause of the problem.")


# ================================================================ 46 distributed systems
def history(r, n=3, steps=7):
    """Random message history. Returns list of (name, proc, text) with Lamport and vector stamps."""
    L, V = [0] * n, [[0] * n for _ in range(n)]
    pend, ev, k = [], [], 0
    for i in range(steps):
        p = r.randrange(n)
        nm = "abcdefghij"[i]
        mine = [m for m in pend if m[1] == p]
        V[p] = V[p][:]
        if mine and r.random() < .8:
            m = mine[0]
            pend.remove(m)
            L[p] = max(L[p], m[2]) + 1
            V[p] = [max(x, y) for x, y in zip(V[p], m[3])]
            V[p][p] += 1
            t = f"P{p+1} receives {m[0]}"
        elif r.random() < .6:
            k += 1
            q = r.choice([x for x in range(n) if x != p])
            L[p] += 1
            V[p][p] += 1
            pend.append((f"m{k}", q, L[p], V[p][:]))
            t = f"P{p+1} sends m{k} to P{q+1}"
        else:
            L[p] += 1
            V[p][p] += 1
            t = f"P{p+1} does a local step"
        ev.append((nm, p, t, L[p], V[p][:]))
    return ev


def hist_txt(ev):
    return "; ".join(f"{e[0]}: {e[2]}" for e in ev)


@gen(46, "Lamport clocks", 2)
def lamport_q(r):
    ev = history(r, r.choice([2, 3]), r.choice([5, 6, 7]))
    if sum("receives" in e[2] for e in ev) < 2:
        return None
    return Q(f"All Lamport clocks start at 0. Every event (local, send or receive) adds 1, and a receive first takes the larger of the two values. Events in order: {hist_txt(ev)}. List the Lamport timestamps of the events in the order given.", ansseq([e[3] for e in ev]),
             [f"{e[0]} ({e[2]}): {e[3]}." for e in ev] + ["Timestamps: " + ", ".join(str(e[3]) for e in ev) + "."], marks=4)


@gen(46, "Vector clocks")
def vector_q(r):
    ev = history(r, 3, r.choice([5, 6, 7]))
    rc = [e for e in ev if "receives" in e[2]]
    if len(rc) < 2:
        return None
    e = rc[-1]
    return Q(f"Three processes keep vector clocks (P1, P2, P3), all starting at 0, 0, 0. A process adds 1 to its own entry for every event. A receive first takes the larger value in each position. Events in order: {hist_txt(ev)}. Give the vector timestamp of event {e[0]} as three numbers separated by commas.", ansseq(e[4]),
             [f"{x[0]} ({x[2]}): [{', '.join(map(str, x[4]))}]." for x in ev[:ev.index(e) + 1]] + [f"Event {e[0]} has {', '.join(map(str, e[4]))}."], marks=3)


@gen(46, "Comparing vector clocks")
def vector_cmp(r):
    a = [r.randrange(0, 6) for _ in range(3)]
    k = r.choice([0, 1, 2, 2])
    d = [r.randrange(0, 3) for _ in range(3)]
    b = [x + y for x, y in zip(a, d)] if k < 2 else [r.randrange(0, 6) for _ in range(3)]
    if k == 1:
        a, b = b, a
    if a == b:
        return None
    le, ge = all(x <= y for x, y in zip(a, b)), all(x >= y for x, y in zip(a, b))
    o = ["The first happened before the second", "The second happened before the first", "They are concurrent", "They are the same event"]
    i = 0 if le else 1 if ge else 2
    return mcq(r, f"Two different events have vector clocks {a} and {b}. How are they related?", o[i], [x for x in o if x != o[i]], ["Every entry of the first is at most the matching entry of the second.", "Every entry of the second is at most the matching entry of the first.", "Each vector is larger in at least one position."][i])


@gen(46, "Quorums")
def quorum_q(r):
    n = r.choice([3, 5, 7, 9, 11, 4, 6])
    k = r.choice([0, 1, 2])
    if k == 0:
        w = r.randrange(1, n)
        return Q(f"A store keeps {n} copies of each item, and every write goes to {w} of them. What is the smallest read quorum R that is sure to include the latest completed write?", ansint(n - w + 1), [f"The condition is R + {w} > {n}.", f"The smallest R is {n} - {w} + 1 = {n-w+1}."], marks=2)
    R = r.randrange(1, n + 1)
    w = r.randrange(max(1, n - R + 1), n + 1)
    if k == 1:
        f = n - max(R, w)
        return Q(f"A store keeps {n} copies and uses R = {R} and W = {w}. How many copies can fail with both reads and writes still possible?", ansint(f), [f"Reads need {R} working copies and writes need {w}.", f"The larger is {max(R, w)}, so {n} - {max(R, w)} = {f} can fail."], marks=2)
    v = R + w - n
    return Q(f"A store keeps {n} copies and uses R = {R} and W = {w}. At least how many copies do any read quorum and any write quorum have in common?", ansint(v), [f"The two sets have {R} + {w} = {R+w} members in total.", f"There are only {n} copies, so at least {R+w} - {n} = {v} are shared."], marks=2)


@gen(46, "Fault tolerance")
def fault_q(r):
    byz = r.random() < .4
    c = "Byzantine (arbitrary) faults, with no signatures" if byz else "crash faults, using majority quorums"
    if r.random() < .5:
        f = r.randrange(1, 9)
        v = 3 * f + 1 if byz else 2 * f + 1
        return Q(f"How many servers does a consensus group need, at the least, to survive {f} {c}?", ansint(v), [f"The rule is {'3f + 1' if byz else '2f + 1'}.", f"{'3' if byz else '2'} × {f} + 1 = {v}."], marks=2)
    n = r.randrange(4, 22)
    v = (n - 1) // 3 if byz else (n - 1) // 2
    return Q(f"A consensus group has {n} servers. What is the largest number of {c.split(',')[0]} it can survive" + (", with no signatures" if byz else ", using majority quorums") + "?", ansint(v), [f"We need {n} ≥ {'3f + 1' if byz else '2f + 1'}.", f"f ≤ ({n} - 1) / {'3' if byz else '2'}, rounded down: {v}."], marks=2)


@gen(46, "Availability")
def avail_q(r):
    a, n = r.choice([90, 95, 98, 99, 80]), r.choice([2, 3])
    k = r.choice([0, 1, 2])
    p = a / 100
    if k == 0:
        v = (1 - (1 - p) ** n) * 100
        return Q(f"Each replica works with probability {p}, independently of the others. A service has {n} replicas and needs only one of them. What is its availability as a percentage?", ({"t": "num", "v": v, "tol": 0.0002}, f"{v:.6g}", f"{v:.6g}"), [f"All {n} fail with probability $(1 - {p})^{n}$ = {(1-p)**n:.4g}.", f"Availability: 1 - {(1-p)**n:.4g}, which is {v:.6g}%."], marks=2)
    if k == 1:
        m = r.choice([2, 3, 4, 5])
        v = p ** m * 100
        return Q(f"A request must pass through {m} services in turn, each available with probability {p}, independently. What is the availability of the whole chain as a percentage?", ansnum(v), ["All the services must work, so multiply the probabilities.", f"${p}^{m}$ is {fmt(v, 4)}%."], marks=2)
    v = (3 * p * p * (1 - p) + p ** 3) * 100
    return Q(f"Three servers each work with probability {p}, independently. A majority is needed. What is the availability as a percentage?", ({"t": "num", "v": v, "tol": 0.0005}, f"{v:.6g}", f"{v:.6g}"), [f"All three work: {p**3:.6g}.", f"Exactly two work: 3 × {p}² × {1-p:.2g} = {3*p*p*(1-p):.6g}.", f"Total: {v:.6g}%."], marks=3)


@gen(46, "Raft commit")
def raft_commit(r):
    n = r.choice([5, 5, 7])
    top = r.randrange(8, 30)
    m = [top] + [top - r.randrange(0, 7) for _ in range(n - 1)]
    v = sorted(m, reverse=True)[n // 2]
    if len(set(m)) < 3:
        return None
    return Q(f"A Raft group has {n} servers. The leader's log ends at entry {top}. The highest entry known to match on each follower is {', '.join(map(str, m[1:]))}. All these entries are from the leader's current term. What is the highest entry that is committed?", ansint(v),
             ["Include the leader and sort: " + ", ".join(map(str, sorted(m, reverse=True))) + ".", f"A majority is {n//2+1} servers, so take value number {n//2+1} in this list.", f"Entry {v} is on at least {n//2+1} servers, so the answer is {v}."], marks=3)


@gen(46, "Clock offset")
def ntp_q(r):
    off, d1, d2, pr = r.choice([-1, 1]) * r.randrange(2, 60), r.randrange(4, 40), 0, r.randrange(1, 10)
    d2 = d1 + 2 * r.randrange(-1, 2)
    t0 = r.randrange(100, 900)
    t1 = t0 + d1 + off
    t2 = t1 + pr
    t3 = t2 - off + d2
    v = ((t1 - t0) + (t2 - t3)) / 2
    if v <= 0:
        rt = (t3 - t0) - (t2 - t1)
        return Q(f"A client sends a request at {t0} ms and gets the reply at {t3} ms (client clock). The server receives the request at {t1} ms and replies at {t2} ms (server clock). What is the total network delay for the round trip, in ms, not counting the server's own time?", ansint(rt), [f"Time seen by the client: {t3} - {t0} = {t3-t0} ms.", f"Time inside the server: {t2} - {t1} = {t2-t1} ms.", f"Network delay: {t3-t0} - {t2-t1} = {rt} ms."], marks=2)
    return Q(f"A client sends a request at {t0} ms and gets the reply at {t3} ms (client clock). The server receives the request at {t1} ms and replies at {t2} ms (server clock). Assuming equal delays each way, by how many ms is the server's clock ahead of the client's?", ansnum(v, unit="ms"), [f"Request: {t1} - {t0} = {t1-t0}.", f"Reply: {t2} - {t3} = {t2-t3}.", f"Offset: ({t1-t0} + {t2-t3}) / 2 = {fmt(v, 4)} ms."], marks=3)


@gen(46, "Consistency choices")
def cap_mcq(r):
    n = r.choice([5, 7, 9])
    a = r.randrange(1, n // 2 + 1)
    k = r.choice([0, 1, 2])
    if k == 0:
        return mcq(r, f"A {n}-server Raft group is split by a network fault into parts of {a} and {n-a} servers. What happens?", f"Only the part with {n-a} servers can commit new entries", [f"Only the part with {a} server{'s' if a > 1 else ''} can commit new entries", "Both parts can commit new entries", "Neither part can commit new entries", "The group merges conflicting logs later"], f"A majority of {n} is {n//2+1}.")
    if k == 1:
        s, e = r.choice([("a hospital's record of the drugs given today", 0), ("the count of likes on a video", 1), ("the balance used to approve a bank transfer", 0), ("the last few seats on a flight, which must never be sold twice", 0), ("a list of suggested films", 1), ("the number of people viewing a page", 1)])
        o = ["Refuse some requests, so that no stale answer is ever used", "Keep answering, and accept that some answers are stale"]
        return mcq(r, f"The network between two data centres fails. The service holds {s}. Which behaviour is the more sensible?", o[e], [o[1 - e], "Turn off the network permanently", "Provide both fresh answers and full availability on each side", "Delete one copy of the data"], "During a partition a system must choose between strong consistency and availability, and the choice depends on the harm done by a stale answer.")
    x, y = r.randrange(1, 50), r.randrange(51, 99)
    return mcq(r, f"A value is {x}. A client writes {y} and gets a confirmation. Later, with no other writes, another client reads the value and gets {x}. Which model does this break?", "Linearisability", ["Eventual consistency", "Both linearisability and eventual consistency", "Neither, since clocks may differ"], "A linearisable read that starts after a write has finished must see it. Eventual consistency allows stale reads for a while.")
