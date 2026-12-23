"""Generators for chapters 30 to 35."""
import heapq
from functools import lru_cache
from .core import *


def _js(xs):
    return ", ".join(map(str, xs))


# ------------------------------------------------------------ 30 greedy
def _reqs(r, n):
    out = set()
    while len(out) < n:
        s = r.randint(0, 16)
        out.add((s, s + r.randint(1, 7)))
    L = list(out)
    return L if len({f for _, f in L}) == n else None


@gen(30, "Interval scheduling")
def interval_pick(r):
    L = _reqs(r, r.randint(6, 8))
    if not L:
        return None
    t, ch, st = 0, [], []
    for s, f in sorted(L, key=lambda x: x[1]):
        if s >= t:
            ch.append((s, f)); t = f
            st.append(f"Accept ({s}, {f}).")
        else:
            st.append(f"Reject ({s}, {f}), which starts before {t}.")
    q = f"Requests for a room are given as (start, finish): {_js(L)}. A request may start exactly when another ends."
    if r.random() < .5:
        return Q(q + " What is the largest number of requests that can be accepted?", ansint(len(ch)), ["Consider the requests in order of finish time.", *st, f"The largest number is {len(ch)}."], marks=3)
    return Q(q + " The earliest-finish-time algorithm is used. Give the finish times of the accepted requests in order, separated by commas.", ansseq([f for _, f in ch]), ["Consider the requests in order of finish time.", *st, f"The finish times are {_js(f for _, f in ch)}."], marks=3)


@gen(30, "Huffman coding")
def huff_bits(r):
    n = r.randint(4, 6)
    f = [r.randint(1, 30) for _ in range(n)]
    h, tot, st = f[:], 0, []
    heapq.heapify(h)
    while len(h) > 1:
        a, b = heapq.heappop(h), heapq.heappop(h)
        tot += a + b
        st.append(f"Join {a} and {b} to get {a+b}.")
        heapq.heappush(h, a + b)
    q = f"The symbols {_js('ABCDEF'[:n])} occur {_js(f)} times in a message (in that order)."
    if r.random() < .6:
        return Q(q + " How many bits does the message need with a Huffman code (not counting the code table)?", ansint(tot), st + [f"The total is the sum of the merged frequencies, {tot} bits."], marks=4)
    k = 1
    while 2 ** k < n:
        k += 1
    s = sum(f) * k - tot
    return Q(q + f" How many bits does a Huffman code save compared with a fixed-length code of {k} bits per symbol (ignore the code table)?", ansint(s), st + [f"The Huffman code needs {tot} bits.", f"The fixed code needs {sum(f)} x {k} = {sum(f)*k} bits.", f"The saving is {s} bits."], marks=5)


def _best_coins(C, A):
    F = [0] + [10 ** 9] * A
    for a in range(1, A + 1):
        F[a] = 1 + min(F[a - c] for c in C if c <= a)
    return F


@gen(30, "Greedy change-giving")
def greedy_coins(r):
    C = sorted({1, *r.sample(range(3, 15), 2)})
    A = r.randint(10, 40)
    used, a = [], A
    for c in reversed(C):
        while a >= c:
            used.append(c); a -= c
    b = _best_coins(C, A)[A]
    if r.random() < .5:
        return Q(f"A machine has coins of {_js(C)}. It pays {A} by always using the largest coin that fits. How many coins does it use?", ansint(len(used)), [f"The coins are {_js(used)}.", f"That is {len(used)} coins."], marks=2)
    return Q(f"A machine has coins of {_js(C)}. It pays {A} by always using the largest coin that fits. How many more coins does it use than the best possible payment? (Answer 0 if it is already the best.)", ansint(len(used) - b), [f"Largest first gives {_js(used)}, which is {len(used)} coins.", f"The best possible payment uses {b} coins.", f"The difference is {len(used)-b}."], marks=4)


@gen(30, "Fractional knapsack")
def frac_knap(r):
    n = r.randint(3, 4)
    w = [r.randint(2, 12) for _ in range(n)]
    v = [x * p for x, p in zip(w, r.sample(range(2, 15), n))]
    W = r.randint(max(w), sum(w) - 1)
    left, tot, st = W, 0, ["Take items in decreasing order of value per kilogram: " + ", ".join(f"{'ABCD'[i]} {v[i]//w[i]}" for i in sorted(range(n), key=lambda i: -v[i] / w[i])) + "."]
    for i in sorted(range(n), key=lambda i: -v[i] / w[i]):
        t = min(left, w[i])
        if t:
            tot += t * v[i] // w[i]; left -= t
            st.append(f"Take {t} kg of {'ABCD'[i]}, worth {t*v[i]//w[i]}.")
    return Q(f"A bag holds {W} kg. The goods can be divided: {', '.join(f'{chr(65+i)} has {w[i]} kg worth {v[i]} in total' for i in range(n))}. What is the greatest total value that fits?", ansint(tot), st + [f"The total value is {tot}."], marks=4)


@gen(30, "Minimising lateness")
def lateness(r):
    n = r.randint(3, 5)
    J = [(r.randint(1, 6), d) for d in r.sample(range(3, 20), n)]
    t, L, st = 0, 0, []
    for a, d in sorted(J, key=lambda x: x[1]):
        t += a
        L = max(L, t - d)
        st.append(f"The job with deadline {d} finishes at {t}, so its lateness is {max(0, t-d)}.")
    return Q(f"One machine runs these jobs from time 0 without gaps, given as (length, deadline): {_js(J)}. The lateness of a job is its finish time minus its deadline, or 0 if it is not late. What is the smallest possible value of the largest lateness?", ansint(L), ["Run the jobs in order of deadline.", *st, f"The largest lateness is {L}."], marks=4)


