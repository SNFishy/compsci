"""Generators for chapters 13 to 18."""
from .core import *
import heapq, re as _re, sqlite3 as _sq


def _j(x):
    return ", ".join(map(str, x))


# ================================================================= 13 searching, sorting, Big-O
@gen(13, "Binary search")
def bs_steps(r):
    a = sorted(r.sample(range(2, 99), r.choice([9, 11, 13, 15])))
    t = r.choice(a)
    lo, hi, seen, w = 0, len(a) - 1, [], []
    while lo <= hi:
        m = (lo + hi) // 2
        seen.append(a[m])
        w.append(f"lo = {lo}, hi = {hi}, mid = {m}: compare with {a[m]}.")
        if a[m] == t: break
        if a[m] < t: lo = m + 1
        else: hi = m - 1
    return Q(f"A binary search looks for {t} in `{a}`, using `mid = (lo + hi) // 2`. List the values it compares with {t}, in order, separated by commas.",
             ansseq(seen), w + ["The values are " + _j(seen) + "."], marks=3)


@gen(13, "Binary search")
def bs_max(r):
    n = r.choice([r.randint(20, 999), r.randint(1000, 60000), 10 ** r.randint(3, 7)])
    k = n.bit_length()
    return Q(f"What is the greatest number of items that a binary search can compare with the target in a sorted list of {commas(n)} items?",
             ansint(k), [f"The worst case is $\\lfloor \\log_2 n \\rfloor + 1$ comparisons.", f"$2^{{{k-1}}} = {2**(k-1)}$ and $2^{{{k}}} = {2**k}$, so $\\lfloor \\log_2 {n} \\rfloor = {k-1}$.", f"The greatest number is {k-1} + 1 = {k}."], marks=2)


@gen(13, "Bubble sort")
def bubble_pass(r):
    a = r.sample(range(1, 60), r.randint(6, 8))
    k = r.randint(1, 3)
    b, w = a[:], []
    for p in range(k):
        for i in range(len(b) - 1 - p):
            if b[i] > b[i + 1]: b[i], b[i + 1] = b[i + 1], b[i]
        w.append(f"After pass {p+1}: {_j(b)}.")
    return Q(f"A bubble sort puts `{a}` in ascending order, working from left to right on each pass. Write the list after {k} complete pass{'es' if k > 1 else ''}.",
             ansseq(b), w + [f"The list is {_j(b)}."], marks=min(3, k + 1))


@gen(13, "Bubble sort")
def bubble_swaps(r):
    a = r.sample(range(1, 40), r.randint(5, 6))
    per = [sum(1 for x in a[i + 1:] if x < a[i]) for i in range(len(a))]
    return Q(f"How many swaps does a bubble sort make in total to put `{a}` in ascending order?", ansint(sum(per)),
             ["Each swap of neighbours fixes exactly one pair that is in the wrong order, so count those pairs.",
              "Smaller items to the right of each item: " + ", ".join(f"{x} has {c}" for x, c in zip(a, per)) + ".", f"The total is {sum(per)} swaps."], marks=3)


@gen(13, "Insertion sort")
def insertion_state(r):
    a = r.sample(range(1, 70), r.randint(6, 8))
    k = r.randint(3, 5)
    b = sorted(a[:k]) + a[k:]
    return Q(f"An insertion sort puts `{a}` in ascending order. It starts by treating the first item as sorted, and then inserts the second item, the third item, and so on. Write the whole list just after item number {k} has been inserted.",
             ansseq(b), [*[f"After inserting {a[i]}: {_j(sorted(a[:i+1]) + a[i+1:])}." for i in range(1, k)], f"The list is {_j(b)}."], marks=3)


@gen(13, "Merge sort")
def merge_comp(r):
    vals = r.sample(range(1, 80), r.randint(6, 8))
    c = len(vals) // 2
    x, y = sorted(vals[:c]), sorted(vals[c:])
    i = j = n = 0
    w = []
    while i < len(x) and j < len(y):
        n += 1
        if x[i] <= y[j]: w.append(f"Compare {x[i]} and {y[j]}: take {x[i]}."); i += 1
        else: w.append(f"Compare {x[i]} and {y[j]}: take {y[j]}."); j += 1
    return Q(f"Merge sort merges the sorted lists `{x}` and `{y}` by comparing the front items. When one list is empty, the rest of the other is copied without comparing. How many comparisons are made?",
             ansint(n), w + [f"One list is now empty, so {n} comparisons were made."], marks=3)


@gen(13, "Quick sort")
def quick_part(r):
    a = r.sample(range(1, 90), r.randint(7, 9))
    p = a[0]
    s, l = [x for x in a[1:] if x < p], [x for x in a[1:] if x > p]
    if not s or not l: return None
    b = s + [p] + l
    return Q(f"A quick sort uses the first item of `{a}` as the pivot. The items smaller than the pivot are placed before it and the larger items after it, and each part keeps its original order. Write the list after this one partition step.",
             ansseq(b), [f"The pivot is {p}.", f"Smaller items: {_j(s)}.", f"Larger items: {_j(l)}.", f"The list is {_j(b)}."], marks=3)


@gen(13, "Big-O")
def scale_time(r):
    name, f, tex = r.choice([("O(n)", lambda k: k, "k"), ("O(n^2)", lambda k: k * k, "k^2"), ("O(n^3)", lambda k: k ** 3, "k^3")])
    k = r.choice([2, 3, 4, 5, 10])
    n, t = r.choice([500, 1000, 2000, 4000]), r.randint(2, 30)
    v = t * f(k)
    return Q(f"An algorithm has time complexity ${name}$ and takes {t} ms for {n} items. Assume that the time is exactly proportional to the function in the Big-O. How many milliseconds does it take for {n*k} items?",
             ansint(v), [f"The input is {k} times as large.", f"The time is multiplied by ${tex}$ with $k = {k}$, which is {f(k)}.", f"The time is {t} × {f(k)} = {v} ms."], marks=2)


