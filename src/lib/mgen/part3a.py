"""Generators for chapters 24 to 29."""
import heapq, struct
from .core import *


def _join(xs):
    return ", ".join(map(str, xs))


# ------------------------------------------------------------ 24 trees and heaps
def _ins(t, k):
    if t is None:
        return [None, k, None]
    if k < t[1]:
        t[0] = _ins(t[0], k)
    else:
        t[2] = _ins(t[2], k)
    return t


def _h(t):
    return -1 if t is None else 1 + max(_h(t[0]), _h(t[2]))


def _level(t):
    out, q = [], [t]
    while q:
        n = q.pop(0)
        if n:
            out.append(n[1])
            q += [n[0], n[2]]
    return out


def _rr(y):
    x = y[0]
    y[0], x[2] = x[2], y
    return x


def _rl(x):
    y = x[2]
    x[2], y[0] = y[0], x
    return y


def _avl(t, k, log):
    if t is None:
        return [None, k, None]
    if k < t[1]:
        t[0] = _avl(t[0], k, log)
    else:
        t[2] = _avl(t[2], k, log)
    b = _h(t[0]) - _h(t[2])
    if b > 1:
        if k < t[0][1]:
            log.append(f"Inserting {k} makes node {t[1]} unbalanced (LL case): rotate right at {t[1]}.")
        else:
            log.append(f"Inserting {k} makes node {t[1]} unbalanced (LR case): rotate left at {t[0][1]}, then right at {t[1]}.")
            t[0] = _rl(t[0])
        return _rr(t)
    if b < -1:
        if k > t[2][1]:
            log.append(f"Inserting {k} makes node {t[1]} unbalanced (RR case): rotate left at {t[1]}.")
        else:
            log.append(f"Inserting {k} makes node {t[1]} unbalanced (RL case): rotate right at {t[2][1]}, then left at {t[1]}.")
            t[2] = _rr(t[2])
        return _rl(t)
    return t


def _sift(h, i, n, log=None):
    while 2 * i + 1 < n:
        c = 2 * i + 1
        if c + 1 < n and h[c + 1] < h[c]:
            c += 1
        if h[i] <= h[c]:
            break
        if log is not None:
            log.append(f"Swap {h[i]} with its smaller child {h[c]}.")
        h[i], h[c] = h[c], h[i]
        i = c