@gen(30, "Prefix-free codes")
def prefix_mcq(r):
    def tree(k):
        c = ["0", "1"]
        while len(c) < k:
            x = c.pop(r.randrange(len(c)))
            c += [x + "0", x + "1"]
        return sorted(c, key=lambda s: (len(s), s))
    ok = lambda c: not any(a != b and b.startswith(a) for a in c for b in c)
    good, bad = tree(4), []
    for _ in range(80):
        b = tree(4)
        i = r.randrange(4)
        j = r.choice([x for x in range(4) if x != i])
        b[i] = b[j] + r.choice("01") if r.random() < .6 else (b[i][:-1] or "0")
        if len(set(b)) == 4 and not ok(b):
            s = _js(sorted(b, key=lambda s: (len(s), s)))
            if s not in bad:
                bad.append(s)
    sy = sorted(r.sample("ABCDEFGHJKLMNPQRSTUVWXYZ", 4))
    return mcq(r, f"A prefix-free code is needed for the symbols {_js(sy)}. Which set of four code words can be used?", _js(good), bad[:6], "In a prefix-free code no code word is the start of another one.")


@gen(30, "Greedy rules")
def greedy_rule_mcq(r):
    n = r.randint(20, 900)
    S = [(f"accept as many of {n} meeting requests as possible in one room", "Take the compatible request with the earliest finish time", ["Take the compatible request with the earliest start time", "Take the shortest compatible request", "Take the longest compatible request", "Take the compatible request with the latest finish time"]),
         (f"minimise the largest lateness of {n} jobs on one machine", "Run the job with the earliest deadline first", ["Run the shortest job first", "Run the longest job first", "Run the job with the latest deadline first"]),
         (f"minimise the average completion time of {n} jobs that are all ready at time 0 on one machine", "Run the shortest job first", ["Run the longest job first", "Run the job with the earliest deadline first", "Run the jobs in the order they were entered"]),
         (f"fill a bag with the most valuable mix of {n} kinds of powder", "Take the goods with the highest value per gram first", ["Take the goods with the highest total value first", "Take the lightest goods first", "Take the goods with the lowest value per gram first"]),
         (f"build a code of least total length for {n} symbols", "Join the two least frequent trees at each step", ["Join the two most frequent trees at each step", "Join the most and the least frequent trees at each step", "Join any two trees of equal size at each step"])]
    q, a, w = r.choice(S)
    return mcq(r, f"You need to {q}. Which greedy rule always gives an optimal result?", a, w, "An exchange argument proves this rule. Each of the others has a counterexample.")


# ------------------------------------------------------------ 31 dynamic programming
def _lcs(x, y):
    L = [[0] * (len(y) + 1) for _ in range(len(x) + 1)]
    for i in range(1, len(x) + 1):
        for j in range(1, len(y) + 1):
            L[i][j] = L[i - 1][j - 1] + 1 if x[i - 1] == y[j - 1] else max(L[i - 1][j], L[i][j - 1])
    return L


def _trace(x, y, L):
    i, j, o = len(x), len(y), ""
    while i and j:
        if x[i - 1] == y[j - 1]:
            o = x[i - 1] + o; i -= 1; j -= 1
        elif L[i - 1][j] >= L[i][j - 1]:
            i -= 1
        else:
            j -= 1
    return o


@gen(31, "Longest common subsequence")
def lcs_len(r):
    x, y = ("".join(r.choice("ABCD") for _ in range(r.randint(5, 7))) for _ in range(2))
    L = _lcs(x, y)
    return Q(f"What is the length of the longest common subsequence of `{x}` and `{y}`?", ansint(L[-1][-1]), ["Fill the table row by row: diagonal plus 1 when the characters match, otherwise the larger of the cells above and to the left.", *[f"Row {x[i-1]}: {_js(L[i][1:])}." for i in range(1, len(x) + 1)], f"The last entry is {L[-1][-1]} (one such subsequence is {_trace(x, y, L)})."], marks=4)


@gen(31, "Edit distance")
def edit_dist(r):
    W = ["stone", "atone", "store", "score", "plane", "plant", "slate", "steal", "table", "cable", "stable", "heart", "earth", "train", "brain", "rain", "grain", "print", "point", "paint", "graph", "grape", "grasp", "queue", "queen", "stack", "slack", "track", "trace", "space"]
    x, y = r.sample(W, 2)
    D = [[i + j if i * j == 0 else 0 for j in range(len(y) + 1)] for i in range(len(x) + 1)]
    for i in range(1, len(x) + 1):
        for j in range(1, len(y) + 1):
            D[i][j] = min(D[i - 1][j] + 1, D[i][j - 1] + 1, D[i - 1][j - 1] + (x[i - 1] != y[j - 1]))
    return Q(f"What is the edit distance between `{x}` and `{y}`? Insertions, deletions and substitutions of one character each cost 1.", ansint(D[-1][-1]), [f"The first row is {_js(D[0])}.", *[f"Row {x[i-1]}: {_js(D[i])}." for i in range(1, len(x) + 1)], f"The last entry is {D[-1][-1]}."], marks=4)


@gen(31, "Knapsack")
def knap01(r):
    n = r.randint(3, 4)
    it = [(r.randint(3, 20), r.randint(1, 6)) for _ in range(n)]
    W = r.randint(5, 9)
    if sum(w for _, w in it) <= W:
        return None
    b, st = [0] * (W + 1), []
    for k, (v, w) in enumerate(it):
        for c in range(W, w - 1, -1):
            b[c] = max(b[c], b[c - w] + v)
        st.append(f"After item {k+1}, the best values for capacities 0 to {W} are {_js(b)}.")
    return Q(f"A bag can carry {W} kg. The items, given as (value, weight in kg), are {_js(it)}. Each can be taken whole at most once. What is the greatest total value?", ansint(b[W]), st + [f"The greatest value is {b[W]}."], marks=4)


@gen(31, "Fewest coins")
def coin_dp(r):
    C = sorted({1, *r.sample(range(3, 10), 2)})
    A = r.randint(8, 18)
    F = _best_coins(C, A)
    if r.random() < .4:
        G = [1] + [0] * A
        for c in C:
            for a in range(c, A + 1):
                G[a] += G[a - c]
        st = []
        g = [1] + [0] * A
        for c in C:
            for a in range(c, A + 1):
                g[a] += g[a - c]
            st.append(f"With coins up to {c}, the numbers of ways for 0 to {A} are {_js(g)}.")
        return Q(f"In how many different ways can the amount {A} be made from coins of {_js(C)}? There are plenty of each coin, and the order does not matter.", ansint(G[A]), st + [f"There are {G[A]} ways."], marks=4)
    return Q(f"There are plenty of coins of {_js(C)}. What is the smallest number of coins that make {A}?", ansint(F[A]), ["Let F(a) be the fewest coins for amount a, with F(0) = 0.", f"F(a) = 1 + the smallest of F(a - c) over the coins c.", f"F(0) to F({A}) are {_js(F)}.", f"The answer is {F[A]}."], marks=4)