@gen(13, "Big-O")
def loop_count(r):
    n, k = r.randint(5, 12), r.randint(2, 4)
    kind = r.randrange(3)
    if kind == 0:
        s = f"count = 0\nfor i in range({n}):\n    for j in range(i):\n        count += 1\nprint(count)"
        w = [f"The inner loop runs 0, 1, 2, ..., {n-1} times.", f"The total is {n} × {n-1} ÷ 2."]
    elif kind == 1:
        s = f"count = 0\nfor i in range({n}):\n    for j in range({k}):\n        count += 1\n    count += 1\nprint(count)"
        w = [f"Each time round the outer loop adds {k} + 1 = {k+1}.", f"The outer loop runs {n} times."]
    else:
        m = r.randint(20, 900)
        s = f"count = 0\nn = {m}\nwhile n > 1:\n    n = n // 2\n    count += 1\nprint(count)"
        seq = [m]
        while seq[-1] > 1: seq.append(seq[-1] // 2)
        w = [f"n takes the values {_j(seq)}.", "count goes up by 1 for each halving."]
    o = run(s)
    return Q("What does this program print?" + code(s), ansint(int(o)), w + [f"It prints {o}."], marks=2)


@gen(13, "Big-O")
def bigo_mcq(r):
    v, u = r.choice(["i", "a", "p", "row"]), r.choice(["j", "b", "q", "col"])
    d = r.choice([2, 3, 4])
    opt = [
        (f"for {v} in range(n):\n    for {u} in range(n):\n        total += {v} * {u}", "$O(n^2)$", "Two nested loops of n steps multiply."),
        (f"for {v} in range(n):\n    total += {v}\nfor {u} in range(n):\n    total -= {u}", "$O(n)$", "Loops one after the other add: 2n steps."),
        (f"while n > 1:\n    n = n // {d}\n    total += 1", "$O(\\log n)$", f"n is divided by {d} each time."),
        (f"for {v} in range(n):\n    k = n\n    while k > 1:\n        k = k // {d}\n        total += 1", "$O(n \\log n)$", "A logarithmic loop is run n times."),
        (f"for {v} in range({d * 100}):\n    total += {v} * n", "$O(1)$", "The number of steps does not depend on n."),
        (f"for {v} in range(n):\n    for {u} in range({d * 5}):\n        total += {v}", "$O(n)$", "The inner loop runs a fixed number of times."),
    ]
    s, a, e = r.choice(opt)
    return mcq(r, "What is the time complexity of this code in terms of n?" + code(s), a, r.sample([x for x in ["$O(1)$", "$O(\\log n)$", "$O(n)$", "$O(n \\log n)$", "$O(n^2)$", "$O(2^n)$"] if x != a], 4), e)


# ================================================================= 14 trees and graphs
def _bst(vals):
    T = {}
    for v in vals:
        T[v] = [None, None]
        if len(T) == 1: root = v; continue
        c = root
        while True:
            s = 0 if v < c else 1
            if T[c][s] is None: T[c][s] = v; break
            c = T[c][s]
    return root, T


def _trav(T, v, o):
    if v is None: return []
    L, R = _trav(T, T[v][0], o), _trav(T, T[v][1], o)
    return [v] + L + R if o == "pre" else L + [v] + R if o == "in" else L + R + [v]


def _kids(T):
    return "; ".join(f"{v} has " + " and ".join(x for x in [f"left child {c[0]}" if c[0] is not None else "", f"right child {c[1]}" if c[1] is not None else ""] if x) for v, c in T.items() if c != [None, None])


@gen(14, "Tree traversals", 2)
def bst_traverse(r):
    a = r.sample(range(5, 95), r.randint(6, 8))
    root, T = _bst(a)
    o = r.choice(["pre", "post", "post"])
    t = _trav(T, root, o)
    return Q(f"The values {_j(a)} are inserted into an empty binary search tree in that order. Give the {o}-order traversal of the tree.", ansseq(t),
             [f"The root is {root}.", _kids(T) + ".", {"pre": "Pre-order visits node, left, right.", "post": "Post-order visits left, right, node."}[o], f"The traversal is {_j(t)}."], marks=4)


@gen(14, "Tree traversals")
def tree_letters(r):
    L = r.sample("ABCDEFGHJKLMNPRSTW", r.choice([5, 6, 7]))
    T = {x: [None, None] for x in L}
    for i, x in enumerate(L):
        for s in (0, 1):
            if 2 * i + 1 + s < len(L): T[x][s] = L[2 * i + 1 + s]
    o = r.choice(["pre", "in", "post"])
    t = _trav(T, L[0], o)
    rule = {"pre": "node, left, right", "in": "left, node, right", "post": "left, right, node"}[o]
    return Q(f"A binary tree has root {L[0]}. In the tree, {_kids(T)}. Give the {o}-order traversal.", ansseq(t),
             [f"The {o}-order rule is {rule}.", f"Left subtree: {_j(_trav(T, T[L[0]][0], o))}.", f"Right subtree: {_j(_trav(T, T[L[0]][1], o))}.", f"Put the root in its place: {_j(t)}."], marks=3)


@gen(14, "Binary search trees")
def bst_compare(r):
    a = r.sample(range(5, 95), r.randint(7, 9))
    root, T = _bst(a)
    t = r.choice(a[3:])
    path, c = [root], root
    while c != t: c = T[c][0 if t < c else 1]; path.append(c)
    return Q(f"The values {_j(a)} are inserted into an empty binary search tree in that order. List the values that are compared with {t} when the tree is searched for {t}, starting at the root and ending with {t}.",
             ansseq(path), [f"The root is {root}.", *[f"{t} is {'less' if t < p else 'more'} than {p}: go {'left' if t < p else 'right'}." for p in path[:-1]], f"The values are {_j(path)}."], marks=3)


def _graph(r, n=5, extra=3):
    V = list("ABCDEFG"[:n])
    E = {}
    for i in range(1, n): E[(V[r.randrange(i)], V[i])] = r.randint(1, 12)
    pairs = [(a, b) for i, a in enumerate(V) for b in V[i + 1:] if (a, b) not in E]
    for p in r.sample(pairs, extra): E[p] = r.randint(1, 15)
    G = {v: {} for v in V}
    for (a, b), w in sorted(E.items()): G[a][b] = w; G[b][a] = w
    return V, dict(sorted(E.items())), G


def _dij(G, s):
    d, prev, done, w = {v: float("inf") for v in G}, {}, [], []
    d[s] = 0
    while len(done) < len(G):
        u = min((v for v in G if v not in done), key=lambda v: d[v])
        done.append(u)
        ch = []
        for v, x in G[u].items():
            if v not in done and d[u] + x < d[v]: d[v] = d[u] + x; prev[v] = u; ch.append(f"{v} = {d[v]}")
        w.append(f"Visit {u} ({d[u]})" + (": " + ", ".join(ch) + "." if ch else ": no change."))
    return d, prev, done, w


@gen(14, "Dijkstra's algorithm")
def dij_dist(r):
    V, E, G = _graph(r, r.choice([5, 6]), r.choice([3, 4]))
    d, prev, done, w = _dij(G, "A")
    t = max(V[1:], key=lambda v: (v in prev and prev[v] != "A", d[v]))
    es = ", ".join(f"{a}-{b} {x}" for (a, b), x in E.items())
    return Q(f"A graph has these undirected edges with weights: {es}. Use Dijkstra's algorithm to find the length of the shortest path from A to {t}.", ansint(d[t]),
             w + [f"The shortest distance to {t} is {d[t]}."], marks=4)


@gen(14, "Dijkstra's algorithm")
def dij_order(r):
    V, E, G = _graph(r, 5, r.choice([2, 3, 4]))
    d, prev, done, w = _dij(G, "A")
    if len(set(d.values())) < len(d): return None
    es = ", ".join(f"{a}-{b} {x}" for (a, b), x in E.items())
    return Q(f"A graph has these undirected edges with weights: {es}. In which order does Dijkstra's algorithm visit the vertices when it starts at A? Include A.", ansseq(done),
             w + [f"The order is {_j(done)}."], marks=3)


@gen(14, "Graph traversals")
def bfs_dfs(r):
    V, E, G = _graph(r, 6, r.choice([2, 3]))
    N = {v: sorted(G[v]) for v in V}
    s = r.choice(V)
    kind = r.choice(["breadth", "depth"])
    seen = []
    if kind == "breadth":
        seen, q, w = [s], [s], []
        while q:
            u = q.pop(0)
            new = [x for x in N[u] if x not in seen]
            seen += new; q += new
            w.append(f"Take {u} from the queue: " + (f"add {_j(new)}." if new else "nothing new."))
    else:
        def go(u):
            seen.append(u)
            for x in N[u]:
                if x not in seen: go(x)
        go(s)
        w = ["Go to the first unvisited neighbour each time, and backtrack when there is none."] + [f"Visit {x}." for x in seen]
    al = "; ".join(f"{v}: {_j(N[v])}" for v in V)
    return Q(f"An undirected graph has this adjacency list. {al}. Give the order in which a {kind}-first traversal starting at {s} visits the vertices. Neighbours are taken in alphabetical order.", ansseq(seen),
             w + [f"The order is {_j(seen)}."], marks=3)


@gen(14, "The A* algorithm")
def astar_next(r):
    L = r.sample("PQRSTUVW", 4)
    g = [r.randint(1, 15) for _ in L]
    h = [r.randint(1, 15) for _ in L]
    f = [x + y for x, y in zip(g, h)]
    if f.count(min(f)) > 1: return None
    b = L[f.index(min(f))]
    if b == L[g.index(min(g))] and r.random() < .7: return None
    return Q("In an A* search the open vertices are " + ", ".join(f"{v} (g = {x}, h = {y})" for v, x, y in zip(L, g, h)) + ". Which vertex is expanded next?", anstext(b),
             ["A* uses f = g + h.", ", ".join(f"f({v}) = {x}" for v, x in zip(L, f)) + ".", f"The smallest f belongs to {b}."], marks=2)


@gen(14, "Graphs")
def matrix_count(r):
    n = r.randint(5, 60)
    m = r.randint(n - 1, n * (n - 1) // 2)
    k = r.randrange(3)
    if k == 0:
        return Q(f"A simple undirected graph has {n} vertices and {m} edges, with no loops. It is stored as a full adjacency matrix that holds 1 for an edge and 0 for no edge. How many entries of the matrix are 0?", ansint(n * n - 2 * m),
                 [f"The matrix has {n} × {n} = {n*n} entries.", f"Each edge gives two 1s, so there are {2*m} ones.", f"The number of 0s is {n*n} - {2*m} = {n*n-2*m}."], marks=3)
    if k == 1:
        return Q(f"A connected undirected graph has {n} vertices and {m} edges. How many edges must be removed to leave a tree that still joins all the vertices?", ansint(m - n + 1),
                 [f"A tree with {n} vertices has {n-1} edges.", f"Remove {m} - {n-1} = {m-n+1} edges."], marks=2)
    return Q(f"What is the largest number of edges that a simple undirected graph with {n} vertices can have?", ansint(n * (n - 1) // 2),
             [f"Each of the {n} vertices can join {n-1} others.", "Each edge is counted twice, so divide by 2.", f"The number is {n} × {n-1} ÷ 2 = {n*(n-1)//2}."], marks=2)


@gen(14, "Tree traversals")
def trav_mcq(r):
    a = r.sample(range(5, 60), 5)
    root, T = _bst(a)
    P = {o: _j(_trav(T, root, o)) for o in ("pre", "in", "post")}
    o = r.choice(["pre", "in", "post"])
    rev = _j(_trav(T, root, "pre")[::-1])
    return mcq(r, f"The values {_j(a)} are inserted into an empty binary search tree in that order. Which is the {o}-order traversal?", P[o],
               [P[x] for x in P if x != o] + [rev, _j(a), _j(sorted(a, reverse=True)), _j(a[::-1])], f"In-order gives sorted order. Pre-order starts with the root {root}, and post-order ends with it.")


# ================================================================= 15 networks
def _ip(v):
    return ".".join(str(v >> s & 255) for s in (24, 16, 8, 0))


def _mask(p):
    return (0xFFFFFFFF << (32 - p)) & 0xFFFFFFFF


def _rip(r):
    a, b = r.choice([(192, 168), (10, r.randint(0, 255)), (172, r.randint(16, 31))])
    return (a << 24) | (b << 16) | (r.randint(0, 255) << 8) | r.randint(1, 254)


def _last(ip, p):
    i = (p - 1) // 8
    s = 24 - 8 * i
    a, m = ip >> s & 255, _mask(p) >> s & 255
    return f"Byte {i+1}: {a} is {a:08b} and {m} is {m:08b}. AND gives {a & m:08b} = {a & m}."


@gen(15, "Subnet masks", 2)
def net_id(r):
    p, ip = r.choice([18, 20, 21, 22, 23, 25, 26, 27, 28]), _rip(r)
    n = _ip(ip & _mask(p))
    return Q(f"A device has IP address {_ip(ip)} and subnet mask {_ip(_mask(p))}. What is its network identifier (network address)?", ansstr(n),
             ["Do a bitwise AND of the address and the mask. A mask byte of 255 keeps the byte and 0 clears it.", _last(ip, p), f"The network identifier is {n}."], marks=3)


@gen(15, "Subnet masks")
def host_count(r):
    p = r.randint(17, 30)
    v = 2 ** (32 - p) - 2
    how = r.choice([f"the subnet mask {_ip(_mask(p))}", f"a /{p} prefix"])
    return Q(f"An IPv4 subnet uses {how}. How many addresses can be given to devices? The network and broadcast addresses cannot be used.", ansint(v),
             [f"There are {p} network bits, so 32 - {p} = {32-p} host bits.", f"$2^{{{32-p}}} = {2**(32-p)}$ addresses in all.", f"Subtract 2: {v}."], marks=3)


@gen(15, "Subnet masks")
def broadcast(r):
    p, ip = r.choice([20, 22, 23, 25, 26, 27, 28, 29]), _rip(r)
    n = ip & _mask(p)
    b = _ip(n | (~_mask(p) & 0xFFFFFFFF))
    return Q(f"What is the broadcast address of the subnet that contains {_ip(ip)} with mask {_ip(_mask(p))}? The broadcast address has every host bit set to 1.", ansstr(b),
             [_last(ip, p), f"The network address is {_ip(n)}.", f"There are {32-p} host bits. Set them all to 1.", f"The broadcast address is {b}."], marks=3)


@gen(15, "Subnet masks")
def same_subnet(r):
    p = r.choice([25, 26, 27, 28])
    ip = _rip(r)
    n, size = ip & _mask(p), 2 ** (32 - p)
    base = ip & 0xFFFFFF00
    inside = [base | x for x in range(1, 255) if (base | x) & _mask(p) == n and (base | x) not in (ip, n, n + size - 1)]
    out = [base | x for x in range(1, 255) if (base | x) & _mask(p) != n and 0 < (x % size) < size - 1]
    return mcq(r, f"A device has address {_ip(ip)} and subnet mask {_ip(_mask(p))}. Which address is on the same subnet?", _ip(r.choice(inside)), [_ip(x) for x in r.sample(out, 4)],
               f"The network identifier is {_ip(n)}, so the subnet runs from {_ip(n)} to {_ip(n + size - 1)}.")


@gen(15, "Transmission")
def send_time(r):
    mb, rate = r.randint(2, 90), r.choice([4, 5, 8, 10, 16, 20, 25, 40, 50, 80, 100])
    t = mb * 8 / rate
    return Q(f"How many seconds does it take to send a {mb} MB file over a {rate} Mbit/s link? Use 1 MB = 1,000,000 bytes and 1 Mbit = 1,000,000 bits, and ignore latency and overheads.", ansnum(t, unit="s"),
             [f"{mb} MB × 8 = {mb*8} Mbit.", f"Time = {mb*8} ÷ {rate}.", f"The time is {fmt(t, 4)} s."], marks=2)


@gen(15, "Transmission")
def baud(r):
    k, b = r.randint(2, 6), r.choice([600, 1200, 2400, 4800, 9600, 1000, 2500, 5000])
    if r.random() < .5:
        return Q(f"A signal can take {2**k} different levels and changes {b} times a second. What is the bit rate in bits per second?", ansint(k * b),
                 [f"$\\log_2 {2**k} = {k}$, so each signal change carries {k} bits.", f"The bit rate is {b} × {k} = {k*b} bits per second."], marks=2)
    return Q(f"A link has a bit rate of {k*b} bits per second and a baud rate of {b}. How many different signal levels does it use?", ansint(2 ** k),
             [f"Bits per signal change: {k*b} ÷ {b} = {k}.", f"The number of levels is $2^{k} = {2**k}$."], marks=2)


@gen(15, "Packets")
def packets(r):
    pay, head = r.choice([500, 1000, 1200, 1400, 1460]), r.choice([20, 40, 60])
    size = r.randint(3000, 90000)
    n = -(-size // pay)
    if r.random() < .5:
        return Q(f"A {commas(size)}-byte message is split into packets that each hold at most {pay} bytes of data. How many packets are needed?", ansint(n),
                 [f"{size} ÷ {pay} = {size/pay:.3f}.", f"Round up, because the last packet may be only partly full: {n}."], marks=2)
    return Q(f"A {commas(size)}-byte message is split into packets. Each holds at most {pay} bytes of data and has a {head}-byte header. How many bytes are sent in total?", ansint(size + n * head),
             [f"Number of packets: {size} ÷ {pay}, rounded up, is {n}.", f"Headers: {n} × {head} = {n*head} bytes.", f"Total: {size} + {n*head} = {size+n*head} bytes."], marks=3)


@gen(15, "Port numbers")
def port_q(r):
    P = {"HTTP": 80, "HTTPS": 443, "SSH": 22, "SMTP": 25, "POP3": 110, "FTP (control)": 21}
    k = r.choice(list(P))
    ip, c = _ip(_rip(r)), r.randint(49152, 65535)
    return Q(f"A client at {ip} uses client port {c} to connect to a server that offers {k} on its well-known port. What is the destination port number in the client's segments?", ansint(P[k]),
             ["The client port is temporary and identifies the client program.", "The destination is the server's well-known port.", f"{k} uses port {P[k]}."], marks=1)


@gen(15, "PageRank (OCR)")
def pagerank(r):
    k = r.randint(2, 3)
    pr, c = [r.choice([0.5, 1, 1.5, 2, 0.8, 1.2]) for _ in range(k)], [r.randint(1, 5) for _ in range(k)]
    s = sum(a / b for a, b in zip(pr, c))
    v = 0.15 + 0.85 * s
    return Q("Page A is linked to by " + ", ".join(f"T{i+1} (PageRank {pr[i]}, {c[i]} outgoing link{'s' if c[i] > 1 else ''})" for i in range(k)) + ". Use $PR(A) = (1 - d) + d \\sum PR(T_i)/C(T_i)$ with $d = 0.85$ to find the PageRank of A to 3 significant figures.",
             ansnum(v), ["Sum of the shares: " + " + ".join(f"{a} ÷ {b}" for a, b in zip(pr, c)) + f" = {s:.4f}.", f"PR(A) = 0.15 + 0.85 × {s:.4f}.", f"PR(A) = {fmt(v, 4)}."], marks=3)


@gen(15, "TCP/IP stack")
def layer_mcq(r):
    D = {"Application": ["creates an HTTP request for a web page", "uses SMTP to send an email", "uses DNS to look up a domain name", "provides the file transfer protocol FTP"],
         "Transport": ["adds source and destination port numbers", "splits the data into numbered segments", "asks for a lost segment to be sent again", "sets up the TCP connection between two programs"],
         "Network": ["adds source and destination IP addresses", "routes packets between different networks", "carries the IP protocol"],
         "Link": ["adds MAC addresses to make a frame", "controls access to the physical cable or radio channel", "sends Ethernet frames"]}
    l = r.choice(list(D))
    t = r.choice(D[l])
    return mcq(r, f"Which layer of the TCP/IP stack {t}?", l, [x for x in D if x != l], f"This is a job of the {l.lower()} layer.")


# ================================================================= 16 databases
_N = ["Amir", "Beth", "Cara", "Dev", "Ella", "Finn", "Gita", "Hugo", "Iris", "Jude", "Kofi", "Lena"]
_T = ["Leeds", "York", "Bath", "Derby"]


def _tab(name, cols, rows):
    W = [max(len(str(x)) for x in [c, *[q[i] for q in rows]]) for i, c in enumerate(cols)]
    L = lambda q: "  ".join(str(x).ljust(w) for x, w in zip(q, W)).rstrip()
    return name + "\n" + L(cols) + "\n" + "\n".join(L(q) for q in rows)


def _db(tabs):
    db = _sq.connect(":memory:")
    for n, c, rows in tabs:
        db.execute(f"CREATE TABLE {n} ({', '.join(c)})")
        db.executemany(f"INSERT INTO {n} VALUES ({', '.join('?' * len(c))})", rows)
    return db


def _people(r, n=6):
    ages, names = r.sample(range(16, 70), n), r.sample(_N, n)
    return [(i + 1, names[i], r.choice(_T[:3]), ages[i]) for i in range(n)]


@gen(16, "SQL queries", 2)
def sql_select(r):
    rows = _people(r)
    x = r.randint(25, 50)
    op, d, t = r.choice([">", "<"]), r.choice(["", " DESC"]), r.choice(_T[:3])
    cond = r.choice([f"Age {op} {x}", f"Town = '{t}'", f"Town <> '{t}'", f"Age {op} {x} AND Town <> '{t}'", f"Age {op} {x} OR Town = '{t}'"])
    order = r.choice(["Age", "Name"])
    q = f"SELECT Name FROM Member\nWHERE {cond}\nORDER BY {order}{d};"
    C = ["ID", "Name", "Town", "Age"]
    res = [a[0] for a in _db([("Member", C, rows)]).execute(q)]
    if not 2 <= len(res) <= 5: return None
    keep = [q2[1] for q2 in rows if q2[1] in res]
    return Q("List the names that this query returns, in order." + code(_tab("Member", C, rows), "text") + code(q, "sql"), ansseq(res),
             [f"The WHERE clause keeps: {_j(keep)}.", f"Sort by {order} in {'descending' if d else 'ascending'} order.", f"The result is {_j(res)}."], marks=3)


@gen(16, "SQL queries")
def sql_agg(r):
    rows = _people(r, 7)
    fn, t = r.choice(["COUNT(*)", "SUM(Age)", "MAX(Age)", "MIN(Age)"]), r.choice(_T[:3])
    neg = r.choice(["=", "<>"])
    q = f"SELECT {fn} FROM Member\nWHERE Town {neg} '{t}';"
    C = ["ID", "Name", "Town", "Age"]
    v = _db([("Member", C, rows)]).execute(q).fetchone()[0]
    if not v: return None
    ks = [x[3] for x in rows if (x[2] == t) == (neg == "=")]
    return Q("What number does this query return?" + code(_tab("Member", C, rows), "text") + code(q, "sql"), ansint(v),
             [f"Rows with Town {neg} {t} have ages {_j(ks)}.", {"C": "COUNT counts the rows.", "S": "SUM adds the ages.", "M": "MAX and MIN pick out one of the ages."}[fn[0]], f"The result is {v}."], marks=2)


@gen(16, "Joining tables")
def sql_join(r):
    n = r.randint(3, 4)
    cu = [(i + 1, x) for i, x in enumerate(r.sample(_N, n))]
    tot = r.sample(range(5, 90), 6)
    od = [(20 + i, r.randint(1, n), tot[i]) for i in range(6)]
    x = r.randint(15, 45)
    q = f"SELECT Name, Total FROM Customer, Orders\nWHERE Customer.CustID = Orders.CustID\nAND Total > {x};"
    db = _db([("Customer", ["CustID", "Name"], cu), ("Orders", ["OrderID", "CustID", "Total"], od)])
    tb = code(_tab("Customer", ["CustID", "Name"], cu) + "\n\n" + _tab("Orders", ["OrderID", "CustID", "Total"], od), "text")
    if r.random() < .5:
        v = len(db.execute(q).fetchall())
        return Q("How many rows does this query return?" + tb + code(q, "sql"), ansint(v),
                 ["Every order matches exactly one customer, so the join gives one row for each order.", f"Keep the orders with Total more than {x}: " + (_j(o[0] for o in od if o[2] > x) or "none") + ".", f"The query returns {v} rows."], marks=2)
    c = r.choice(cu)
    v = sum(o[2] for o in od if o[1] == c[0])
    if not v: return None
    q = f"SELECT SUM(Total) FROM Customer, Orders\nWHERE Customer.CustID = Orders.CustID\nAND Name = '{c[1]}';"
    return Q("What number does this query return?" + tb + code(q, "sql"), ansint(db.execute(q).fetchone()[0]),
             [f"{c[1]} has CustID {c[0]}.", f"Totals of orders with CustID {c[0]}: {_j(o[2] for o in od if o[1] == c[0])}.", f"The sum is {v}."], marks=3)


@gen(16, "Joining tables")
def cartesian(r):
    a, b = r.randint(4, 60), r.randint(5, 90)
    A, B = r.choice([("Student", "Course"), ("Film", "Cinema"), ("Artist", "Song"), ("Driver", "Van")])
    if r.random() < .5:
        return Q(f"{A} has {a} rows and {B} has {b} rows. How many rows does `SELECT * FROM {A}, {B}` return?", ansint(a * b),
                 ["There is no join condition, so every row is paired with every row of the other table.", f"{a} × {b} = {a*b} rows."], marks=2)
    return Q(f"{A} has {a} rows and {B} has {b} rows. Each row of {B} has a foreign key that matches exactly one row of {A}. How many rows does the join of the two tables on that key return?", ansint(b),
             [f"Each of the {b} rows of {B} matches exactly one row of {A}.", f"So the join has {b} rows, one for each row of {B}."], marks=2)


@gen(16, "Changing data")
def sql_update(r):
    s = r.sample(range(1, 40), 5)
    rows = [(i + 1, x, s[i]) for i, x in enumerate(r.sample(["Mug", "Pen", "Lamp", "Bag", "Cup", "Rug", "Fan"], 5))]
    k, x, lim = r.randint(2, 9), r.randint(8, 25), r.randint(5, 30)
    st = [f"UPDATE Item SET Stock = Stock + {k} WHERE Stock < {x};", f"DELETE FROM Item WHERE Stock > {lim};"]
    if r.random() < .5: st.reverse()
    db = _db([("Item", ["ID", "Name", "Stock"], rows)])
    W = []
    for q in st:
        db.execute(q)
        W.append(f"After `{q[:6]}`, the stock values are " + (_j(a[0] for a in db.execute("SELECT Stock FROM Item ORDER BY ID")) or "none") + ".")
    v = db.execute("SELECT SUM(Stock) FROM Item").fetchone()[0]
    if not v: return None
    return Q("These statements are run in order." + code(_tab("Item", ["ID", "Name", "Stock"], rows), "text") + code("\n".join(st) + "\nSELECT SUM(Stock) FROM Item;", "sql") + "What number does the last statement return?", ansint(v),
             W + [f"The sum is {v}."], marks=3)


@gen(16, "Transactions")
def lost_update(r):
    s, a, b = r.randint(20, 90), r.randint(2, 9), r.randint(2, 9)
    if a == b: return None
    f = r.choice([0, 1])
    v = s - (b if f == 0 else a)
    A, B = r.sample(_N, 2)
    last = B if f == 0 else A
    if r.random() < .5:
        return Q(f"A stock level is {s}. {A} and {B} both read it at the same time, with no locking. {A} sells {a} and {B} sells {b}. Each works out a new level from the value they read and writes it back. {last} writes last. What stock level is stored at the end?", ansint(v),
                 [f"Both users read {s}.", f"{last} writes {s} - {b if f == 0 else a} = {v}, which overwrites the other change.", f"The stored level is {v}. The correct level would be {s-a-b}."], marks=2)
    return Q(f"A stock level is {s}. {A} and {B} both read it at the same time, with no locking. {A} sells {a}, {B} sells {b}, and each writes back a new level based on the value they read. {last} writes last. By how much is the stored level wrong?", ansint(v - (s - a - b)),
             [f"The stored level is {v}.", f"The correct level is {s} - {a} - {b} = {s-a-b}.", f"It is wrong by {v-(s-a-b)}, the size of the lost update."], marks=3)


@gen(16, "Normalisation")
def nf_mcq(r):
    X = [("Enrolment", "StudentID, CourseID", ["StudentID", "CourseID"], ("StudentName", "StudentID"), "Grade"), ("OrderLine", "OrderID, ProductID", ["OrderID", "ProductID"], ("ProductName", "ProductID"), "Quantity"),
         ("Showing", "ScreenID, StartTime", ["ScreenID", "StartTime"], ("Seats", "ScreenID"), "FilmID"), ("Shift", "WorkerID, ShiftDate", ["WorkerID", "ShiftDate"], ("Surname", "WorkerID"), "Hours")]
    Y = [("Book", "ISBN", "PublisherID", "PublisherTown", "Title"), ("Employee", "EmpID", "DeptID", "DeptName", "Surname"), ("Car", "RegNo", "ModelID", "ModelName", "Colour"), ("Pupil", "PupilID", "TutorID", "TutorRoom", "Forename")]
    O = ["1NF but not 2NF", "2NF but not 3NF", "3NF", "Not in 1NF"]
    k = r.randrange(4)
    if k == 0:
        n, key, _, (b, on), g = r.choice(X)
        q, a, e = f"{n}({key}, {b}, {g}) has the composite key ({key}). {b} depends only on {on}. {g} depends on the whole key.", O[0], f"{b} depends on part of the key, which breaks 2NF."
    elif k == 1:
        n, key, f, d, o = r.choice(Y)
        q, a, e = f"{n}({key}, {o}, {f}, {d}) has the primary key {key}. {d} depends on {f}. {o} and {f} depend only on {key}.", O[1], f"{d} depends on {f}, which is not a key."
    elif k == 2:
        n, key, f, d, o = r.choice(Y)
        q, a, e = f"{n}({key}, {o}, {f}) has the primary key {key}. {o} and {f} each depend only on {key}.", O[2], "Every non-key attribute depends on the key, the whole key and nothing but the key."
    else:
        n, key, f, d, o = r.choice(Y)
        q, a, e = f"{n}({key}, {o}, {f}) has the primary key {key}. The {o} field of some rows holds a list of several values.", O[3], "A field that holds a list is not atomic."
    return mcq(r, q + (" All values are atomic." if k < 3 else "") + " Which describes the table?", a, [x for x in O if x != a], e)


@gen(16, "SQL queries")
def sql_words(r):
    t, c = r.choice([("Film", "Year"), ("Pupil", "Age"), ("Van", "Mileage"), ("Song", "Length"), ("Shop", "Sales")])
    n = r.randint(5, 90)
    D = [(f"removes the rows of {t} where {c} is less than {n}, but keeps the table", f"`DELETE FROM {t} WHERE {c} < {n}`", [f"`DROP TABLE {t} WHERE {c} < {n}`", f"`REMOVE {c} < {n} FROM {t}`", f"`DELETE {t} IF {c} < {n}`"]),
         (f"sets {c} to {n} in the row of {t} with ID 4", f"`UPDATE {t} SET {c} = {n} WHERE ID = 4`", [f"`INSERT INTO {t} SET {c} = {n} WHERE ID = 4`", f"`UPDATE {t} SET {c} = {n}`", f"`SELECT {c} = {n} FROM {t} WHERE ID = 4`"]),
         (f"lists every column of {t} with the largest {c} first", f"`SELECT * FROM {t} ORDER BY {c} DESC`", [f"`SELECT * FROM {t} ORDER BY {c}`", f"`SELECT MAX({c}) FROM {t}`", f"`SELECT {c} FROM {t} ORDER BY *`"]),
         (f"counts the rows of {t} where {c} is more than {n}", f"`SELECT COUNT(*) FROM {t} WHERE {c} > {n}`", [f"`SELECT SUM({c}) FROM {t} WHERE {c} > {n}`", f"`COUNT {t} WHERE {c} > {n}`", f"`SELECT * FROM {t} WHERE COUNT > {n}`"])]
    d, a, w = r.choice(D)
    return mcq(r, f"Which statement {d}?", a, w, "Check the keyword, the table and the condition.")


# ================================================================= 17 models of computation
def _fsm(r, n=3):
    S = [f"S{i}" for i in range(n)]
    T = {(s, c): r.choice(S) for s in S for c in "01"}
    if len(set(T.values())) < n: return None
    return S, T


def _fsmtab(S, T, out=None):
    rows = [(s, c, T[(s, c)], *([out[(s, c)]] if out else [])) for s in S for c in "01"]
    return code(_tab("State transitions", ["State", "Input", "Next", *(["Output"] if out else [])], rows), "text")


@gen(17, "Finite state machines", 2)
def fsm_end(r):
    f = _fsm(r, r.choice([3, 4]))
    if not f: return None
    S, T = f
    s = "".join(r.choice("01") for _ in range(r.randint(5, 8)))
    c, w = "S0", []
    for x in s: w.append(f"{c} reads {x}: go to {T[(c, x)]}."); c = T[(c, x)]
    return Q("A finite state machine starts in S0." + _fsmtab(S, T) + f"In which state is it after it has read the input {s} from left to right?", ansstr(c), w + [f"It ends in {c}."], marks=3)


@gen(17, "Finite state machines")
def fsm_accept(r):
    f = _fsm(r, 3)
    if not f: return None
    S, T = f
    acc = r.choice(S)
    def ok(s):
        c = "S0"
        for x in s: c = T[(c, x)]
        return c == acc
    n = r.choice([3, 4])
    good, bad = [], []
    for i in range(2 ** n):
        s = f"{i:0{n}b}"
        (good if ok(s) else bad).append(s)
    if not good or len(bad) < 4: return None
    a = r.choice(good)
    return mcq(r, f"A finite state automaton starts in S0. Its only accepting state is {acc}." + _fsmtab(S, T) + "Which string does it accept?", a, r.sample(bad, 4), f"Trace each string from S0. Only {a} ends in {acc}.")


@gen(17, "Mealy machines")
def mealy_out(r):
    f = _fsm(r, r.choice([2, 3]))
    if not f: return None
    S, T = f
    O = {k: r.choice("01") for k in T}
    if len(set(O.values())) < 2: return None
    s = "".join(r.choice("01") for _ in range(r.randint(5, 7)))
    c, o, w = "S0", "", []
    for x in s: w.append(f"{c} reads {x}: output {O[(c, x)]}, go to {T[(c, x)]}."); o += O[(c, x)]; c = T[(c, x)]
    return Q("A Mealy machine starts in S0." + _fsmtab(S, T, O) + f"What output does it give for the input {s}?", ansbits(o), w + [f"The output is {o}."], marks=3)


@gen(17, "Turing machines")
def tm_trace(r):
    n = r.randint(3, 6)
    t = "".join(r.choice("01") for _ in range(n))
    k = r.randrange(3)
    if k == 0:
        R = [("S0", "0", "S0", "1", "R"), ("S0", "1", "S0", "0", "R"), ("S0", "B", "Halt", r.choice("01"), "R")]
    elif k == 1:
        a, b = r.sample("01", 2)
        R = [("S0", "0", "S1", a, "R"), ("S0", "1", "S1", b, "R"), ("S1", "0", "S0", "0", "R"), ("S1", "1", "S0", "1", "R"), ("S0", "B", "Halt", "0", "R"), ("S1", "B", "Halt", "1", "R")]
    else:   # adds 1: go right, then carry back
        t = "0" + t
        R = [("S0", "0", "S0", "0", "R"), ("S0", "1", "S0", "1", "R"), ("S0", "B", "S1", "B", "L"), ("S1", "1", "S1", "0", "L"), ("S1", "0", "Halt", "1", "L")]
    D = {(a, b): (c, d, e) for a, b, c, d, e in R}
    tape, p, s, w = dict(enumerate(t)), 0, "S0", []
    while (s, tape.get(p, "B")) in D:
        x = tape.get(p, "B")
        s2, y, m = D[(s, x)]
        w.append(f"{s} reads {x}: write {y}, move {'right' if m == 'R' else 'left'}, go to {s2}.")
        tape[p] = y; s = s2; p += 1 if m == "R" else -1
        if len(w) > 40: return None
    o = "".join(tape[i] for i in sorted(tape)).strip("B")
    return Q("A Turing machine starts in state S0 with its head on the leftmost symbol. B means a blank cell, and it stops in state Halt." + code(_tab("Rules", ["State", "Read", "New", "Write", "Move"], [(a, b, c, d, e) for a, b, c, d, e in R]), "text")
             + f"The tape holds {t} with blanks on both sides. What is on the tape when the machine stops? Leave out the blanks.", ansbits(o), w + [f"The tape holds {o}."], marks=4)


def _rx(r):
    a, b = r.choice(["ab", "xy", "01", "pq"])
    return r.choice([f"{a}{b}*{a}", f"({a}{b})+", f"{a}+{b}?", f"{a}*{b}+", f"{a}({a}|{b})*{b}", f"({a}|{b}){a}?", f"{b}?{a}+{b}", f"({a}{a}|{b})*", f"{a}{b}?{a}*", f"({a}|{b}{b})+"]), a, b


def _words(a, b, n=4):
    return [f"{i:0{k}b}".translate({48: a, 49: b}) for k in range(1, n + 1) for i in range(2 ** k)]


@gen(17, "Regular expressions")
def regex_mcq(r):
    p, a, b = _rx(r)
    W = _words(a, b)
    g, x = [w for w in W if _re.fullmatch(p, w)], [w for w in W if not _re.fullmatch(p, w)]
    if len(g) < 1 or len(x) < 4: return None
    if len(g) >= 3 and r.random() < .5:
        return mcq(r, f"Which string is **not** matched in full by the regular expression `{p}`?", r.choice(x), r.sample(g, 3), "`*` is zero or more, `+` is one or more and `?` is zero or one.")
    return mcq(r, f"Which string is matched in full by the regular expression `{p}`?", r.choice(g), r.sample(x, 4), "`*` is zero or more, `+` is one or more and `?` is zero or one.")


@gen(17, "Regular expressions")
def regex_count(r):
    p, a, b = _rx(r)
    W = r.sample(_words(a, b), 8)
    g = [w for w in W if _re.fullmatch(p, w)]
    if not 1 <= len(g) <= 6: return None
    return Q(f"How many of these strings are matched in full by the regular expression `{p}`? {_j(W)}", ansint(len(g)),
             ["`*` means zero or more, `+` means one or more, `?` means zero or one, and a bar means either side.", f"The matching strings are {_j(g)}.", f"The number of matches is {len(g)}."], marks=2)


@gen(17, "BNF")
def bnf_mcq(r):
    L, D = r.sample("abcxyzkm", 3), r.sample("123456789", 3)
    l, d = "|".join(L), "|".join(D)
    p = r.choice([(f"<code> ::= <letter><number>\n<number> ::= <digit> | <digit><number>", f"[{''.join(L)}][{''.join(D)}]+"),
                  (f"<code> ::= <letter> | <letter><code> | <code><digit>", f"[{''.join(L)}]+[{''.join(D)}{''.join(L)}]*"),
                  (f"<code> ::= <digit><word><digit>\n<word> ::= <letter> | <letter><word>", f"[{''.join(D)}][{''.join(L)}]+[{''.join(D)}]"),
                  (f"<code> ::= <word> | <word><digit>\n<word> ::= <letter> | <letter><word>", f"[{''.join(L)}]+[{''.join(D)}]?")])
    i = p[0]
    if "<code><digit>" in i:   # keep only the form that is easy to decide: letters then digits
        i, rx = "<code> ::= <letter> | <letter><code> | <code><digit>", None
        i = "<code> ::= <letter><digit> | <letter><code><digit>"
        valid = lambda s: len(s) % 2 == 0 and len(s) > 0 and all(c in L for c in s[:len(s) // 2]) and all(c in D for c in s[len(s) // 2:])
    else:
        rx = p[1]
        valid = lambda s: bool(_re.fullmatch(rx, s))
    g, b = set(), set()
    for _ in range(3000):
        s = "".join(r.choice(L + D) for _ in range(r.randint(2, 4)))
        (g if valid(s) else b).add(s)
    if not g or len(b) < 4: return None
    return mcq(r, "Which string is a valid `<code>`?" + code(f"{i}\n<letter> ::= {' | '.join(L)}\n<digit> ::= {' | '.join(D)}", "text"), r.choice(sorted(g)), r.sample(sorted(b), 4), "Expand each rule from the left and check every symbol.")


@gen(17, "Finite state machines")
def fsm_rows(r):
    s, k = r.randint(3, 12), r.randint(2, 6)
    if r.random() < .5:
        return Q(f"A finite state machine has {s} states and an alphabet of {k} symbols. How many rows does its complete state transition table need, with one row for each pair of state and input symbol?", ansint(s * k),
                 ["Every state needs a transition for every symbol.", f"{s} × {k} = {s*k} rows."], marks=1)
    n = r.randint(3, 6)
    return Q(f"An alphabet has {k} symbols. How many different strings of length exactly {n} can be given to a machine with this alphabet?", ansint(k ** n),
             [f"There are {k} choices for each of the {n} positions.", f"${k}^{n} = {k**n}$ strings."], marks=2)


# ================================================================= 18 law and ethics
@gen(18, "Data protection")
def max_fine(r):
    t = r.choice([r.randint(20, 400), r.randint(450, 3000)])
    v = max(17.5, .04 * t)
    return Q(f"For the most serious breaches of the UK GDPR, the maximum fine is £17.5 million or 4% of annual worldwide turnover, whichever is higher. A company has an annual worldwide turnover of £{t} million. What is the maximum fine, in millions of pounds?", ansnum(v),
             [f"4% of {t} million is {fmt(.04*t, 5)} million.", f"Compare with 17.5 million and take the higher value.", f"The maximum is {fmt(v, 5)} million pounds."], marks=2)


@gen(18, "Copyright")
def copyright_end(r):
    d = r.randint(1945, 2024)
    b = d - r.randint(5, 40)
    return Q(f"A UK author writes a program guide in {b} and dies in {d}. Copyright in a literary work lasts until the end of the calendar year 70 years after the year of the author's death. In which year does the copyright end (on 31 December)?", ansint(d + 70),
             ["The date of writing does not matter, only the year of death.", f"{d} + 70 = {d+70}.", f"It ends on 31 December {d+70}."], marks=2)


@gen(18, "Data protection")
def breach_deadline(r):
    D = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    i, h, u = r.randrange(7), r.randint(7, 18), r.randint(5, 60)
    left = 72 - u
    if r.random() < .5:
        return Q(f"An organisation becomes aware of a personal data breach at {h}:00 on {D[i]}. If it must report the breach within 72 hours, on which day of the week is the deadline?", anstext(D[(i + 3) % 7]),
                 ["72 hours is exactly 3 days.", f"Three days after {D[i]} is {D[(i+3)%7]}, at {h}:00."], marks=1)
    return Q(f"An organisation becomes aware of a personal data breach that must be reported within 72 hours. It has already spent {u} hours investigating. How many hours are left before the deadline?", ansint(left),
             ["The time is counted from when the organisation became aware of the breach.", f"72 - {u} = {left} hours."], marks=1)


@gen(18, "Algorithmic bias")
def bias_ratio(r):
    n1, n2 = r.choice([40, 50, 80, 100, 120, 200]), r.choice([50, 60, 100, 150, 250])
    a1, a2 = r.randint(n1 // 10, n1 // 3), r.randint(n2 // 3, 4 * n2 // 5)
    p1, p2 = a1 / n1, a2 / n2
    if p1 >= p2: return None
    t = r.choice(["shortlists job applicants", "approves loans", "offers interviews", "accepts insurance claims"])
    return Q(f"A program {t}. It says yes to {a1} of {n1} people in group X and {a2} of {n2} people in group Y. Work out the rate for X divided by the rate for Y, to 3 significant figures.", ansnum(p1 / p2),
             [f"Rate for X: {a1} ÷ {n1} = {p1:.4f}.", f"Rate for Y: {a2} ÷ {n2} = {p2:.4f}.", f"Ratio: {p1:.4f} ÷ {p2:.4f} = {fmt(p1/p2, 4)}."], marks=3)


@gen(18, "Environment")
def energy_waste(r):
    n, w, h, d = r.randint(10, 300), r.choice([20, 30, 40, 50, 60, 80]), r.randint(8, 16), r.choice([100, 150, 190, 200, 365])
    v = n * w * h * d / 1000
    return Q(f"An office leaves {n} computers on for {h} hours every night for {d} nights. Each uses {w} W while idle. How many kilowatt-hours of energy are wasted?", ansnum(v, unit="kWh"),
             [f"Power: {n} × {w} = {n*w} W = {n*w/1000} kW.", f"Time: {h} × {d} = {h*d} hours.", f"Energy: {n*w/1000} × {h*d} = {round(v, 2)} kWh."], marks=3)


@gen(18, "Surveillance")
def face_false(r):
    n, f = r.choice([20000, 50000, 80000, 100000, 250000]), r.choice([0.1, 0.2, 0.5, 1])
    w, s = r.choice([10, 20, 40, 50]), r.choice([80, 90])
    fp, tp = round(n * f / 100), w * s // 100
    if r.random() < .5:
        return Q(f"A face recognition camera scans {commas(n)} people who are not on a watch list. It wrongly flags {f}% of them. How many innocent people are flagged?", ansint(fp),
                 [f"{f}% of {commas(n)} is {n} × {f/100:g}.", f"{fp} innocent people are flagged."], marks=1)
    return Q(f"A face recognition camera scans {commas(n)} innocent people and {w} wanted people. It flags {f}% of the innocent people and {s}% of the wanted people. What percentage of the people flagged are really wanted? Give 3 significant figures.", ansnum(100 * tp / (tp + fp)),
             [f"Innocent people flagged: {fp}.", f"Wanted people flagged: {tp}.", f"{tp} ÷ ({tp} + {fp}) × 100 = {fmt(100*tp/(tp+fp), 4)}%."], marks=3)


@gen(18, "Which law applies?", 2)
def which_act(r):
    A = ["Data Protection Act 2018", "Computer Misuse Act 1990", "Copyright, Designs and Patents Act 1988", "Regulation of Investigatory Powers Act 2000"]
    S = {0: ["A shop keeps old customers' addresses for years with no reason to do so.", "A clinic emails a patient's test results to the wrong person.", "A club sells its members' phone numbers without telling them.", "A website refuses to correct wrong details about a person.", "A school asks for far more family information than it needs."],
         1: ["An employee uses a manager's password without permission to read files.", "Someone spreads malware that locks a company's files.", "A former worker logs in to an old account and deletes records.", "A person floods a server with traffic to stop it working.", "Someone sells a tool that they know will be used to break into accounts."],
         2: ["A student shares copies of a paid program with friends.", "A company pastes a competitor's source code into its own product.", "A site uses a photographer's pictures without permission.", "A user uploads a new film for others to download."],
         3: ["A public body wants to carry out planned, secret surveillance of a person.", "Investigators require a suspect to hand over an encryption key.", "The police want authority to use an informant in an investigation."]}
    k = r.choice([0, 0, 1, 1, 2, 2, 3])
    return mcq(r, r.choice(S[k]) + " Which Act applies most directly?", A[k], [x for x in A if x != A[k]], ["It concerns the use of personal data.", "It concerns unauthorised access or interference.", "It concerns copying protected work.", "It concerns the investigation powers of public bodies."][k])


@gen(18, "Data protection")
def principle_mcq(r):
    P = ["Data minimisation", "Accuracy", "Storage limitation", "Purpose limitation", "Integrity and confidentiality"]
    S = [["A quiz app asks for a home address that it never uses.", "A gym form asks for the names of a member's relatives for no reason."], ["A bank keeps sending letters to an old address after being told the new one.", "A record still says that a debt is unpaid a year after it was paid."],
         ["A firm keeps the CVs of rejected applicants for fifteen years.", "A hotel keeps passport scans for ever."], ["An email address collected for delivery updates is used for political adverts.", "Data collected for a health study is used to set insurance prices."],
         ["A laptop with unencrypted patient records is left on a train.", "Every member of staff shares one password for the customer database."]]
    k = r.randrange(5)
    return mcq(r, r.choice(S[k]) + " Which data protection principle is most clearly broken?", P[k], r.sample([x for x in P if x != P[k]], 3) + ["Accountability"], f"The principle is {P[k].lower()}.")