def _heapify(a):
    for i in range(len(a) // 2 - 1, -1, -1):
        _sift(a, i, len(a))
    return a


@gen(24, "Binary search trees")
def bst_height(r):
    ks = r.sample(range(1, 60), r.randint(6, 9))
    t = None
    for k in ks:
        t = _ins(t, k)
    lev, cur = [], [t]
    while cur:
        lev.append([n[1] for n in cur])
        cur = [c for n in cur for c in (n[0], n[2]) if c]
    return Q(f"The keys {_join(ks)} are inserted in this order into an empty binary search tree with no balancing. What is the height of the tree, counted in edges (a single node has height 0)?",
             ansint(_h(t)), [f"Level {i}: {_join(l)}." for i, l in enumerate(lev)] + [f"The deepest level is {len(lev)-1}, so the height is {_h(t)}."], marks=3)


@gen(24, "AVL trees")
def avl_balance(r):
    ks = r.sample(range(1, 60), r.randint(6, 9))
    t = None
    for k in ks:
        t = _ins(t, k)
    a, b = _h(t[0]), _h(t[2])
    return Q(f"The keys {_join(ks)} are inserted in this order into an empty binary search tree with no balancing. What is the balance factor of the root? (Use height of left subtree minus height of right subtree, where one node has height 0 and an empty tree has height -1.)",
             ansint(a - b), [f"The root is {ks[0]}.", f"The left subtree holds the smaller keys and has height {a}.", f"The right subtree has height {b}.", f"The balance factor is {a} - ({b}) = {a-b}."], marks=3)


@gen(24, "AVL trees")
def avl_level_order(r):
    ks = r.sample(range(1, 80), r.randint(4, 7))
    t, log = None, []
    for k in ks:
        t = _avl(t, k, log)
    if not log:
        return None
    lv = _level(t)
    return Q(f"The keys {_join(ks)} are inserted in this order into an empty AVL tree, which is rebalanced after each insertion. List the keys of the final tree in level order (top to bottom, left to right), separated by commas.",
             ansseq(lv), log + [f"The final tree has root {t[1]}.", f"Level order: {_join(lv)}."], marks=min(6, 3 + len(log)))


@gen(24, "AVL trees")
def avl_case(r):
    a, b, c = sorted(r.sample(range(1, 99), 3))
    name, order = r.choice([("LL", (c, b, a)), ("RR", (a, b, c)), ("LR", (c, a, b)), ("RL", (a, c, b))])
    fix = {"LL": f"a right rotation at {c}", "RR": f"a left rotation at {a}", "LR": f"a left rotation at {a}, then a right rotation at {c}", "RL": f"a right rotation at {c}, then a left rotation at {a}"}
    return mcq(r, f"The keys {_join(order)} are inserted in this order into an empty AVL tree. What restores the balance after the last insertion?", fix[name][0].upper() + fix[name][1:],
               [v[0].upper() + v[1:] for k, v in fix.items() if k != name], f"The path from the unbalanced root {order[0]} to the new key {order[2]} makes this the {name} case.")


@gen(24, "AVL trees")
def avl_min_nodes(r):
    base = r.randint(4, 40)
    h = r.randint(4, 9)
    N = [1, 2]
    while len(N) <= h:
        N.append(N[-1] + N[-2] + 1)
    if r.random() < .5:
        return Q(f"What is the smallest number of nodes that an AVL tree of height {h} can have? (Height is counted in edges, so one node has height 0.)",
                 ansint(N[h]), ["Use N(h) = N(h-1) + N(h-2) + 1 with N(0) = 1 and N(1) = 2.", *[f"N({i}) = {N[i-1]} + {N[i-2]} + 1 = {N[i]}." for i in range(2, h + 1)]], marks=3)
    n = base * r.randint(1, 4) + r.randint(0, 3)
    M = [1, 2]
    while M[-1] <= n:
        M.append(M[-1] + M[-2] + 1)
    g = len(M) - 2
    return Q(f"What is the greatest possible height of an AVL tree with {n} nodes? (Height is counted in edges, so one node has height 0.)", ansint(g),
             ["The fewest nodes for height h are N(h) = N(h-1) + N(h-2) + 1 with N(0) = 1 and N(1) = 2.", f"The values are {_join(M)}.", f"N({g}) = {M[g]} is at most {n}, but N({g+1}) = {M[g+1]} is more than {n}.", f"The greatest height is {g}."], marks=3)


@gen(24, "Binary heaps")
def heap_push(r):
    a = _heapify(r.sample(range(3, 90), r.randint(6, 9)))
    x = r.choice([v for v in range(1, 60) if v not in a])
    h, i, st = a + [x], len(a), [f"Append {x} at index {len(a)}."]
    while i and h[i] < h[(i - 1) // 2]:
        p = (i - 1) // 2
        st.append(f"{x} is smaller than its parent {h[p]} at index {p}, so swap them.")
        h[i], h[p] = h[p], h[i]
        i = p
    st.append("Now it is not smaller than its parent." if i else "It is now at the root.")
    st.append(f"The heap is {_join(h)}.")
    return Q(f"A binary min-heap is stored in the list `{a}` with its root at index 0. The key {x} is inserted. Give the new list, separated by commas.", ansseq(h), st, marks=3)


@gen(24, "Binary heaps")
def heap_pop(r):
    a = _heapify(r.sample(range(2, 90), r.randint(6, 10)))
    h = a[:]
    h[0] = h.pop()
    st = [f"Remove the root {a[0]} and move the last item {a[-1]} to index 0."]
    _sift(h, 0, len(h), st)
    st += [f"The heap is {_join(h)}."]
    return Q(f"A binary min-heap is stored in the list `{a}` with its root at index 0. The minimum is removed: the last item is moved to the root and sifted down. Give the new list, separated by commas.", ansseq(h), st, marks=3)


@gen(24, "Building a heap")
def heap_build(r):
    a = r.sample(range(1, 60), r.randint(6, 8))
    h, st = a[:], []
    for i in range(len(h) // 2 - 1, -1, -1):
        _sift(h, i, len(h))
        st.append(f"After index {i}: {_join(h)}.")
    return Q(f"The list `{a}` is turned into a min-heap by the bottom-up method: sift down each index from {len(a)//2-1} to 0, always swapping with the smaller child. Give the final list, separated by commas.",
             ansseq(h), st, marks=4)


@gen(24, "Binary heaps")
def heap_index(r):
    i, base = r.randint(5, 400), r.choice([0, 1])
    k = r.choice(["parent", "left child", "right child"])
    if base == 0:
        v, f = {"parent": ((i - 1) // 2, f"({i} - 1) // 2"), "left child": (2 * i + 1, f"2 x {i} + 1"), "right child": (2 * i + 2, f"2 x {i} + 2")}[k]
    else:
        v, f = {"parent": (i // 2, f"{i} // 2"), "left child": (2 * i, f"2 x {i}"), "right child": (2 * i + 1, f"2 x {i} + 1")}[k]
    return Q(f"A large binary heap is stored in a list with its root at index {base}. What is the index of the {k} of the item at index {i}?", ansint(v),
             [f"With the root at index {base}, the {k} is found from the index i by a fixed rule.", f"{f} = {v}."], marks=2)


@gen(24, "Binary heaps")
def heap_valid(r):
    n = 7
    good = _heapify(r.sample(range(1, 40), n))
    bad = []
    for _ in range(60):
        b = good[:]
        i = r.randrange(1, n)
        p = (i - 1) // 2
        b[i], b[p] = b[p], b[i]
        if r.random() < .5:
            j, k = r.sample(range(n), 2)
            b[j], b[k] = b[k], b[j]
        if any(b[j] < b[(j - 1) // 2] for j in range(1, n)) and f"`{b}`" not in bad:
            bad.append(f"`{b}`")
    return mcq(r, f"The keys {_join(sorted(good))} are stored as a binary min-heap with its root at index 0. Which of these lists could it be?", f"`{good}`", bad, "In a min-heap each item at index i is at least as large as the item at index (i - 1) // 2.")


@gen(24, "B-trees")
def btree_limits(r):
    t = r.randint(3, 600)
    k, v, s = r.choice([("greatest number of keys in any node", 2 * t - 1, f"The maximum is 2t - 1 = 2 x {t} - 1 = {2*t-1}."),
                        ("greatest number of children of any node", 2 * t, f"A full node has 2t - 1 = {2*t-1} keys and one more child than keys, so {2*t}."),
                        ("smallest number of keys in a node that is not the root", t - 1, f"The minimum is t - 1 = {t} - 1 = {t-1}.")])
    return Q(f"A B-tree has minimum degree t = {t}, so every node except the root has at least t - 1 keys and no node has more than 2t - 1 keys. What is the {k}?", ansint(v), ["Use the rules for minimum degree t.", s], marks=2)


# ------------------------------------------------------------ 25 sorting
@gen(25, "Merge sort")
def merge_compares(r):
    a = sorted(r.sample(range(1, 50), r.randint(3, 6)))
    b = sorted(r.sample([x for x in range(1, 50) if x not in a], r.randint(3, 6)))
    i = j = c = 0
    st = []
    while i < len(a) and j < len(b):
        c += 1
        if a[i] <= b[j]:
            st.append(f"Compare {a[i]} and {b[j]}: output {a[i]}.")
            i += 1
        else:
            st.append(f"Compare {a[i]} and {b[j]}: output {b[j]}.")
            j += 1
    return Q(f"The sorted lists `{a}` and `{b}` are merged by repeatedly comparing the two front items and moving the smaller one to the output. When one list is empty, the rest of the other is copied without comparisons. How many comparisons are made?",
             ansint(c), st + [f"One list is now empty, so {c} comparisons were made."], marks=3)


@gen(25, "Quicksort")
def lomuto(r):
    a = r.sample(range(1, 60), r.randint(6, 8))
    b, i, p = a[:], 0, a[-1]
    st = [f"The pivot is {p}."]
    for j in range(len(b) - 1):
        if b[j] <= p:
            b[i], b[j] = b[j], b[i]
            i += 1
            st.append(f"{b[i-1]} is at most {p}: the list is {_join(b)} and i = {i}.")
    b[i], b[-1] = b[-1], b[i]
    st.append(f"Swap the pivot into index {i}: {_join(b)}.")
    src = "def partition(a):\n    p, i = a[-1], 0\n    for j in range(len(a) - 1):\n        if a[j] <= p:\n            a[i], a[j] = a[j], a[i]\n            i += 1\n    a[i], a[-1] = a[-1], a[i]"
    return Q(code(src) + f"Give the list `a = {a}` after `partition(a)`, separated by commas.", ansseq(b), st, marks=4)


@gen(25, "Quicksort")
def quick_worst(r):
    n = r.randint(6, 300)
    v = n * (n - 1) // 2
    return Q(f"Quicksort with the last item as pivot sorts a list of {n} distinct items that is already in increasing order. Each partition of k items makes k - 1 comparisons. How many comparisons are made in total?",
             ansint(v), ["The pivot is always the largest item, so one side is empty and the other has k - 1 items.", f"The total is {n-1} + {n-2} + ... + 1.", f"This is {n} x {n-1} / 2 = {v}."], marks=3)


@gen(25, "Lower bound")
def sort_bound(r):
    if r.random() < .5:
        n = r.randint(3, 14)
        f, q, w = math.factorial(n), f"sorts {n} distinct items", f"There are {n}! = {math.factorial(n)} possible orders."
    else:
        n, m = r.randint(3, 9), r.randint(3, 9)
        f, q, w = math.comb(n + m, n), f"merges two sorted lists of {n} and {m} items, all distinct", f"There are C({n+m}, {n}) = {math.comb(n+m,n)} ways in which the lists can interleave."
    h = 0
    while 2 ** h < f:
        h += 1
    return Q(f"A comparison-based algorithm {q}. Use a decision tree to find the smallest whole number of comparisons that the worst case can have according to this argument.", ansint(h),
             [w, "A binary tree of height h has at most 2^h leaves, and one leaf is needed for each possibility.", f"2^{h-1} = {2**(h-1)} is too small and 2^{h} = {2**h} is enough.", f"The bound is {h} comparisons."], marks=3)


@gen(25, "Counting sort")
def count_start(r):
    k = r.randint(4, 6)
    a = [r.randrange(k) for _ in range(r.randint(8, 13))]
    cnt = [a.count(i) for i in range(k)]
    st = [sum(cnt[:i]) for i in range(k)]
    return Q(f"Counting sort is used on `{a}`, whose keys are from 0 to {k-1}. For each key from 0 to {k-1}, give the index in the sorted output where its block starts (indices begin at 0). If a key does not occur, give the total number of smaller keys. Separate the values with commas.",
             ansseq(st), [f"The counts are {_join(cnt)}.", "Each start is the sum of the counts of all smaller keys.", f"The starts are {_join(st)}."], marks=3)


@gen(25, "Radix sort")
def radix_pass(r):
    a = r.sample(range(100, 1000), r.randint(6, 8))
    k = r.choice([1, 2])
    b, st = a[:], []
    for i in range(k):
        b.sort(key=lambda x: x // 10 ** i % 10)
        st.append(f"After sorting by the {['units', 'tens'][i]} digit: {_join(b)}.")
    st.insert(0, "Each pass is stable, so items with the same digit keep their order.")
    return Q(f"Least-significant-digit radix sort in base 10 is used on `{a}`. Give the list after {['the first pass', 'the second pass'][k-1]}, separated by commas.", ansseq(b), st, marks=2 + k)


@gen(25, "Radix sort")
def radix_cost(r):
    bits, d = r.choice([(32, 8), (32, 16), (64, 8), (64, 16), (24, 8), (48, 16), (24, 12), (32, 4), (48, 12)])
    n = r.choice([1000, 5000, 20000, 100000, 300000, 1000000])
    p = bits // d
    v = p * (n + 2 ** d)
    return Q(f"Radix sort is used on {n} keys of {bits} bits each, with {d} bits as one digit. Each pass takes n + b steps, where b is the number of different digit values. How many steps are needed in total?", ansint(v),
             [f"There are {bits} / {d} = {p} passes.", f"b = 2^{d} = {2**d}.", f"The total is {p} x ({n} + {2**d}) = {v}."], marks=3)


@gen(25, "Heap sort")
def heapsort_step(r):
    a = r.sample(range(1, 60), 7)
    h = [-x for x in _heapify([-x for x in a])]
    b = [-x for x in h]
    n = len(b)
    b[0], b[-1] = b[-1], b[0]
    s1 = [-x for x in b]
    _sift(b, 0, n - 1)
    b = [-x for x in b]
    return Q(f"Heap sort has built the max-heap `{h}` (root at index 0). It now swaps the root with the last item, reduces the heap size by 1 and sifts the new root down, always swapping with the larger child. Give the whole list after this step, separated by commas.",
             ansseq(b), [f"After the swap: {_join(s1)}. The last item is now in its final place.", f"Sift {s1[0]} down among the first {n-1} items.", f"The list is {_join(b)}."], marks=3)


@gen(25, "Stability")
def stable_mcq(r):
    names = r.sample(["Ana", "Ben", "Cai", "Dev", "Eve", "Finn", "Gita", "Hal", "Ida", "Jon"], 4)
    x, y = sorted(r.sample(range(1, 10), 2))
    ks = [y, x, y, x]
    r.shuffle(ks)
    rec = list(zip(names, ks))
    right = [n for n, _ in sorted(rec, key=lambda p: p[1])]
    lo = [n for n, k in rec if k == x]
    hi = [n for n, k in rec if k == y]
    sh = lambda L: ", ".join(L)
    return mcq(r, f"The records {', '.join(f'({n}, {k})' for n, k in rec)} are sorted by number, from smallest to largest, with a stable sort. In what order are the names?", sh(right),
               [sh(lo[::-1] + hi), sh(lo + hi[::-1]), sh(lo[::-1] + hi[::-1]), sh(hi + lo)], "A stable sort keeps records with equal keys in their original order.")


# ------------------------------------------------------------ 26 memory
@gen(26, "References and aliasing")
def alias_out(r):
    a, b, c, d = r.sample(range(1, 20), 4)
    src = r.choice([
        f"x = [{a}, {b}]\ny = x\ny.append({c})\nx = [{d}]\nprint(x, y)",
        f"x = [{a}, {b}]\ny = x[:]\ny.append({c})\nx[0] = {d}\nprint(x, y)",
        f"x = [{a}]\ny = x\nx = x + [{b}]\ny.append({c})\nprint(x, y)",
        f"x = [{a}]\ny = x\nx += [{b}]\ny.append({c})\nprint(x, y)",
        f"x = [{a}, {b}]\ny = [x, x]\ny[0][1] = {c}\nprint(y)",
        f"x = [[{a}], [{b}]]\ny = x[:]\ny[0].append({c})\ny[1] = [{d}]\nprint(x)",
        f"x = [[{a}], [{b}]]\ny = list(x)\nx[1][0] = {c}\nx.append([{d}])\nprint(y)",
        f"g = [[{a}] * 2] * 2\ng[0][1] = {b}\ng[1][0] = {c}\nprint(g)"])
    o = run(src)
    return Q(code(src) + "What does this program print?", ansstr(o), ["Work out which names refer to the same object: plain assignment copies only the reference.", "A method call or an item assignment changes the object, and every reference to it sees the change.", f"The output is {o}"], marks=3)


@gen(26, "References and function calls")
def param_out(r):
    a, b, c, d = r.sample(range(1, 20), 4)
    body, why = r.choice([
        (f"    p.append({b})\n    p = [{c}]", f"append changes the caller's list, and p = [{c}] only rebinds the local name."),
        (f"    p = p + [{b}]\n    p.append({c})", "p + [...] builds a new list, so the caller's list is not changed."),
        (f"    p += [{b}]\n    p = [{c}]", f"+= changes the caller's list in place, and p = [{c}] only rebinds the local name."),
        (f"    p[0] = {b}\n    p = p + [{c}]", "The item assignment changes the caller's list, but p + [...] is a new list."),
        (f"    p = p[:]\n    p[0] = {b}\n    p.append({c})", "p is rebound to a copy first, so the caller's list is not changed."),
        (f"    q = p\n    q.insert(0, {b})\n    p.append({c})", "q and p both refer to the caller's list.")])
    src = f"def f(p):\n{body}\n\nx = [{a}, {d}]\nf(x)\nprint(x)"
    o = run(src)
    return Q(code(src) + "What does this program print?", ansstr(o), ["At the start of the call p refers to the same list as x.", why, f"The output is {o}"], marks=3)


@gen(26, "Array addresses")
def addr_1d(r):
    s, i, B = r.choice([1, 2, 4, 8]), r.randint(3, 60), r.randrange(1000, 9000, 8)
    v = B + i * s
    if r.random() < .5 or s == 1:
        return Q(f"An array of {s}-byte items starts at address {B}. What is the address of the item with index {i}? (Indices start at 0.)", ansint(v), [f"The item is {i} x {s} = {i*s} bytes after the start.", f"{B} + {i*s} = {v}."], marks=2)
    return Q(f"An array of {s}-byte items starts at address {B}. Which index has the item at address {v}? (Indices start at 0.)", ansint(i), [f"The offset is {v} - {B} = {v-B} bytes.", f"{v-B} / {s} = {i}."], marks=2)


@gen(26, "Array addresses")
def addr_2d(r):
    s, R, C = r.choice([2, 4, 8]), r.randint(4, 12), r.randint(4, 12)
    i, j, B = r.randrange(1, R), r.randrange(1, C), r.randrange(1000, 9000, 8)
    row = r.random() < .65
    n = i * C + j if row else j * R + i
    v = B + n * s
    return Q(f"A 2D array with {R} rows and {C} columns of {s}-byte items is stored in {'row' if row else 'column'}-major order from address {B}. What is the address of the item in row {i}, column {j}? (Indices start at 0.)", ansint(v),
             [f"Items before it: {i} x {C} + {j} = {n}." if row else f"Items before it: {j} x {R} + {i} = {n}.", f"That is {n} x {s} = {n*s} bytes.", f"{B} + {n*s} = {v}."], marks=3)


@gen(26, "Record layout")
def record_size(r):
    f = [r.choice([1, 2, 4, 8]) for _ in range(r.randint(3, 5))]
    if len(set(f)) == 1:
        return None
    o, st = 0, []
    for x in f:
        s = -(-o // x) * x
        st.append(f"The {x}-byte field starts at offset {s}" + (f" after {s-o} {'byte' if s - o == 1 else 'bytes'} of padding." if s > o else "."))
        o = s + x
    m = max(f)
    t = -(-o // m) * m
    st.append(f"The fields end at {o}. Rounding up to a multiple of {m} gives {t} bytes.")
    if r.random() < .5:
        return Q(f"A record has fields of {', '.join(map(str, f))} bytes in this order. Each field starts at a multiple of its own size, and the total size is rounded up to a multiple of the largest field. What is the size of the record in bytes?", ansint(t), st, marks=4)
    st.append(f"The fields use {sum(f)} bytes, so the padding is {t} - {sum(f)} = {t-sum(f)} bytes.")
    return Q(f"A record has fields of {', '.join(map(str, f))} bytes in this order. Each field starts at a multiple of its own size, and the total size is rounded up to a multiple of the largest field. How many bytes of padding does the record contain?", ansint(t - sum(f)), st, marks=4)


@gen(26, "Endianness")
def endian_bytes(r):
    v = r.randrange(0x10000000, 0xFFFFFFFF)
    big = [f"{b:02X}" for b in struct.pack(">I", v)]
    if len(set(big)) < 4:
        return None
    A, le = r.randrange(0x100, 0xF00, 4), r.random() < .7
    m = big[::-1] if le else big
    if r.random() < .5:
        k = r.randrange(4)
        return Q(f"The 32-bit value 0x{v:08X} is stored from address 0x{A:X} on a {'little' if le else 'big'}-endian machine. Which byte (two hex digits) is at address 0x{A+k:X}?", anshex(m[k]),
                 [f"The {'least' if le else 'most'} significant byte is at the lowest address.", f"The bytes in order are {' '.join(m)}.", f"Address 0x{A+k:X} holds {m[k]}."], marks=2)
    w = big if le else big
    return Q(f"Four bytes in memory, from the lowest address up, are {' '.join(m)}. What 32-bit value do they form on a {'little' if le else 'big'}-endian machine? Give 8 hex digits.", anshex("".join(w)),
             [f"On this machine the first byte is the {'least' if le else 'most'} significant.", f"Written with the most significant byte first, the value is {''.join(w)}."], marks=2)


@gen(26, "References and aliasing")
def is_eq_mcq(r):
    a, b = r.sample(range(1, 30), 2)
    k = r.choice([(f"x = [{a}, {b}]; y = x", True, True), (f"x = [{a}, {b}]; y = [{a}, {b}]", False, True), (f"x = [{a}, {b}]; y = x[:]", False, True), (f"x = [{a}, {b}]; y = [{b}, {a}]", False, False), (f"x = [{a}]; y = x; x.append({b})", True, True), (f"x = [{a}]; y = x; x = x + [{b}]", False, False), (f"x = [{a}]; y = list(x); y.append({b})", False, False)])
    f = lambda p, q: f"`x is y` is {p} and `x == y` is {q}"
    return mcq(r, f"After `{k[0]}`, which statement is correct?", f(k[1], k[2]), [f(p, q) for p, q in ((True, True), (False, True), (False, False), (True, False)) if (p, q) != (k[1], k[2])],
               "`is` asks whether both names refer to one object. `==` compares the contents.")


@gen(26, "Pointers in memory")
def pointer_chase(r):
    ad = r.sample(range(0, 64, 4), 5)
    vals = {}
    for x, y in zip(ad, ad[1:]):
        vals[x] = y
    vals[ad[-1]] = r.randint(100, 999)
    k = r.randint(2, 4)
    p, st = ad[0], []
    for _ in range(k):
        st.append(f"Address {p} holds {vals[p]}.")
        p = vals[p]
    show = ", ".join(f"{x}: {vals[x]}" for x in sorted(vals))
    return Q(f"Part of a memory is shown as address: contents. {show}. A program starts with the pointer {ad[0]} and loads a value from that address. It uses each loaded value as the next address. What value is loaded by load number {k}?", ansint(p), st + [f"Load number {k} gives {p}."], marks=2)


# ------------------------------------------------------------ 27 logic
@gen(27, "Multiplexers")
def mux_fn(r):
    d = [r.randint(0, 1) for _ in range(8)]
    a, b, c = (r.randint(0, 1) for _ in range(3))
    i = 4 * a + 2 * b + c
    if r.random() < .5:
        n = r.choice([4, 8, 16, 32, 64, 128])
        k = int(math.log2(n))
        w = r.choice([1, 4, 8, 16, 32])
        return Q(f"A circuit must choose one of {n} words of {w} {'bit' if w == 1 else 'bits'} each. It is built only from 1-bit 2-to-1 multiplexers arranged as a tree for each bit. How many 2-to-1 multiplexers are needed?", ansint((n - 1) * w),
                 [f"One {n}-to-1 multiplexer for a single bit needs {n//2} + ... + 2 + 1 = {n-1} of them." if n > 4 else f"One 4-to-1 multiplexer for a single bit needs 2 + 1 = 3 of them.", f"For {w} bits this is {n-1} x {w} = {(n-1)*w}."], marks=2)
    return Q(f"An 8-to-1 multiplexer has data inputs D0 to D7 equal to {_join(d)}. The select lines are S2 = {a}, S1 = {b}, S0 = {c}, with S2 the most significant. Which data input is selected? Give its number.", ansint(i),
             [f"The select lines form the binary number {a}{b}{c}.", f"This is {i}, so D{i} is connected to the output (value {d[i]})."], marks=2)


@gen(27, "Decoders")
def decoder_out(r):
    n = r.choice([3, 3, 4, 5, 6, 8])
    if r.random() < .5 or n > 4:
        w = r.randint(1, 64)
        addr = r.choice([5, 6, 7, 8, 9, 10, 11, 12])
        return Q(f"A memory has {2**addr} words of {w} {'bit' if w == 1 else 'bits'}. A decoder selects one word line from the binary address. How many address bits does the decoder need?", ansint(addr), ["n address bits select 2^n lines.", f"2^{addr} = {2**addr}, so {addr} bits are needed."], marks=2)
    v = r.randrange(2 ** n)
    out = "".join("1" if i == v else "0" for i in range(2 ** n))[::-1]
    return Q(f"A {n}-to-{2**n} decoder has the input {v:0{n}b}. Write its outputs as {2**n} bits, with output {2**n-1} on the left and output 0 on the right.", ansbits(out), [f"The input {v:0{n}b} is {v} in decimal.", f"Only output {v} is 1.", f"The outputs are {out}."], marks=2)


@gen(27, "Adders")
def addsub_bits(r):
    n = r.choice([4, 5, 6, 8])
    a, b, s = r.randrange(2 ** n), r.randrange(2 ** n), r.randint(0, 1)
    x = b ^ (2 ** n - 1) if s else b
    t = (a + x + s) % 2 ** n
    f = lambda v: f"{v:0{n}b}"
    return Q(f"An {n}-bit adder and subtractor" .replace("An 4", "A 4").replace("An 5", "A 5").replace("An 6", "A 6") + f" has a control line M (0 = add, 1 = subtract). Its inputs are A = {f(a)}, B = {f(b)} and M = {s}. What is the {n}-bit result?", ansbits(f(t)),
             [f"M = {s}, so the adder receives B {'inverted' if s else 'unchanged'}: {f(x)}, with a first carry in of {s}.", f"{f(a)} + {f(x)} + {s} = {a+x+s:b}.", f"Keeping {n} bits gives {f(t)}."], marks=3)


@gen(27, "Adders")
def overflow_mcq(r):
    n = r.choice([4, 5, 6])
    a, b = r.randrange(2 ** n), r.randrange(2 ** n)
    t = a + b
    c = t >> n
    sg = lambda v: v - 2 ** n if v >> (n - 1) else v
    o = not -2 ** (n - 1) <= sg(a) + sg(b) < 2 ** (n - 1)
    f = lambda c, o: f"carry out {c}, {'signed overflow' if o else 'no signed overflow'}"
    F = lambda c, o: f(c, o)[0].upper() + f(c, o)[1:]
    return mcq(r, f"A {n}-bit adder adds {a:0{n}b} and {b:0{n}b}. Which describes the carry out of the top bit and the signed (two's complement) overflow?", F(c, o), [F(p, q) for p in (0, 1) for q in (True, False) if (p, q) != (c, o)],
               f"As signed numbers this is {sg(a)} + {sg(b)} = {sg(a)+sg(b)}, and the range is {-2**(n-1)} to {2**(n-1)-1}.")


@gen(27, "Propagation delay")
def ripple_delay(r):
    n, d1, dc = r.choice([4, 8, 12, 16, 24, 32, 48, 64]), r.randint(20, 60), r.randint(10, 45)
    v = d1 + (n - 1) * dc
    return Q(f"In a {n}-bit ripple-carry adder the first stage produces its carry out {d1} ps after the inputs arrive. Every later stage produces its carry out {dc} ps after its carry in is ready. How many picoseconds pass before the final carry out is ready?", ansint(v),
             [f"The first stage takes {d1} ps.", f"The other {n-1} stages add {n-1} x {dc} = {(n-1)*dc} ps.", f"The total is {d1} + {(n-1)*dc} = {v} ps."], marks=2)


@gen(27, "Timing")
def max_clock(r):
    cq, su = r.randrange(20, 90, 5), r.randrange(20, 80, 5)
    parts = [r.randrange(50, 500, 10) for _ in range(r.randint(1, 3))]
    alt = [r.randrange(50, 400, 10) for _ in range(2)]
    slow = max(sum(parts), sum(alt))
    T = cq + slow + su
    return Q(f"Between two registers there are two logic paths. One has blocks with delays {_join(parts)} ps in series, and the other has {_join(alt)} ps in series. The clock-to-Q delay is {cq} ps and the setup time is {su} ps. What is the maximum clock frequency in GHz? (Give 3 significant figures.)",
             ansnum(1000 / T, unit="GHz"), [f"The path delays are {sum(parts)} ps and {sum(alt)} ps, so the critical path is {slow} ps.", f"The shortest period is {cq} + {slow} + {su} = {T} ps.", f"The frequency is 1000 / {T} = {fmt(1000/T, 4)} GHz."], marks=3)


@gen(27, "Latches and flip-flops")
def ff_trace(r):
    n = r.randint(6, 8)
    if r.random() < .5:
        d = [r.randint(0, 1) for _ in range(n)]
        e = [r.randint(0, 1) for _ in range(n)]
        if sum(e) in (0, n):
            return None
        q, out = 0, []
        for x, y in zip(d, e):
            q = x if y else q
            out.append(q)
        return Q(f"A register bit has a write enable input WE and starts at 0. At {n} rising clock edges the inputs are D = {_join(d)} and WE = {_join(e)}. Give its output after each edge, separated by commas.", ansseq(out),
                 ["When WE is 1 the bit takes the value of D. When WE is 0 it keeps its old value.", f"The outputs are {_join(out)}."], marks=3)
    ops = [r.choice([(0, 0), (1, 0), (0, 1)]) for _ in range(n)]
    q, out = 0, []
    for s, z in ops:
        q = 1 if s else 0 if z else q
        out.append(q)
    return Q(f"An SR latch starts with Q = 0. Its inputs take these values of (S, R) in order: {', '.join(map(str, ops))}. Give Q after each one, separated by commas.", ansseq(out), ["(1, 0) sets Q to 1, (0, 1) resets it to 0, and (0, 0) holds the old value.", f"Q is {_join(out)}."], marks=3)


@gen(27, "State machines")
def counter_state(r):
    if r.random() < .5:
        s = r.randint(5, 300)
        b = math.ceil(math.log2(s))
        return Q(f"A finite state machine has {s} states, and each state is stored as a different binary number. What is the smallest number of flip-flops that can hold the state?", ansint(b), [f"2^{b-1} = {2**(b-1)} is less than {s}, and 2^{b} = {2**b} is enough.", f"{b} flip-flops are needed."], marks=2)
    n, step, st, k = r.choice([3, 4, 5]), r.choice([1, 3, 5, 7]), r.randint(0, 7), r.randint(5, 25)
    v = (st + step * k) % 2 ** n
    return Q(f"An {n}-bit register".replace("An 3", "A 3").replace("An 4", "A 4").replace("An 5", "A 5") + f" holds {st}. At every rising clock edge it loads its own output plus {step}, and any carry out of the top bit is lost. What value (in decimal) does it hold after {k} edges?", ansint(v),
             [f"Without a limit it would hold {st} + {k} x {step} = {st+k*step}.", f"An {n}-bit register works modulo {2**n}.".replace("An 3", "A 3").replace("An 4", "A 4").replace("An 5", "A 5"), f"{st+k*step} mod {2**n} = {v}."], marks=3)


# ------------------------------------------------------------ 28 CPU
_ROPS = {"add": (0, 0), "sub": (32, 0), "and": (0, 7), "or": (0, 6), "xor": (0, 4)}


@gen(28, "Instruction formats")
def encode_r(r):
    op = r.choice(list(_ROPS))
    f7, f3 = _ROPS[op]
    rd, a, b = r.sample(range(1, 32), 3)
    w = f7 << 25 | b << 20 | a << 15 | f3 << 12 | rd << 7 | 0x33
    s = f"{w:032b}"
    return Q(f"The RISC-V R format is funct7 (7 bits), rs2 (5), rs1 (5), funct3 (3), rd (5), opcode (7), from bit 31 down to bit 0. For `{op}`, funct7 = {f7:07b}, funct3 = {f3:03b} and opcode = 0110011. Encode `{op} x{rd}, x{a}, x{b}` as 8 hex digits.", anshex(f"{w:08X}"),
             [f"rs2 = {b} = {b:05b}, rs1 = {a} = {a:05b}, rd = {rd} = {rd:05b}.", f"Together: {f7:07b} {b:05b} {a:05b} {f3:03b} {rd:05b} 0110011.", "In groups of four: " + " ".join(s[i:i + 4] for i in range(0, 32, 4)) + ".", f"In hex this is {w:08X}."], marks=4)


@gen(28, "Instruction formats")
def decode_field(r):
    f3, imm = r.choice([0, 4, 6, 7]), r.randint(-2048, 2047)
    rd, a = r.sample(range(1, 32), 2)
    w = (imm & 0xFFF) << 20 | a << 15 | f3 << 12 | rd << 7 | 0x13
    k = r.choice(["rd", "rs1", "imm", "imm"])
    v = {"rd": rd, "rs1": a, "imm": imm}[k]
    nm = {"rd": "the destination register number rd", "rs1": "the source register number rs1", "imm": "the immediate as a signed decimal number"}[k]
    s = f"{w:032b}"
    st = [f"In binary: {s[:12]} {s[12:17]} {s[17:20]} {s[20:25]} {s[25:]}."]
    if k == "imm":
        st += [f"The immediate field is {s[:12]}, which is {imm & 0xFFF} as an unsigned number."] + ([f"Its top bit is 1, so subtract 4096: {imm & 0xFFF} - 4096 = {imm}."] if imm < 0 else [f"Its top bit is 0, so the value is {imm}."])
    else:
        st += [f"The {k} field is {v:05b}, which is {v}."]
    return Q(f"The RISC-V I format is immediate (12 bits), rs1 (5), funct3 (3), rd (5), opcode (7), from bit 31 down to bit 0. What is {nm} in the I format instruction 0x{w:08X}?", ansint(v), st, marks=3)


@gen(28, "Branches")
def branch_target(r):
    pc, off = r.randrange(0x100, 0x900, 4), r.choice([-1, 1]) * r.randrange(8, 160, 4)
    a, b = r.randint(0, 9), r.randint(0, 9)
    if r.random() < .5:
        b = a
    op = r.choice(["beq", "bne"])
    t = (a == b) == (op == "beq")
    v = pc + off if t else pc + 4
    return Q(f"A single-cycle RISC-V processor executes `{op} x5, x6, offset` at address 0x{pc:X}, where the offset is {off} bytes. Register x5 holds {a} and x6 holds {b}. What is the next value of the PC, in hex?", anshex(f"{v:X}"),
             [f"`{op}` branches when the registers are {'equal' if op == 'beq' else 'not equal'}, so the branch is {'taken' if t else 'not taken'}.", f"The next PC is PC + {'offset' if t else '4'} = {pc} + ({off if t else 4}) = {v} in decimal.", f"In hex this is {v:X}."], marks=3)


@gen(28, "Performance")
def avg_cpi(r):
    a = r.randrange(35, 60, 5)
    b = r.randrange(15, 95 - a, 5)
    c = 100 - a - b
    x, y, z = 1, r.randint(2, 5), r.randint(2, 4)
    n, f = r.randint(1, 9), r.choice([1, 2, 2.5, 3, 4])
    cpi = (a * x + b * y + c * z) / 100
    st = [f"CPI = {a/100} x {x} + {b/100} x {y} + {c/100} x {z} = {fmt(cpi, 4)}."]
    q = f"A program executes {a}% ALU instructions ({x} cycle each), {b}% loads and stores ({y} cycles each) and {c}% branches ({z} cycles each)."
    if r.random() < .4:
        return Q(q + " What is its average CPI?", ansnum(cpi), ["Weight each number of cycles by its fraction.", *st], marks=2)
    t = n * cpi / f
    return Q(q + f" It executes {n} x 10^9 instructions on a {f} GHz processor. How many seconds does it take?", ansnum(t, unit="s"), st + [f"Cycles = {n} x 10^9 x {fmt(cpi, 4)} = {fmt(n*cpi, 4)} x 10^9.", f"Time = {fmt(n*cpi, 4)} / {f} = {fmt(t, 4)} s."], marks=3)


@gen(28, "Performance")
def amdahl(r):
    p, s = r.randrange(20, 96, 5), r.choice([2, 3, 4, 5, 8, 10, 16, 20])
    v = 1 / ((1 - p / 100) + p / 100 / s)
    return Q(f"{p}% of a program's running time is made {s} times faster. The rest does not change. What is the overall speedup, to 3 significant figures?", ansnum(v), [f"The part that does not change takes {fmt(1-p/100)} of the old time.", f"The improved part now takes {p/100} / {s} = {fmt(p/100/s, 4)}.", f"Speedup = 1 / ({fmt(1-p/100)} + {fmt(p/100/s, 4)}) = {fmt(v, 4)}."], marks=3)


@gen(28, "Datapath timing")
def single_cycle(r):
    im, rf, alu, dm = r.randrange(150, 300, 10), r.randrange(50, 130, 10), r.randrange(100, 260, 10), r.randrange(150, 350, 10)
    T = {"lw": im + rf + alu + dm + rf, "sw": im + rf + alu + dm, "add": im + rf + alu + rf, "beq": im + rf + alu}
    q = f"In a single-cycle processor the instruction memory takes {im} ps, a register file read or write {rf} ps, the ALU {alu} ps and the data memory {dm} ps. Other delays are ignored."
    if r.random() < .5:
        k = r.choice(["sw", "add", "beq"])
        use = {"sw": f"{im} + {rf} + {alu} + {dm}", "add": f"{im} + {rf} + {alu} + {rf}", "beq": f"{im} + {rf} + {alu}"}[k]
        w = T["lw"] - T[k]
        return Q(q + f" The clock period is set by `lw`. How many picoseconds of each cycle are wasted when `{k}` runs?", ansint(w), [f"`lw` needs {im} + {rf} + {alu} + {dm} + {rf} = {T['lw']} ps.", f"`{k}` needs {use} = {T[k]} ps.", f"The waste is {T['lw']} - {T[k]} = {w} ps."], marks=3)
    return Q(q + " What is the shortest clock period in picoseconds if the processor must support `add`, `lw`, `sw` and `beq`?", ansint(T["lw"]), ["The slowest instruction is `lw`, which uses every unit and writes a register.", f"{im} + {rf} + {alu} + {dm} + {rf} = {T['lw']} ps."], marks=2)


@gen(28, "Control signals")
def control_mcq(r):
    a, b, c = r.sample(range(1, 32), 3)
    im = r.randrange(4, 200, 4)
    I = {"add": f"add x{a}, x{b}, x{c}", "lw": f"lw x{a}, {im}(x{b})", "sw": f"sw x{a}, {im}(x{b})", "beq": f"beq x{a}, x{b}, {im}", "addi": f"addi x{a}, x{b}, {im}"}
    S = {"add": (1, 0, 0), "lw": (1, 1, 0), "sw": (0, 1, 1), "beq": (0, 0, 0), "addi": (1, 1, 0)}
    k = r.choice(list(I))
    f = lambda t: "RegWrite = %d, ALUSrc = %d, MemWrite = %d" % t
    w = [t for t in ((1, 0, 0), (1, 1, 0), (0, 1, 1), (0, 0, 0), (1, 0, 1)) if t != S[k]]
    r.shuffle(w)
    return mcq(r, f"In a single-cycle RISC-V datapath, ALUSrc = 1 selects the immediate as the second ALU input. Which control signals are right for `{I[k]}`?", f(S[k]), [f(t) for t in w],
               {"add": "add writes a register, uses two register operands and does not write memory.", "lw": "lw writes a register, adds an immediate to the base and does not write memory.", "sw": "sw writes memory at base plus immediate and writes no register.", "beq": "beq compares two registers and writes nothing.", "addi": "addi writes a register and uses the immediate."}[k])


@gen(28, "Instruction execution")
def riscv_trace(r):
    x = [0] * 32
    a, b = r.randint(2, 20), r.randint(2, 20)
    lines = [f"addi x5, x0, {a}", f"addi x6, x0, {b}"]
    x[5], x[6] = a, b
    st = [f"x5 = {a} and x6 = {b}."]
    mem = {}
    for _ in range(r.randint(3, 4)):
        d, s, t = r.choice([5, 6, 7]), r.choice([5, 6]), r.choice([5, 6, 7])
        k = r.choice(["add", "sub", "addi", "mem"])
        if k == "add":
            lines.append(f"add x{d}, x{s}, x{t}"); x[d] = x[s] + x[t]
        elif k == "sub":
            lines.append(f"sub x{d}, x{s}, x{t}"); x[d] = x[s] - x[t]
        elif k == "addi":
            i = r.randint(-9, 9) or 4
            lines.append(f"addi x{d}, x{s}, {i}"); x[d] = x[s] + i
        else:
            o = r.randrange(0, 40, 4)
            lines += [f"sw x{s}, {o}(x0)", f"lw x{d}, {o}(x0)"]; x[d] = x[s]
        st.append(f"After `{lines[-1]}`, x{d} = {x[d]}.")
    d = int(lines[-1].split(",")[0].split("x")[1])
    st.append(f"The final value of x{d} is {x[d]}.")
    return Q(code("\n".join(lines), "text") + f"All registers start at 0. What value (in decimal) does x{d} hold after this RISC-V program?", ansint(x[d]), st, marks=3)


# ------------------------------------------------------------ 29 graphs
def _dig(r, n, m, dag=False):
    V = "ABCDEFGH"[:n]
    perm = list(V)
    r.shuffle(perm)
    pairs = [(a, b) for i, a in enumerate(perm) for j, b in enumerate(perm) if (i < j if dag else i != j)]
    E = sorted(r.sample(pairs, min(m, len(pairs))))
    return V, E


def _und(r, n, extra):
    V = "ABCDEFGH"[:n]
    E = {tuple(sorted((V[i], V[r.randrange(i)]))) for i in range(1, n)}
    rest = [(a, b) for i, a in enumerate(V) for b in V[i + 1:] if (a, b) not in E]
    E |= set(r.sample(rest, min(extra, len(rest))))
    return V, sorted(E)


def _adj(V, E, both):
    g = {v: [] for v in V}
    for a, b in E:
        g[a].append(b)
        if both:
            g[b].append(a)
    return {v: sorted(x) for v, x in g.items()}


def _bfs(g, s):
    d, q = {s: 0}, [s]
    for u in q:
        for v in g[u]:
            if v not in d:
                d[v] = d[u] + 1
                q.append(v)
    return d, q


@gen(29, "Breadth-first search")
def bfs_order(r):
    V, E = _und(r, r.randint(6, 8), r.randint(1, 3))
    g, s = _adj(V, E, True), r.choice(V)
    d, q = _bfs(g, s)
    es = ", ".join(a + b for a, b in E)
    if r.random() < .5:
        return Q(f"An undirected graph has the edges {es}. Breadth-first search starts at {s} and adds neighbours to the queue in alphabetical order. List the vertices in the order they are visited, separated by commas.", ansseq(q),
                 [f"Distance {k}: {_join([v for v in q if d[v] == k])}." for k in range(max(d.values()) + 1)] + [f"The order is {_join(q)}."], marks=3)
    t = q[-1]
    if d[t] < 2:
        return None
    return Q(f"An undirected graph has the edges {es}. What is the smallest number of edges on a path from {s} to {t}?", ansint(d[t]), [f"Distance {k}: {_join([v for v in q if d[v] == k])}." for k in range(max(d.values()) + 1)] + [f"{t} is at distance {d[t]}."], marks=3)


@gen(29, "Depth-first search")
def dfs_order(r):
    V, E = _und(r, r.randint(6, 8), r.randint(1, 3))
    g, s = _adj(V, E, True), r.choice(V)
    pre, post = [], []

    def go(u):
        pre.append(u)
        for v in g[u]:
            if v not in pre:
                go(v)
        post.append(u)
    go(s)
    fin = r.random() < .4
    out = post if fin else pre
    return Q(f"An undirected graph has the edges {', '.join(a+b for a, b in E)}. A recursive depth-first search starts at {s} and tries neighbours in alphabetical order. List the vertices in the order they are {'finished (when the call for that vertex returns)' if fin else 'first visited'}, separated by commas.",
             ansseq(out), [f"The search visits {_join(pre)}, backtracking when all neighbours have been visited.", *( [f"A vertex finishes after all the vertices visited from it."] if fin else [] ), f"The order is {_join(out)}."], marks=3)


@gen(29, "Topological sort")
def kahn(r):
    n = r.randint(5, 7)
    V, E = _dig(r, n, n + r.randint(0, 3), dag=True)
    deg = {v: sum(b == v for _, b in E) for v in V}
    d0, out, h, st = dict(deg), [], [v for v in V if deg[v] == 0], []
    heapq.heapify(h)
    while h:
        u = heapq.heappop(h)
        out.append(u)
        for a, b in E:
            if a == u:
                deg[b] -= 1
                if deg[b] == 0:
                    heapq.heappush(h, b)
        st.append(f"Remove {u}. Now available: {_join(sorted(h)) if h else 'none'}.")
    return Q(f"A directed graph has the vertices {_join(V)} and the edges {', '.join(a+' to '+b for a, b in E)}. Kahn's algorithm repeatedly removes a vertex with in-degree 0, choosing the first in alphabetical order when there are several. Give the topological order, separated by commas.",
             ansseq(out), ["In-degrees: " + ", ".join(f"{v} {d0[v]}" for v in V) + ".", *st, f"The order is {_join(out)}."], marks=4)


@gen(29, "Minimum spanning trees")
def mst_weight(r):
    V, E = _und(r, r.randint(5, 7), r.randint(2, 4))
    ws = r.sample(range(1, 30), len(E))
    root = {v: v for v in V}

    def find(x):
        while root[x] != x:
            x = root[x]
        return x
    tot, st, k = 0, [], 0
    for w, (a, b) in sorted(zip(ws, E)):
        x, y = find(a), find(b)
        if k == len(V) - 1:
            break
        if x != y:
            root[x] = y
            tot += w
            k += 1
            st.append(f"Add {a}{b} ({w}).")
        else:
            st.append(f"Reject {a}{b} ({w}), because it makes a cycle.")
    return Q(f"A graph has these weighted edges: {', '.join(f'{a}{b} {w}' for (a, b), w in zip(E, ws))}. What is the total weight of its minimum spanning tree?", ansint(tot), ["Use Kruskal's algorithm: take the edges from lightest to heaviest.", *st, f"The total weight is {tot}."], marks=4)


@gen(29, "Strongly connected components")
def scc_count(r):
    n = r.randint(5, 7)
    V, E = _dig(r, n, n + r.randint(1, 3))
    g = _adj(V, E, False)
    R = {v: set(_bfs(g, v)[0]) for v in V}
    comps = {tuple(sorted(u for u in V if u in R[v] and v in R[u])) for v in V}
    if len(comps) in (1, n):
        return None
    return Q(f"A directed graph has the vertices {_join(V)} and the edges {', '.join(a+' to '+b for a, b in E)}. How many strongly connected components does it have?", ansint(len(comps)),
             ["Two vertices are in the same component if each can reach the other.", "The components are " + ", ".join("{" + _join(c) + "}" for c in sorted(comps)) + ".", f"There are {len(comps)}."], marks=3)


@gen(29, "Bellman-Ford")
def bellman(r):
    n = 5
    V = "SABCD"
    perm = list("ABCD")
    pairs = [(a, b) for a in V for b in perm if a != b]
    E = [("S", x) for x in r.sample(perm, 2)]
    E += r.sample([p for p in pairs if p not in E and p[0] != "S"], r.randint(4, 5))
    W = [r.randint(1, 9) if a == "S" or r.random() < .65 else -r.randint(1, 4) for a, b in E]
    if min(W) >= 0:
        return None
    inf = float("inf")
    d = {v: inf for v in V}
    d["S"] = 0
    st = []
    for i in range(n - 1):
        old = dict(d)
        for (a, b), w in zip(E, W):
            d[b] = min(d[b], d[a] + w)
        if d == old:
            break
        st.append(f"After round {i+1}: " + ", ".join(f"{v} {'infinity' if d[v] == inf else d[v]}" for v in V) + ".")
    if any(d[a] + w < d[b] for (a, b), w in zip(E, W)) or inf in d.values():
        return None
    out = [d[v] for v in "ABCD"]
    return Q(f"A directed graph has these weighted edges: {', '.join(f'{a} to {b} ({w})' for (a, b), w in zip(E, W))}. Give the shortest distances from S to A, B, C and D in that order, separated by commas.", ansseq(out),
             ["Start with 0 at S and infinity elsewhere, and relax the edges in the given order in each round.", *st, f"The distances are {_join(out)}."], marks=4)


@gen(29, "Floyd-Warshall")
def floyd_step(r):
    n, inf = 4, 999
    D = [[0 if i == j else (r.randint(1, 15) if r.random() < .75 else inf) for j in range(n)] for i in range(n)]
    k = r.randrange(n)
    c = [(i, j) for i in range(n) for j in range(n) if len({i, j, k}) == 3 and D[i][k] < inf and D[k][j] < inf]
    if not c:
        return None
    i, j = r.choice(c)
    f = lambda x: "infinity" if x == inf else x
    v = min(D[i][j], D[i][k] + D[k][j])
    return Q(f"During the Floyd-Warshall algorithm the current distance from {i+1} to {j+1} is {f(D[i][j])}, from {i+1} to {k+1} is {D[i][k]}, from {k+1} to {j+1} is {D[k][j]} and from {j+1} to {i+1} is {f(D[j][i])}. Vertex {k+1} is now allowed as an intermediate vertex. What is the new distance from {i+1} to {j+1}?", ansint(v),
             [f"The route through {k+1} costs {D[i][k]} + {D[k][j]} = {D[i][k]+D[k][j]}.", f"The new value is the minimum of {f(D[i][j])} and {D[i][k]+D[k][j]}, which is {v}."], marks=2)


@gen(29, "Choosing an algorithm")
def graph_choice(r):
    n, m = r.randint(150, 900), r.randint(1000, 9000)
    S = [("the route with the fewest edges between two vertices, where all edges count the same", "Breadth-first search", "In an unweighted graph BFS finds the fewest edges in O(V + E) time."),
         ("the cheapest routes from one vertex when some edge weights are negative but there is no negative cycle", "Bellman-Ford", "Bellman-Ford allows negative weights. Dijkstra does not."),
         ("the cheapest set of edges that connects all the vertices of an undirected graph", "Kruskal's algorithm", "This is a minimum spanning tree."),
         ("an order for tasks in which each task comes after the ones it depends on", "Topological sort", "The dependencies form a directed acyclic graph."),
         ("the distances between every pair of vertices, with a short triple loop over a matrix", "Floyd-Warshall", "Floyd-Warshall solves the all-pairs problem in cubic time.")]
    q, a, ex = r.choice(S)
    return mcq(r, f"A graph has {n} vertices and {m} edges. Which algorithm is designed to find {q}?", a, r.sample([s[1] for s in S if s[1] != a], 4), ex)