@gen(31, "Counting with recurrences")
def stairs(r):
    S = sorted(r.choice([(1, 2), (1, 3), (1, 2, 3), (2, 3), (1, 4), (1, 2, 4), (2, 3, 4)]))
    n = r.randint(6, 12)
    W = [1]
    for i in range(1, n + 1):
        W.append(sum(W[i - s] for s in S if s <= i))
    return Q(f"A robot climbs {n} stairs. Each move goes up by {' or '.join(map(str, S))} stairs. In how many different ways can it reach the top exactly? (The order of the moves matters.)", ansint(W[n]), [f"W(n) = " + " + ".join(f"W(n-{s})" for s in S) + ", with W(0) = 1 and W of a negative number equal to 0.", f"W(0) to W({n}) are {_js(W)}.", f"There are {W[n]} ways."], marks=3)


@gen(31, "Choosing with constraints")
def no_neighbours(r):
    a = [r.randint(1, 20) for _ in range(r.randint(5, 8))]
    B = [0, a[0]]
    for x in a[1:]:
        B.append(max(B[-1], B[-2] + x))
    return Q(f"Numbers are chosen from the list `{a}` so that no two chosen numbers are next to each other in the list. What is the largest possible sum?", ansint(B[-1]), ["Let B(i) be the best sum from the first i numbers. Then B(i) = max(B(i-1), B(i-2) + a_i).".replace("a_i", "number i"), f"B(0) to B({len(a)}) are {_js(B)}.", f"The largest sum is {B[-1]}."], marks=3)


@gen(31, "Weighted intervals")
def weighted_int(r):
    L = _reqs(r, r.randint(4, 5))
    if not L:
        return None
    L.sort(key=lambda x: x[1])
    v = [r.randint(1, 12) for _ in L]
    B, st = [0], []
    for i, (s, f) in enumerate(L):
        p = sum(g <= s for _, g in L[:i])
        B.append(max(B[-1], v[i] + B[p]))
        st.append(f"Request {i+1}: p = {p}, so B({i+1}) = max({B[-2]}, {v[i]} + {B[p]}) = {B[-1]}.")
    return Q(f"Requests are given as (start, finish) with a value: {', '.join(f'({s}, {f}) value {x}' for (s, f), x in zip(L, v))}. Chosen requests must not overlap, but one may start exactly when another ends. What is the largest total value?", ansint(B[-1]), ["The requests are in order of finish time. Let p be the number of earlier requests that finish by the start of this one.", *st, f"The largest value is {B[-1]}."], marks=4)


@gen(31, "Cost of dynamic programs")
def dp_cost_mcq(r):
    a, b = r.sample(["i", "j", "k", "a", "b", "c", "x", "y"], 2)
    dims, work = r.choice([(1, 0), (1, 1), (2, 0), (2, 1), (3, 0), (1, 2)])
    s = {1: f"`T[{a}]` for {a} from 1 to n", 2: f"`T[{a}][{b}]` for {a} and {b} from 1 to n", 3: "`T[p][q][s]` for p, q and s from 1 to n"}[dims]
    w = {0: "constant time", 1: "a scan of up to n other entries", 2: "a scan of up to n squared pairs"}[work]
    e = dims + work
    P = {1: r"$O(n)$", 2: r"$O(n^2)$", 3: r"$O(n^3)$", 4: r"$O(n^4)$", 5: r"$O(2^n)$"}
    return mcq(r, f"A dynamic program has subproblems {s}. Calculating each entry from earlier ones takes {w}. What is the total running time?", P[e], [P[i] for i in (e - 1, e + 1, 5, 4, 3, 2, 1) if i in P and i != e], "Multiply the number of subproblems by the work for each one.")


# ------------------------------------------------------------ 32 processes
@gen(32, "Fork")
def fork_count(r):
    k = r.randint(2, 5)
    kind = r.choice(["seq", "childonly", "parentonly", "mix"])
    if kind == "seq":
        src = "import os\n" + f"for i in range({k}):\n    os.fork()\nprint('x')"
        n, w = 2 ** k, f"Every process runs every fork, so the number doubles {k} times: 2^{k} = {2**k}."
    elif kind == "childonly":
        src = "import os\n" + f"for i in range({k}):\n    if os.fork() != 0:\n        break\nprint('x')"
        n, w = k + 1, f"Only the child goes on to the next fork, so each of the {k} forks adds one process: {k} + 1 = {k+1}."
    elif kind == "parentonly":
        src = "import os\n" + f"for i in range({k}):\n    if os.fork() == 0:\n        break\nprint('x')"
        n, w = k + 1, f"Only the original process goes on to the next fork, so {k} children are made: {k} + 1 = {k+1}."
    else:
        m = r.randint(1, 3)
        src = "import os\n" + f"for i in range({k}):\n    os.fork()\nif os.fork() == 0:\n    " + "\n    ".join(["os.fork()"] * m) + "\nprint('x')"
        n = 2 ** k * (1 + 2 ** m)
        w = f"The loop gives {2**k} processes. Each one then forks: the parent goes straight to the print and the child becomes 2^{m} = {2**m} processes. The total is {2**k} x (1 + {2**m}) = {n}."
    if r.random() < .5:
        return Q(code(src) + "All calls to fork succeed. How many times is x printed?", ansint(n), ["Count the processes that reach the print.", w], marks=3)
    return Q(code(src) + "All calls to fork succeed. How many new processes are created, not counting the original?", ansint(n - 1), ["Count all the processes first.", w, f"One is the original, so {n-1} are new."], marks=3)


@gen(32, "Fork and wait")
def fork_vars(r):
    x, a, b, c = r.randint(1, 20), r.randint(2, 9), r.randint(2, 9), r.randint(1, 9)
    op = r.choice(["+", "*", "-"])
    src = f"import os\nx = {x}\npid = os.fork()\nif pid == 0:\n    x = x {op} {a}\nelse:\n    os.wait()\n    x = x + {b}\nx = x + {c}\nprint(x)"
    ch, pa = eval(f"{x} {op} {a}") + c, x + b + c
    return Q(code(src) + "The fork succeeds. Give the two numbers in the order in which they appear on the screen, separated by a comma.", ansseq([ch, pa]), ["After the fork each process has its own copy of x.", f"The child calculates {x} {op} {a} + {c} = {ch}.", f"The parent waits for the child to end and then calculates {x} + {b} + {c} = {pa}.", f"The output is {ch}, then {pa}."], marks=3)


@gen(32, "Context switches")
def switch_cost(r):
    s, q = r.choice([1, 2, 3, 4, 5, 8, 10]), r.choice([50, 100, 200, 500, 1000, 2000, 4000])
    if r.random() < .5:
        v = 100 * s / (q + s)
        return Q(f"Each time slice lasts {q} microseconds and is followed by a context switch of {s} microseconds. Every slice is fully used. What percentage of the total time is spent on context switches?", ansnum(v, unit="percent"), [f"One period is {q} + {s} = {q+s} microseconds.", f"{s} / {q+s} x 100 = {fmt(v, 4)} percent."], marks=2)
    n = r.choice([20, 50, 100, 250, 400, 800])
    return Q(f"A system makes {n * 10} context switches per second, and each takes {s} microseconds. How many milliseconds of each second are spent on switching?", ansnum(n * 10 * s / 1000, unit="ms"), [f"{n*10} x {s} = {n*10*s} microseconds per second.", f"This is {n*10*s} / 1000 = {fmt(n*10*s/1000, 4)} ms."], marks=2)


@gen(32, "Process states")
def state_mcq(r):
    who = r.choice(["A web browser", "A text editor", "A backup program", "A game", "A music player", "A compiler", "A database server", "A photo editor"])
    S = [("is running when its time slice ends", "Running to ready", "It could still use the CPU, so it is ready and not blocked."),
         ("is running and asks for a block that must be read from the disk", "Running to blocked", "It cannot continue until the data arrives."),
         ("was waiting for the network, and the data has just arrived", "Blocked to ready", "It must still be chosen by the scheduler before it can run."),
         ("is at the front of the queue and is chosen by the scheduler", "Ready to running", "This change is called dispatch."),
         ("calls wait while its child process is still working", "Running to blocked", "It sleeps until the child ends."),
         ("is pre-empted because a more important process has become ready", "Running to ready", "It only lacks the CPU, so it goes back to ready.")]
    s, a, ex = r.choice(S)
    return mcq(r, f"{who} {s}. Which change of process state is this?", a, r.sample([x for x in ("Running to ready", "Running to blocked", "Blocked to ready", "Ready to running", "Blocked to running", "Ready to blocked") if x != a], 5), ex)


@gen(32, "System calls")
def read_calls(r):
    b = r.choice([1, 16, 64, 128, 512, 1024, 4096, 8192])
    B = r.randint(3, 900) * 1000 + r.randint(0, 999)
    n = -(-B // b)
    return Q(f"A program copies {B} bytes from a file with read system calls that each return up to {b} {'byte' if b == 1 else 'bytes'}, and each call fills the buffer except possibly the last. How many of these calls return data?", ansint(n), [f"Divide: {B} / {b} = {fmt(B/b, 7) if B % b else B//b}.", f"Round up to a whole number of calls: {n}."], marks=2)


@gen(32, "System calls")
def syscall_total(r):
    n, t, u = r.randrange(1000, 90000, 1000), r.choice([100, 150, 200, 250, 300, 400]), r.choice([10, 20, 50, 64, 100, 200])
    a, b = n * t / 1e6, n / u * t / 1e6
    return Q(f"A program writes {n} records. Each write system call has an overhead of {t} ns. With buffering, one call writes {u} records. How many milliseconds of overhead does buffering save?", ansnum(a - b, unit="ms"), [f"Without buffering: {n} x {t} ns = {fmt(a, 4)} ms.", f"With buffering there are {fmt(n/u, 6)} calls (counted as an average), which cost {fmt(b, 4)} ms.", f"The saving is {fmt(a-b, 4)} ms."], marks=3) if n % u == 0 else None


@gen(32, "Exit codes and wait")
def exit_codes(r):
    k = r.randint(3, 5)
    a, b = r.randint(2, 6), r.randint(1, 9)
    src = f"import os\ntotal = 0\nfor i in range({k}):\n    if os.fork() == 0:\n        os._exit(i * {a} + {b})\nfor i in range({k}):\n    pid, status = os.wait()\n    total += os.waitstatus_to_exitcode(status)\nprint(total)"
    c = [i * a + b for i in range(k)]
    return Q(code(src) + "All the forks succeed. What does the program print?", ansint(sum(c)), ["Each child leaves the loop at once by exiting, so only the parent goes on forking.", f"The exit codes are {_js(c)}.", "The parent collects each code once, in any order.", f"The sum is {sum(c)}."], marks=3)


# ------------------------------------------------------------ 33 scheduling
def _jobs(r, n, late):
    a = [0] + sorted(r.sample(range(1, 9), n - 1)) if late else [0] * n
    return [("ABCDE"[i], a[i], r.randint(1, 9)) for i in range(n)]


def _table(J, late):
    return " " + ", ".join(f"{n} (arrival {a}, burst {b})" if late else f"{n} (burst {b})" for n, a, b in J) + ". "


def _sched(J, pol, q=1):
    """returns timeline [(name, start, end)] ; ties: earlier arrival, then alphabetical"""
    left, t, tl, todo = {n: b for n, a, b in J}, 0, [], list(J)
    arr = {n: a for n, a, b in J}
    if pol == "RR":
        queue, i = [], 0
        while left:
            while i < len(J) and J[i][1] <= t:
                queue.append(J[i][0]); i += 1
            if not queue:
                t = J[i][1]
                continue
            n = queue.pop(0)
            d = min(q, left[n])
            tl.append((n, t, t + d))
            t += d
            left[n] -= d
            while i < len(J) and J[i][1] <= t:
                queue.append(J[i][0]); i += 1
            if left[n]:
                queue.append(n)
            else:
                del left[n]
        return tl
    while left:
        R = [n for n in left if arr[n] <= t]
        if not R:
            t += 1
            continue
        n = min(R, key=(lambda n: (arr[n], n)) if pol == "FCFS" else (lambda n: (left[n], arr[n], n)))
        d = 1 if pol == "SRTF" else left[n]
        if tl and tl[-1][0] == n and tl[-1][2] == t:
            tl[-1] = (n, tl[-1][1], t + d)
        else:
            tl.append((n, t, t + d))
        t += d
        left[n] -= d
        if not left[n]:
            del left[n]
    return tl


def _measure(J, tl, what):
    done = {n: e for n, s, e in tl}
    first = {}
    for n, s, e in tl:
        first.setdefault(n, s)
    M = {}
    for n, a, b in J:
        M[n] = {"turnaround": done[n] - a, "waiting": done[n] - a - b, "response": first[n] - a}[what]
    st = ["Timeline: " + ", ".join(f"{n} {s}-{e}" for n, s, e in tl) + ".", f"The {what} times are " + ", ".join(f"{n} {v}" for n, v in M.items()) + "."]
    v = sum(M.values()) / len(J)
    st.append(f"The average is {sum(M.values())} / {len(J)} = {fmt(v, 4)}.")
    return v, st


@gen(33, "FCFS and SJF")
def fcfs_sjf(r):
    late = r.random() < .5
    J = _jobs(r, r.randint(3, 5), late)
    pol = r.choice(["FCFS", "SJF"])
    tl = _sched(J, pol)
    what = r.choice(["turnaround", "waiting"])
    v, st = _measure(J, tl, what)
    nm = {"FCFS": "First come, first served", "SJF": "Non-pre-emptive shortest job first"}[pol]
    return Q(f"These jobs {'arrive at the times shown' if late else 'all arrive at time 0, in the order shown'}:" + _table(J, late) + f"{nm} is used, and context switches take no time. Ties go to the job that arrived first, then to alphabetical order. What is the average {what} time?", ansnum(v), st, marks=4)


@gen(33, "Shortest remaining time first")
def srtf_gen(r):
    J = _jobs(r, r.randint(3, 4), True)
    tl = _sched(J, "SRTF")
    if len(tl) == len(J):
        return None
    what = r.choice(["turnaround", "waiting"])
    v, st = _measure(J, tl, what)
    return Q("These jobs arrive at the times shown:" + _table(J, True) + f"Shortest remaining time first (pre-emptive) is used, and context switches take no time. Ties go to the job that arrived first. What is the average {what} time?", ansnum(v), st, marks=5)


@gen(33, "Round robin")
def rr_gen(r):
    late = r.random() < .35
    J, q = _jobs(r, r.randint(3, 4), late), r.randint(1, 3)
    if max(b for _, _, b in J) <= q:
        return None
    tl = _sched(J, "RR", q)
    intro = f"These jobs {'arrive at the times shown' if late else 'all arrive at time 0, in the order shown'}:" + _table(J, late) + f"Round robin is used with a quantum of {q}, and context switches take no time." + (" A job that arrives exactly when a quantum ends joins the queue before the job that was stopped." if late else "")
    if r.random() < .4:
        done = {n: e for n, s, e in tl}
        o = sorted(done, key=done.get)
        return Q(intro + " In what order do the jobs finish? Separate the names with commas.", ansseq(o), ["Timeline: " + ", ".join(f"{n} {s}-{e}" for n, s, e in tl) + ".", "The completion times are " + ", ".join(f"{n} {done[n]}" for n in sorted(done)) + ".", f"The order is {_js(o)}."], marks=4)
    what = r.choice(["turnaround", "response", "waiting"])
    v, st = _measure(J, tl, what)
    return Q(intro + f" What is the average {what} time?", ansnum(v), st, marks=5)


@gen(33, "Measuring schedules")
def one_job(r):
    a = r.randint(0, 20)
    f = a + r.randint(0, 9)
    b = r.randint(3, 12)
    d = f + b + r.randint(0, 12)
    what = r.choice(["turnaround", "response", "waiting"])
    v, w = {"turnaround": (d - a, f"Completion minus arrival: {d} - {a} = {d-a}."), "response": (f - a, f"First run minus arrival: {f} - {a} = {f-a}."), "waiting": (d - a - b, f"The turnaround is {d} - {a} = {d-a}. Subtract the CPU time: {d-a} - {b} = {d-a-b}.")}[what]
    return Q(f"A job arrives at time {a} ms, first runs at {f} ms and finishes at {d} ms. It needs {b} ms of CPU time and does no input or output. What is its {what} time in ms?", ansint(v), [f"Use the definition of {what} time.", w], marks=2)


@gen(33, "Predicting bursts")
def exp_avg(r):
    al, t0 = r.choice([0.5, 0.25, 0.75, 0.2, 0.8]), r.randint(4, 20)
    B = [r.randint(2, 24) for _ in range(r.randint(2, 3))]
    t, st = t0, ["Next estimate = alpha x last burst + (1 - alpha) x last estimate."]
    for b in B:
        n = al * b + (1 - al) * t
        st.append(f"{al} x {b} + {fmt(1-al)} x {fmt(t, 5)} = {fmt(n, 5)}.")
        t = n
    return Q(f"A scheduler predicts CPU bursts with an exponential average and alpha = {al}. The first estimate is {t0} ms, and the measured bursts are then {_js(B)} ms. What is the estimate for the next burst, in ms?", ansnum(t, unit="ms"), st, marks=3)


@gen(33, "Quantum and overhead")
def quantum_use(r):
    n, q, s = r.randint(3, 12), r.choice([2, 4, 5, 8, 10, 20, 50]), r.choice([0.1, 0.2, 0.5, 1])
    if r.random() < .5:
        v = (n - 1) * q + n * s
        return Q(f"{n} processes share one CPU by round robin with a quantum of {q} ms. Each switch from one process to the next takes {s} ms, and every process always uses its full quantum. How many milliseconds pass between the end of one turn of a process and the start of its next turn?", ansnum(v, unit="ms"), [f"The other {n-1} processes run for {n-1} x {q} = {(n-1)*q} ms.", f"There are {n} switches, which take {n} x {s} = {fmt(n*s, 4)} ms.", f"The total is {fmt(v, 4)} ms."], marks=3)
    v = 100 * q / (q + s)
    return Q(f"A round robin scheduler has a quantum of {q} ms and a context switch time of {s} ms. {n} CPU-bound processes always use their full quantum. What percentage of the time does the CPU do useful work?", ansnum(v, unit="percent"), [f"Each period of {q} + {s} = {fmt(q+s, 4)} ms has {q} ms of useful work.", f"{q} / {fmt(q+s, 4)} x 100 = {fmt(v, 4)} percent."], marks=2)


@gen(33, "Choosing a policy")
def policy_mcq(r):
    n = r.randint(5, 90)
    S = [(f"{n} jobs with known lengths all arrive at the same time, running jobs cannot be stopped, and the average turnaround time must be as small as possible", "Shortest job first", "An exchange argument shows that increasing order of length is optimal."),
         (f"{n} users type at terminals, and each should get a first response quickly", "Round robin", "Every process gets its first turn within one round."),
         (f"a server has {n} kinds of job of unknown length, and short interactive jobs should be favoured without starving the long ones", "Multi-level feedback queue", "It learns from past behaviour, and its priority boost prevents starvation."),
         (f"a printer runs {n} jobs strictly in order of arrival and each must be finished before the next starts", "First come, first served", "Jobs run to completion in order of arrival."),
         (f"jobs with known lengths arrive at different times, a job may be stopped at any moment at no cost, and the average turnaround time of {n} jobs must be minimal", "Shortest remaining time first", "SRTF is optimal when pre-emption is free and lengths are known.")]
    q, a, ex = r.choice(S)
    return mcq(r, f"Which scheduling policy fits best? The situation: {q}.", a, r.sample([s[1] for s in S if s[1] != a], 4), ex)


# ------------------------------------------------------------ 34 virtual memory
@gen(34, "Address translation")
def translate_hex(r):
    pt = dict(zip(range(8), r.sample(range(16), 8)))
    v, off = r.randrange(8), r.randrange(1, 4096)
    va, pa = v << 12 | off, pt[v] << 12 | off
    return Q(f"Pages are 4 KiB (4096 bytes). The page table maps pages 0 to 7 to frames {_js(f'0x{x:X}' for x in pt.values())} in that order. What is the physical address, in hex, for the virtual address 0x{va:04X}?", anshex(f"{pa:04X}"),
             ["4 KiB pages have a 12-bit offset, which is the last 3 hex digits.", f"The page number is {v} and the offset is 0x{off:03X}.", f"Page {v} is in frame 0x{pt[v]:X}.", f"The physical address is 0x{pa:04X}."], marks=3)


@gen(34, "Address translation")
def translate_dec(r):
    P = r.choice([100, 128, 256, 512, 1000, 1024, 2048])
    v, off, f = r.randint(1, 9), r.randrange(1, P), r.randint(1, 30)
    va = v * P + off
    if r.random() < .5:
        return Q(f"A system has pages of {P} bytes. Page {v} is stored in frame {f}. What is the physical address, in decimal, for the virtual address {va}?", ansint(f * P + off), [f"{va} divided by {P} is {v} remainder {off}, so it is page {v} with offset {off}.", f"The frame starts at {f} x {P} = {f*P}.", f"{f*P} + {off} = {f*P+off}."], marks=3)
    return Q(f"A system has pages of {P} bytes. What is the page offset of the virtual address {va}?", ansint(off), [f"The offset is the remainder when the address is divided by {P}.", f"{va} = {v} x {P} + {off}, so the offset is {off}."], marks=2)


@gen(34, "Page table size")
def table_size(r):
    n, p, e = r.choice([24, 28, 30, 32, 34, 36, 38, 40]), r.choice([10, 11, 12, 13, 14, 16]), r.choice([4, 8])
    ent = n - p
    b = 2 ** ent * e
    if b < 2 ** 20 or r.random() < .4:
        return Q(f"Virtual addresses have {n} bits and pages are {2**(p-10)} KiB (1 KiB = 1024 bytes). How many bits of the address are the virtual page number?", ansint(ent), [f"The page size is 2^{p} bytes, so the offset has {p} bits.", f"{n} - {p} = {ent} bits."], marks=2)
    m = b // 2 ** 20
    return Q(f"Virtual addresses have {n} bits, pages are {2**(p-10)} KiB and each page table entry takes {e} bytes. How large is a single-level page table, in MiB? (1 KiB = 1024 bytes, 1 MiB = 1024 KiB.)", ansint(m), [f"The offset has {p} bits, so there are 2^{ent} pages.", f"The table takes 2^{ent} x {e} = {b} bytes.", f"Divide by 2^20 = 1048576 to get {m} MiB."], marks=3)


@gen(34, "Effective access time")
def eat_tlb(r):
    t, m, h, k = r.choice([1, 2, 3, 5]), r.choice([50, 60, 80, 100, 120]), r.choice([80, 85, 90, 95, 98, 99]), r.choice([1, 1, 2, 3, 4])
    hit, miss = t + m, t + (k + 1) * m
    v = h / 100 * hit + (1 - h / 100) * miss
    return Q(f"A TLB lookup takes {t} ns and a memory access takes {m} ns. The page table has {k} {'level' if k == 1 else 'levels'}, each needing one memory access on a TLB miss. The TLB hit rate is {h}% and there are no page faults or data caches. What is the effective access time in ns?", ansnum(v, unit="ns", tol=0.003),
             [f"A hit costs {t} + {m} = {hit} ns.", f"A miss costs {t} + {k} x {m} + {m} = {miss} ns.", f"{h/100} x {hit} + {fmt(1-h/100)} x {miss} = {fmt(v, 4)} ns."], marks=3)


@gen(34, "Effective access time")
def eat_fault(r):
    m, F, N = r.choice([50, 80, 100, 200]), r.choice([1, 2, 4, 5, 8, 10]), r.choice([10000, 20000, 50000, 100000, 200000, 1000000])
    v = (1 - 1 / N) * m + F * 1e6 / N
    return Q(f"A memory access normally takes {m} ns. One access in {N} causes a page fault, which takes {F} ms to service in total. What is the effective access time in ns, to 3 significant figures?", ansnum(v, unit="ns"), [f"{F} ms = {F*10**6} ns.", f"Faults add {F*10**6} / {N} = {fmt(F*1e6/N, 4)} ns on average.", f"The rest add (1 - 1/{N}) x {m}, which is about {m} ns.", f"The total is about {fmt(v, 4)} ns."], marks=3)


def _faults(refs, k, pol):
    mem, n, st = [], 0, []
    for i, p in enumerate(refs):
        if p in mem:
            if pol == "LRU":
                mem.remove(p); mem.append(p)
            st.append(f"{p}: hit.")
            continue
        n += 1
        out = ""
        if len(mem) == k:
            fut = refs[i + 1:]
            v = mem[0] if pol != "OPT" else max(mem, key=lambda x: fut.index(x) if x in fut else 999)
            mem.remove(v)
            out = f", evict {v}"
        mem.append(p)
        st.append(f"{p}: fault{out}.")
    return n, st


@gen(34, "Page replacement", 2)
def page_faults(r):
    k, pol = r.choice([3, 3, 4]), r.choice(["FIFO", "LRU", "OPT"])
    refs = [r.randint(1, 6)]
    while len(refs) < r.choice([9, 10, 11, 12]):
        x = r.randint(1, 6)
        if x != refs[-1]:
            refs.append(x)
    if len(set(refs)) <= k:
        return None
    n, st = _faults(refs, k, pol)
    nm = {"FIFO": "first in, first out (FIFO)", "LRU": "least recently used (LRU)", "OPT": "the optimal policy (evict the page whose next use is furthest away or that is never used again)"}[pol]
    return Q(f"A process has {k} page frames, all empty at the start, and uses pages {_js(refs)} in this order. How many page faults occur with {nm}?", ansint(n), [" ".join(st[i:i + 4]) for i in range(0, len(st), 4)] + [f"There are {n} page faults."], marks=4)


@gen(34, "Multi-level page tables")
def level_index(r):
    a, b, c, off = r.randrange(0, 40), r.randrange(512), r.randrange(512), r.randrange(4096)
    va = a << 30 | b << 21 | c << 12 | off
    k = r.choice([1, 2, 3])
    v = [a, b, c][k - 1]
    s = f"{va:039b}"
    return Q(f"A 39-bit virtual address is split into three 9-bit indices (level 1 first, from the most significant end) and a 12-bit offset. For the address 0x{va:X}, what is the level {k} index in decimal?", ansint(v), [f"In binary: {s[:9]} {s[9:18]} {s[18:27]} {s[27:]}.", f"The level {k} index is {s[9*(k-1):9*k]}.", f"In decimal this is {v}."], marks=3)


@gen(34, "TLB")
def tlb_reach(r):
    n, p = r.choice([16, 32, 48, 64, 128, 256, 512, 1024, 1536]), r.choice([4, 8, 16, 64, 2048])
    return Q(f"A TLB has {n} entries and pages are {p} KiB. What is the TLB reach in KiB?", ansint(n * p), ["The reach is the number of entries times the page size.", f"{n} x {p} = {n*p} KiB."], marks=2)


@gen(34, "Events in virtual memory")
def vm_event_mcq(r):
    a = f"0x{r.randrange(0x1000, 0xFFFF):X}"
    S = [("the page is in memory but its translation is not in the TLB", "The page table is read and the TLB is updated", "This is a TLB miss, not a page fault."),
         ("the page is valid but has been moved to disk", "The kernel loads the page into a frame and the instruction runs again", "This is a page fault for a legal address."),
         ("the address is not in any region that belongs to the process", "The kernel sends the process a signal that normally ends it", "An illegal access is reported as SIGSEGV on Unix-like systems."),
         ("the process writes to a page shared by copy-on-write", "The kernel copies the page and the write is repeated", "The write traps because the shared page is marked read-only."),
         ("the translation is in the TLB and the access is allowed", "The physical address is formed at once and memory is accessed", "A TLB hit needs no help from the page table or the kernel.")]
    q, x, ex = r.choice(S)
    return mcq(r, f"A process uses the virtual address {a}. In this case {q}. What happens?", x, r.sample([s[1] for s in S if s[1] != x], 4), ex)


# ------------------------------------------------------------ 35 concurrency
@gen(35, "Semaphores")
def sem_trace(r):
    v0 = r.randint(1, 3)
    v, wait, hold, ops, st, k = v0, [], [], [], [], 1
    for _ in range(r.randint(6, 9)):
        if hold and r.random() < .42:
            x = r.choice(hold)
            hold.remove(x)
            ops.append(f"{x} release")
            if wait:
                y = wait.pop(0)
                hold.append(y)
                st.append(f"{x} releases and wakes {y}. The counter stays at 0.")
            else:
                v += 1
                st.append(f"{x} releases. The counter is {v}.")
        else:
            x = f"T{k}"
            k += 1
            ops.append(f"{x} acquire")
            if v:
                v -= 1
                hold.append(x)
                st.append(f"{x} passes. The counter is {v}.")
            else:
                wait.append(x)
                st.append(f"The counter is 0, so {x} waits.")
    q = f"A semaphore starts at {v0}. These calls happen in order: {', '.join(ops)}. A release wakes the thread that has waited longest, if there is one, and otherwise adds 1 to the counter."
    if r.random() < .5:
        return Q(q + " How many threads are waiting at the end?", ansint(len(wait)), st + [f"{len(wait)} threads are waiting."], marks=3)
    return Q(q + " What is the value of the counter at the end?", ansint(v), st + [f"The counter is {v}."], marks=3)


@gen(35, "Race conditions")
def lost_update(r):
    x0, a, b = r.randint(0, 50), r.randint(1, 20), r.randint(1, 20)
    sa, sb = r.choice([1, -1]), r.choice([1, 1, -1])
    seq = ["A"] * 2 + ["B"] * 2
    r.shuffle(seq)
    x, reg, cnt, ev, st = x0, {}, {"A": 0, "B": 0}, [], []
    d = {"A": sa * a, "B": sb * b}
    for t in seq:
        if cnt[t] == 0:
            reg[t] = x
            ev.append(f"{t} reads")
            st.append(f"{t} reads {x}.")
        else:
            x = reg[t] + d[t]
            ev.append(f"{t} writes")
            st.append(f"{t} writes {reg[t]} {'+' if d[t] > 0 else '-'} {abs(d[t])} = {x}.")
        cnt[t] += 1
    f = lambda t: f"`x {'+' if d[t] > 0 else '-'}= {abs(d[t])}`"
    return Q(f"The shared variable x is {x0}. Thread A runs {f('A')} and thread B runs {f('B')} without a lock. Each statement is a read of x followed by a write of the new value. The steps happen in this order: {', '.join(ev)}. What is the final value of x?", ansint(x), st + [f"The final value is {x}."], marks=3)


@gen(35, "Race conditions")
def race_values(r):
    x0, a, b = r.randint(0, 60), *r.sample(range(1, 30), 2)
    S = sorted({x0 + a + b, x0 + a, x0 + b})
    k = r.choice(["min", "max", "all"])
    q = f"The shared variable x is {x0}. Thread A runs `x += {a}` once and thread B runs `x += {b}` once, without a lock. Each statement is a read of x followed by a write."
    w = [f"If the statements do not overlap, x is {x0} + {a} + {b} = {x0+a+b}.", f"If both read {x0} and A writes last, x is {x0} + {a} = {x0+a}.", f"If both read {x0} and B writes last, x is {x0} + {b} = {x0+b}."]
    if k == "all":
        return Q(q + " List all the possible final values of x from smallest to largest, separated by commas.", ansseq(S), w + [f"The values are {_js(S)}."], marks=3)
    v = S[0] if k == "min" else S[-1]
    return Q(q + f" What is the {'smallest' if k == 'min' else 'largest'} possible final value of x?", ansint(v), w + [f"The {'smallest' if k == 'min' else 'largest'} is {v}."], marks=3)


@gen(35, "Interleavings")
def interleave(r):
    a, b = r.randint(2, 7), r.randint(2, 7)
    v = math.comb(a + b, a)
    return Q(f"Thread 1 runs {a} atomic steps and thread 2 runs {b} atomic steps. The steps of each thread stay in their own order. In how many different orders can all the steps be interleaved?", ansint(v), [f"There are {a+b} positions, and we choose {a} of them for thread 1.", f"{a+b}! / ({a}! x {b}!) = {v}."], marks=2)


@gen(35, "Deadlock")
def deadlock_min(r):
    n, k = r.randint(2, 9), r.randint(2, 6)
    v = n * (k - 1) + 1
    return Q(f"{n} threads share a pool of identical resources. Each thread needs {k} of them to finish and takes them one at a time, keeping the ones it has while it waits. Finished threads return everything. What is the smallest number of resources that makes deadlock impossible?", ansint(v), [f"The worst case is that every thread holds {k-1} and waits for one more.", f"That uses {n} x {k-1} = {n*(k-1)} resources.", f"One extra resource lets some thread finish, so {n*(k-1)} + 1 = {v}."], marks=3)


@gen(35, "Deadlock")
def wait_graph(r):
    n = r.randint(4, 6)
    T = [f"T{i+1}" for i in range(n)]
    r.shuffle(T)
    dead = r.random() < .6
    c = r.randint(2, n - 1) if dead else 0
    spare = r.random() < .5
    W = {}
    for i in range(c):
        W[T[i]] = T[(i + 1) % c]
    for i in range(c, n):
        if i == c and (not dead or spare):
            continue
        if i > 0:
            W[T[i]] = r.choice(T[:i] if not (dead and spare) else T[c:i])
    cyc = sorted(T[:c])
    show = ", ".join(f"{a} waits for {W[a]}" for a in sorted(W))
    free = [t for t in sorted(T) if t not in W]
    return Q(f"In a program with the threads {_js(sorted(T))}, {show}." + (f" {_js(free)} {'is' if len(free) == 1 else 'are'} not waiting." if free else "") + " How many threads are in a cycle of waiting? (Answer 0 if there is no deadlock.)", ansint(len(cyc)),
             ["Follow the waits from each thread and look for a cycle."] + ([f"The cycle contains {_js(cyc)}.", f"{len(cyc)} threads are in it."] if dead else [f"Every chain ends at {free[0]}, which can still run, so there is no cycle.", "The answer is 0."]), marks=3)


@gen(35, "Producer and consumer")
def buffer_state(r):
    B = r.randint(2, 5)
    n, st, ops, pw, cw = 0, [], [], 0, 0
    for _ in range(r.randint(7, 10)):
        o = r.choice("PPC")
        ops.append("put" if o == "P" else "get")
        if o == "P":
            if cw:
                cw -= 1
                st.append(f"put: a waiting consumer takes the item, so the buffer holds {n}.")
            elif n < B:
                n += 1
                st.append(f"put: the buffer holds {n}.")
            else:
                pw += 1
                st.append("put: the buffer is full, so this producer waits.")
        else:
            if n == 0:
                cw += 1
                st.append("get: the buffer is empty, so this consumer waits.")
            elif pw:
                pw -= 1
                st.append(f"get: an item is taken and a waiting producer adds one, so the buffer holds {n}.")
            else:
                n -= 1
                st.append(f"get: the buffer holds {n}.")
    return Q(f"A bounded buffer has room for {B} items and is empty at the start. These calls are made in order, each by a different thread: {', '.join(ops)}. A put waits while the buffer is full and a get waits while it is empty. Waiting threads finish as soon as they can. How many items are in the buffer at the end?", ansint(n), st + [f"The buffer holds {n}."], marks=3)


@gen(35, "Choosing a tool")
def sync_tool_mcq(r):
    n = r.randint(3, 60)
    A = ["A lock", f"A semaphore that starts at {n}", "A semaphore that starts at 0", "A condition variable with a while loop", "A fixed order for acquiring locks"]
    S = [(f"{n} threads all add to one shared total", A[0], "Each update is a critical section, so only one thread may be inside."),
         (f"at most {n} threads may use a pool of {n} database connections at once", A[1], "The counter is the number of free connections."),
         (f"thread B must not start its work until thread A has signalled once that {n} files are loaded", A[2], "B waits on the semaphore and A releases it. The signal is remembered if it comes first."),
         (f"a consumer must sleep until a list that is protected by a lock holds at least {n} items", A[3], "It waits while the condition is false and checks again after each wake-up."),
         (f"{n} threads each need two of several locks at once, and deadlock must be prevented", A[4], "A fixed order makes circular waiting impossible.")]
    q, a, ex = r.choice(S)
    return mcq(r, f"Which tool fits this need best: {q}?", a, r.sample([x for x in A if x != a], 4), ex)
