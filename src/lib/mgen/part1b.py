"""Generators for chapters 7 to 12 (A-level): compression and encryption, logic, Boolean algebra, CPU, OS, data structures."""
from .core import *
from .part1a import exact, sort_q, tc
from itertools import product, groupby


def bits(s):
    """Bits where leading zeros must be written."""
    return {"t": "bits", "v": s, "loose": False}, s, tt(s)


def term_q(r, stem, bank):
    q, a = r.choice(bank)
    w = [t for _, t in bank if t != a]
    r.shuffle(w)
    return mcq(r, stem.format(q), a, w, f"{a}: {q[0].lower()}{q[1:]}.")


# ================================================================== 7 Compression, encryption, hashing
def _runs(r, letters, n=None):
    L = []
    for _ in range(n or r.randint(4, 6)):
        c = r.choice([x for x in letters if not L or x != L[-1][0]])
        L.append((c, r.randint(1, 7)))
    return L


@gen(7, "Run-length encoding")
def c7_rle(r):
    L = _runs(r, r.choice(["WB", "RGB", "XYZ", "ABC"])); s = "".join(c * n for c, n in L); e = "".join(f"{n}{c}" for c, n in L)
    if r.random() < .5:
        return Q(f"Compress `{s}` with run-length encoding. Write each run as its count followed by its letter, including counts of 1.", ansstr(e), ["The runs are " + ", ".join(f"{n} {c}" for c, n in L) + ".", f"The encoded form is {e}."], marks=2)
    return Q(f"Run-length encoding writes each run as a count followed by a letter. Decode `{e}`.", ansstr(s), ["Write out each letter the number of times given.", f"The original is {s}."], marks=2)


@gen(7, "Size after compression")
def c7_rlesize(r):
    n, k = r.choice([32, 48, 64, 80, 100, 120]), r.randint(3, 14); c, d = r.choice([(8, 8), (4, 4), (8, 1), (6, 2), (8, 24), (5, 3)])
    a, b = n * d, k * (c + d)
    if r.random() < .5:
        return Q(f"A row of {n} pixels with {d} bit{'s' * (d > 1)} per pixel contains {k} runs. Run-length encoding stores each run as a {c}-bit count and a {d}-bit colour. How many bits does the encoded row need?", ansint(b), [f"Each run needs ${c} + {d} = {c+d}$ bits.", f"${k} \\times {c+d} = {b}$ bits (the original needs {a})."], marks=2)
    if a == b: return None
    return Q(f"A row of {n} pixels with {d} bit{'s' * (d > 1)} per pixel contains {k} runs. Run-length encoding stores each run as a {c}-bit count and a {d}-bit colour. How many bits are {'saved' if a > b else 'added'} by encoding the row?", ansint(abs(a - b)), [f"Original: ${n} \\times {d} = {a}$ bits.", f"Encoded: ${k} \\times ({c} + {d}) = {b}$ bits.", f"The difference is {abs(a-b)} bits."], marks=3)


@gen(7, "Compression ratio")
def c7_ratio(r):
    k = r.choice([2, 2.5, 4, 5, 8, 10, 12.5, 20]); c = r.randint(2, 40); o = c * k
    if o != int(o): return None
    o = int(o)
    if r.random() < .5:
        return Q(f"A file of {o} MB is compressed to {c} MB. Find the compression ratio (original size divided by compressed size).", exact(k), [f"${o} \\div {c}$.", f"The ratio is {exact(k)[1]}."], marks=1)
    p = (1 - 1 / k) * 100
    return Q(f"A file of {o} MB is compressed to {c} MB. By what percentage has its size been reduced?", exact(round(p, 6)), [f"Saved: ${o} - {c} = {o-c}$ MB.", f"${o-c} \\div {o} \\times 100 = {exact(round(p,6))[1]}$%."], marks=2)


CW = ["CODE", "DATA", "BYTE", "LOGIC", "QUEUE", "STACK", "ARRAY", "CLOUD", "PIXEL", "CACHE", "ZEBRA", "PROXY", "MOUSE", "TOWER", "WIZARD", "SYNTAX"]


@gen(7, "Caesar cipher")
def c7_caesar(r):
    w, k = r.choice(CW), r.randint(3, 22)
    c = "".join(chr((ord(x) - 65 + k) % 26 + 65) for x in w)
    if r.random() < .5:
        return Q(f"Encrypt `{w}` with a Caesar cipher that shifts each letter {k} places forward.", ansstr(c), ["Count A as 0 and Z as 25, add the key and take MOD 26.", ", ".join(f"{a} to {b}" for a, b in zip(w, c)) + ".", f"The ciphertext is {c}."], marks=2)
    return Q(f"`{c}` was made with a Caesar cipher that shifts each letter {k} places forward. Decrypt it.", ansstr(w), [f"Move each letter back {k} places: subtract {k} and take MOD 26.", ", ".join(f"{b} to {a}" for a, b in zip(w, c)) + ".", f"The plaintext is {w}."], marks=2)


@gen(7, "Vernam cipher")
def c7_vernam(r):
    ch = chr(r.randint(65, 90)); p = format(ord(ch), "07b"); k = format(r.randint(5, 122), "07b"); c = format(int(p, 2) ^ int(k, 2), "07b")
    m = r.choice("edk")
    if m == "e": return Q(f"The letter `{ch}` is `{p}` in 7-bit ASCII. Encrypt it with the Vernam cipher using the key `{k}`. Give 7 bits.", bits(c), ["XOR each pair of bits: 1 where they differ and 0 where they match.", f"{p} XOR {k} is {c}."], marks=2)
    if m == "d": return Q(f"A Vernam cipher gave the ciphertext `{c}` with the key `{k}`. Find the 7 plaintext bits.", bits(p), ["XOR with the same key undoes the encryption.", f"{c} XOR {k} is {p}, which is the letter {ch}."], marks=2)
    return Q(f"A plaintext `{p}` was encrypted with the Vernam cipher to give `{c}`. Find the 7 bits of the key.", bits(k), ["Since plaintext XOR key gives the ciphertext, plaintext XOR ciphertext gives the key.", f"{p} XOR {c} is {k}."], marks=2)


@gen(7, "Number of keys")
def c7_keys(r):
    n = r.randint(4, 40); k = r.choice(["s", "a", "b"])
    if k == "s": return Q(f"{n} people want to exchange messages in private, with a separate symmetric key for every pair. How many keys are needed altogether?", ansint(n * (n - 1) // 2), [f"Each of the {n} people pairs with {n-1} others, and each pair is counted twice.", f"${n} \\times {n-1} \\div 2 = {n*(n-1)//2}$ keys."], marks=2)
    if k == "a": return Q(f"{n} people use asymmetric encryption, each with their own public and private key. How many keys are there altogether?", ansint(2 * n), ["Each person has 2 keys.", f"$2 \\times {n} = {2*n}$ keys."], marks=1)
    b = r.randint(6, 16)
    return Q(f"A symmetric cipher uses a {b}-bit key. How many different keys would a brute-force attack have to try at most?", ansint(2 ** b), ["Each bit can be 0 or 1.", f"$2^{{{b}}} = {2**b}$ keys."], marks=1)


@gen(7, "Hash functions")
def c7_hash(r):
    w = r.choice(CW)[:4]; m = r.choice([7, 11, 13, 17, 19, 23]); v = [ord(c) - 64 for c in w]
    if r.random() < .5:
        return Q(f"A simple hash function adds up the positions of the letters in the alphabet (A = 1, B = 2, up to Z = 26) and takes the total MOD {m}. Find the hash of `{w}`.", ansint(sum(v) % m), [f"The positions are {', '.join(map(str, v))}.", f"They add up to {sum(v)}.", f"${sum(v)} \\operatorname{{MOD}} {m} = {sum(v)%m}$."], marks=2)
    h = 0; st = []
    for x in v[:3]: n = (h * 5 + x) % m; st.append(f"${h} \\times 5 + {x} = {h*5+x}$, and MOD {m} gives {n}."); h = n
    return Q(f"A hash starts at 0. For each letter in turn (A = 1, B = 2, up to Z = 26) it becomes (hash × 5 + letter) MOD {m}. Find the hash of `{w[:3]}`.", ansint(h), [f"The letters are {', '.join(map(str, v[:3]))}."] + st[:-1] + [st[-1] + f" The hash is {h}."], marks=3)


@gen(7, "Choosing keys")
def c7_which(r):
    a, b = r.sample(["Asha", "Ben", "Chen", "Dina", "Ella", "Femi"], 2)
    K = [f"{x}'s {t} key" for x in (a, b) for t in ("public", "private")]
    q, i, ex = r.choice([(f"{a} wants to send {b} a message that only {b} can read. Which key does {a} encrypt it with?", 2, "Only the receiver's private key can then decrypt it."), (f"{a} has sent {b} a secret message using asymmetric encryption. Which key does {b} decrypt it with?", 3, "It was encrypted with the receiver's public key."),
                         (f"{a} signs a document digitally. Which key encrypts the hash?", 1, "Only the sender has it, so it proves who signed."), (f"{b} checks a digital signature made by {a}. Which key does {b} use on the signature?", 0, "It undoes the encryption made with the sender's private key.")])
    return mcq(r, q, K[i], [k for k in K if k != K[i]], ex)


@gen(7, "Lossy or lossless")
def c7_terms(r):
    return term_q(r, "Which term matches this description? {}.", [("Compression that rebuilds the original exactly", "Lossless compression"), ("Compression that removes some detail for good", "Lossy compression"), ("Replacing repeated sequences with references to a table", "Dictionary-based compression"), ("Replacing each run with a value and a count", "Run-length encoding"),
        ("The same key encrypts and decrypts", "Symmetric encryption"), ("A public key and a private key are used", "Asymmetric encryption"), ("A one-way function giving an output of fixed size", "Hashing"), ("Shifting every letter by the same number of places", "Caesar cipher"), ("XOR with a random key used only once", "Vernam cipher"),
        ("A document showing who owns a public key", "Digital certificate"), ("A hash encrypted with the sender's private key", "Digital signature")])


# ================================================================== Boolean expression trees for chapters 8 and 9
def V(x): return ("v", x)
def N(x): return x[1] if x[0] == "n" else ("n", x)
def A(*x): return ("a",) + x
def O(*x): return ("o",) + x
def X(a, b): return ("x", a, b)


def tex(e, top=True):
    k = e[0]
    if k == "v": return e[1]
    if k == "c": return str(e[1])
    if k == "n": return r"\overline{" + tex(e[1]) + "}"
    if k == "a": return r" \cdot ".join(tex(x) if x[0] in "vnca" else f"({tex(x)})" for x in e[1:])
    if k == "o": return " + ".join(tex(x) if x[0] != "x" else f"({tex(x)})" for x in e[1:])
    return r" \oplus ".join(tex(x) if x[0] in "vnc" else f"({tex(x)})" for x in e[1:])


def ev(e, d):
    k = e[0]
    if k == "v": return d[e[1]]
    if k == "c": return e[1]
    if k == "n": return 1 - ev(e[1], d)
    z = [ev(x, d) for x in e[1:]]
    return int(all(z)) if k == "a" else int(any(z)) if k == "o" else z[0] ^ z[1]


def col(e, names="ABC"):
    return "".join(str(ev(e, dict(zip(names, v)))) for v in product((0, 1), repeat=len(names)))


def lits(r, names, neg=.35):
    return [N(V(x)) if r.random() < neg else V(x) for x in names]


def rand_expr(r, names="ABC"):
    a, b, c = lits(r, r.sample(names, 3))
    e = r.choice([O(A(a, b), c), A(O(a, b), c), A(X(a, b), c), O(X(a, b), c), X(A(a, b), c), O(("n", A(a, b)), c), A(("n", O(a, b)), c), ("n", O(A(a, b), c)), O(A(a, b), A(b, c)), A(O(a, b), O(b, c)), X(O(a, b), c), ("n", A(O(a, b), c)), O(A(a, b), A(N(a), c))])
    return e if col(e, names).count("1") not in (0, 2 ** len(names)) else rand_expr(r, names)


# ================================================================== 8 Logic gates
@gen(8, "Truth tables")
def c8_col(r):
    e = rand_expr(r); c = col(e)
    return Q(f"Write the output column of the truth table for $Q = {tex(e)}$ as 8 bits, with the rows in the order ABC = 000, 001, 010, 011, 100, 101, 110, 111.", bits(c), ["Work out each gate for each row, from the inside of the expression outwards.", "Q is 1 in rows " + ", ".join(format(i, "03b") for i, x in enumerate(c) if x == "1") + ".", f"The column is {c}."], marks=3)


@gen(8, "Truth tables")
def c8_count(r):
    n = r.choice(["ABC", "ABCD"]); a = lits(r, n)
    if n == "ABC": e = rand_expr(r)
    else: e = r.choice([O(A(a[0], a[1]), A(a[2], a[3])), A(O(a[0], a[1]), O(a[2], a[3])), O(A(a[0], a[1], a[2]), a[3]), A(X(a[0], a[1]), O(a[2], a[3])), O(X(a[0], a[1]), A(a[2], a[3]))])
    c = col(e, n); k = c.count("1")
    return Q(f"For how many of the {2**len(n)} input combinations is $Q = {tex(e)}$ equal to 1?", ansint(k), [f"With {len(n)} inputs there are {2**len(n)} rows.", "Q is 1 for " + ", ".join(format(i, f"0{len(n)}b") for i, x in enumerate(c) if x == "1") + f" (in the order {n}).", f"That is {k} combinations."], marks=3)


@gen(8, "Following a circuit")
def c8_eval(r):
    G = {"AND": lambda a, b: a & b, "OR": lambda a, b: a | b, "XOR": lambda a, b: a ^ b, "NAND": lambda a, b: 1 - (a & b), "NOR": lambda a, b: 1 - (a | b)}
    g = [r.choice(list(G)) for _ in range(4)]; a, b, c, d = (r.randint(0, 1) for _ in range(4))
    p = G[g[0]](a, b); q = G[g[1]](c, d); s = G[g[2]](p, q); t = G[g[3]](s, a)
    return Q(f"In a circuit, gate 1 is {g[0]} with inputs A and B. Gate 2 is {g[1]} with inputs C and D. Gate 3 is {g[2]} with inputs from gates 1 and 2. Gate 4 is {g[3]} with inputs from gate 3 and A. When A = {a}, B = {b}, C = {c} and D = {d}, write the outputs of gates 1, 2, 3 and 4 in order, separated by commas.", ansseq([p, q, s, t]),
             [f"Gate 1: {a} {g[0]} {b} = {p}.", f"Gate 2: {c} {g[1]} {d} = {q}.", f"Gate 3: {p} {g[2]} {q} = {s}.", f"Gate 4: {s} {g[3]} {a} = {t}.", f"The outputs are {p}, {q}, {s}, {t}."], marks=4)


@gen(8, "Adders")
def c8_ripple(r):
    a, b, c0 = r.randint(1, 15), r.randint(1, 15), r.randint(0, 1); c, cs, S = c0, [], []
    for i in range(4):
        t = (a >> i & 1) + (b >> i & 1) + c; S.append(t & 1); c = t >> 1; cs.append(c)
    s = "".join(map(str, S[::-1])); st = [f"Column {i}: ${a>>i&1} + {b>>i&1} + {([c0]+cs)[i]}$ gives sum {S[i]}, carry {cs[i]}." for i in range(4)]
    if r.random() < .5:
        return Q(f"A 4-bit ripple-carry adder adds `{a:04b}` and `{b:04b}` with a first carry in of {c0}. List the carry out of each of the four full adders, starting from the rightmost column, separated by commas.", ansseq(cs), st + [f"The carries are {', '.join(map(str, cs))}."], marks=3)
    return Q(f"A 4-bit ripple-carry adder adds `{a:04b}` and `{b:04b}` with a first carry in of {c0}. Give the 4 sum bits and then the final carry out, separated by a comma.", ansseq([s, c]), st + [f"The answer is {s}, {c}."], marks=3)


@gen(8, "D-type flip-flop")
def c8_dff(r):
    n = r.randint(6, 8); q0 = r.randint(0, 1)
    clk = [0]
    for _ in range(n - 1): clk.append(r.choice([0, 1, 1 - clk[-1], 1 - clk[-1]]))
    d = [r.randint(0, 1) for _ in range(n)]; q, out, ed = q0, [], []
    for i in range(n):
        if i and clk[i] and not clk[i - 1]: q = d[i]; ed.append(i + 1)
        out.append(q)
    if len(ed) < 2 or len(set(out)) < 2: return None
    return Q(f"A D-type flip-flop is triggered by the rising edge of its clock. At the start Q = {q0}. At time steps 1 to {n} the clock is `{''.join(map(str, clk))}` and D is `{''.join(map(str, d))}`. If the clock goes from 0 to 1 between two steps, Q takes the value of D at the later step. Write the value of Q at each step as {n} bits.", bits("".join(map(str, out))),
             [f"Rising edges happen on reaching steps {', '.join(map(str, ed))}.", "At each of those steps Q copies D, and at every other step it keeps its value.", f"Q is {''.join(map(str, out))}."], marks=3)


@gen(8, "NAND circuits")
def c8_nand(r):
    n = r.randint(2, 12); k, w = r.choice([("AND", 2), ("OR", 3), ("XOR", 4), ("NOT", 1)]); k2, w2 = r.choice([("AND", 2), ("OR", 3), ("XOR", 4), ("NOT", 1)]); m = r.randint(2, 12)
    if k == k2: return None
    return Q(f"In NAND gates, a NOT costs 1, an AND costs 2, an OR costs 3 and an XOR costs 4. A circuit has {n} {k} gates and {m} {k2} gates. If each is replaced separately with no sharing, how many NAND gates are needed?", ansint(n * w + m * w2), [f"${n} \\times {w} = {n*w}$ for the {k} gates.", f"${m} \\times {w2} = {m*w2}$ for the {k2} gates.", f"The total is {n*w+m*w2}."], marks=2)


@gen(8, "Naming a gate")
def c8_gate(r):
    G = {"AND": "0001", "OR": "0111", "XOR": "0110", "NAND": "1110", "NOR": "1000"}
    k = r.choice(list(G)); t = G[k]
    q = r.choice([f"With inputs AB = 00, 01, 10 and 11, a gate gives the outputs {', '.join(t)}. Which gate is it?", f"A single gate has outputs {', '.join(t[::-1])} for inputs AB = 11, 10, 01 and 00, in that order. Which gate is it?", f"The number of input pairs for which a gate gives 1 is {t.count('1')}, and it gives {t[0]} for 00 and {t[3]} for 11. Which gate is it?"])
    w = [x for x in G if x != k]; r.shuffle(w)
    return mcq(r, q, k, w, f"The outputs of {k} for 00, 01, 10, 11 are {', '.join(t)}.")


@gen(8, "Sum of products")
def c8_sop(r):
    v = [r.randint(0, 1) for _ in range(3)]; f = lambda u: tex(A(*[V(n) if x else N(V(n)) for n, x in zip("ABC", u)]))
    inv = [1 - x for x in v]; one = list(v); one[r.randrange(3)] ^= 1
    w = [f(inv), f(one), " + ".join(tex(V(n) if x else N(V(n))) for n, x in zip("ABC", v)), r"\overline{" + f(v) + "}"]
    q = r.choice(["A truth table has the output 1 for the row A = {}, B = {}, C = {}. Which term stands for this row in a sum of products?", "Which expression is equal to 1 only when A = {}, B = {} and C = {}?"]).format(*v)
    return mcq(r, q, f"${f(v)}$", [f"${x}$" for x in w], "Join the three inputs with AND, inverting each input that is 0 in the row.")


# ================================================================== 9 Boolean algebra
@gen(9, "Simplifying expressions")
def c9_simp(r):
    x, y, z = lits(r, r.sample("ABC", 3), .4); nx, ny, nz = N(x), N(y), N(z); c0, c1 = ("c", 0), ("c", 1)
    e, a, why = r.choice([(O(A(x, y), A(x, ny)), x, "Take out the common factor and use the complement law."), (O(x, A(x, y)), x, "This is the absorption law."), (O(x, A(nx, y)), O(x, y), "Use the second distributive law."), (A(O(x, y), O(x, ny)), x, "Expand, or use the second distributive law."),
        (A(x, O(nx, y)), A(x, y), "Expand: the first product is 0."), (O(A(x, y), A(x, O(y, z)), A(y, O(y, z))), O(y, A(x, z)), "Expand, then absorb every term containing the single variable."), (A(O(x, y), O(x, z)), O(x, A(y, z)), "This is the second distributive law."), (O(x, y, A(nx, ny)), c1, "The last term is the complement of the OR of the first two."),
        (A(O(x, y), nx, ny), c0, "The last two factors are the complement of the bracket."), (O(A(x, y), A(nx, y), A(x, ny)), O(x, y), "The only row giving 0 is where both are 0."), (A(x, O(x, y), O(nx, z)), A(x, z), "Absorb first, then expand."), (O(A(x, y, z), A(x, y, nz)), A(x, y), "Take out the common factor and use the complement law."), (A(O(x, y), O(nx, y)), y, "Expand, or use the second distributive law.")])
    pool = [x, y, nx, ny, O(x, y), A(x, y), O(nx, y), O(x, ny), A(nx, y), A(x, ny), O(y, A(x, z)), A(x, z), O(x, z), O(x, A(y, z)), c0, c1]
    r.shuffle(pool); seen, w = {col(a)}, []
    for p in pool:
        if col(p) not in seen: seen.add(col(p)); w.append(p)
    assert col(e) == col(a)
    return mcq(r, f"Which is the simplest form of ${tex(e)}$?", f"${tex(a)}$", [f"${tex(p)}$" for p in w], why + f" The result is ${tex(a)}$.")


@gen(9, "De Morgan's laws")
def c9_dm(r):
    x, y, z = lits(r, r.sample("ABCD", 3), .4); nx, ny, nz = N(x), N(y), N(z)
    e, a = r.choice([(("n", O(x, y)), A(nx, ny)), (("n", A(x, y)), O(nx, ny)), (("n", O(A(x, y), z)), A(O(nx, ny), nz)), (("n", A(O(x, y), z)), O(A(nx, ny), nz)), (("n", O(x, y, z)), A(nx, ny, nz)), (("n", A(x, y, z)), O(nx, ny, nz))])
    n = "ABCD"; seen, w = {col(a, n)}, []
    pool = [O(nx, ny), A(nx, ny), A(x, y), O(x, y), O(A(nx, ny), nz), A(O(nx, ny), nz), O(nx, ny, nz), A(nx, ny, nz), A(O(nx, ny), z), O(A(nx, ny), z)]
    pool = pool[4:] if "z" and any(t in tex(e) for t in [tex(z)]) and len({c for c in tex(e) if c in n}) == 3 else pool[:4]
    pool = pool + [A(nx, y), O(x, ny)] if len(pool) == 4 else pool
    r.shuffle(pool)
    for p in pool:
        if col(p, n) not in seen: seen.add(col(p, n)); w.append(p)
    return mcq(r, f"Use De Morgan's laws. Which expression is equal to ${tex(e)}$?", f"${tex(a)}$", [f"${tex(p)}$" for p in w], f"Break the bar and change the sign, keeping brackets where needed: ${tex(a)}$.")


@gen(9, "Checking with a truth table")
def c9_col(r):
    e = rand_expr(r); c = col(e); k = [i for i, x in enumerate(c) if x == "1"]
    if r.random() < .5:
        return Q(f"The input combinations ABC are numbered 0 to 7 by reading them as a binary number, with A as the most significant bit. List, in ascending order and separated by commas, the numbers for which $F = {tex(e)}$ is 1.", ansseq(k), ["Fill in the truth table for F.", "F is 1 for ABC = " + ", ".join(format(i, "03b") for i in k) + ".", f"The numbers are {', '.join(map(str, k))}."], marks=3)
    return Q(f"Write the column for $F = {tex(e)}$ in a truth table as 8 bits, with ABC in the order 000, 001, up to 111.", bits(c), ["Split any bar with De Morgan first if that makes it easier.", "F is 1 for ABC = " + ", ".join(format(i, "03b") for i in k) + ".", f"The column is {c}."], marks=3)


GRAY = ["00", "01", "11", "10"]


@gen(9, "Filling in a Karnaugh map")
def c9_row(r):
    e = rand_expr(r); a = r.randint(0, 1); c = col(e); row = "".join(c[int(f"{a}{g}", 2)] for g in GRAY)
    return Q(f"A Karnaugh map for $F = {tex(e)}$ has A down the side and BC along the top in the order 00, 01, 11, 10. Write the four entries of the row A = {a}, from left to right, as 4 bits.", bits(row), [f"Put A = {a} into F and work out each column.", *[f"BC = {g}: F = {x}." for g, x in zip(GRAY, row)], f"The row is {row}."], marks=3)


def _group(r, k):
    """A product term on ABCD with 4-k letters, as {letter: value}."""
    keep = r.sample("ABCD", 4 - k)
    return {c: r.randint(0, 1) for c in sorted(keep)}


def _tex_group(g):
    return tex(A(*[V(c) if v else N(V(c)) for c, v in g.items()])) if len(g) > 1 else tex([V(c) if v else N(V(c)) for c, v in g.items()][0])


@gen(9, "Reading a Karnaugh map")
def c9_kmap(r):
    k = r.choice([1, 2, 2, 2, 3]); g = _group(r, k)
    on = lambda ab, cd: int(all(dict(zip("ABCD", ab + cd))[c] == str(v) for c, v in g.items()))
    t = "\n\n| AB, CD | 00 | 01 | 11 | 10 |\n|---|---|---|---|---|\n" + "\n".join(f"| **{ab}** | " + " | ".join(str(on(ab, cd)) for cd in GRAY) + " |" for ab in GRAY) + "\n\n"
    w = []
    for _ in range(30):
        h = dict(g); c = r.choice(list(h))
        if r.random() < .5: h[c] ^= 1
        else:
            o = [x for x in "ABCD" if x not in h]
            v = h.pop(c); h[r.choice(o)] = v
        h = {c: h[c] for c in sorted(h)}
        if h != g: w.append(f"${_tex_group(h)}$")
    return mcq(r, f"A Karnaugh map has AB down the side and CD along the top.{t}The 1s form a single group. Which expression does it give?", f"${_tex_group(g)}$", w, f"Keep only the variables that do not change in the group: ${_tex_group(g)}$.")


@gen(9, "Sizes of groups")
def c9_letters(r):
    n = r.randint(3, 6); k = r.randint(0, n - 1); c = 2 ** k
    if r.random() < .5:
        return Q(f"A group of {c} cell{'s' * (c > 1)} is made on a Karnaugh map with {n} variables. How many variables appear in the term for this group?", ansint(n - k), [f"${c} = 2^{k}$, so {k} variable{' is' if k == 1 else 's are'} removed.", f"${n} - {k} = {n-k}$."], marks=2)
    return Q(f"A term with {n-k} letter{'s' * (n-k > 1)} is read from a Karnaugh map with {n} variables. How many cells are in its group?", ansint(c), [f"The number of variables removed is ${n} - {n-k} = {k}$.", f"The group has $2^{k} = {c}$ cell{'s' * (c > 1)}."], marks=2)


@gen(9, "Counting ones")
def c9_cells(r):
    g1, g2 = _group(r, r.choice([1, 2])), _group(r, r.choice([1, 2]))
    if g1 == g2: return None
    S = [{v for v in product((0, 1), repeat=4) if all(v["ABCD".index(c)] == x for c, x in g.items())} for g in (g1, g2)]
    u, i = len(S[0] | S[1]), len(S[0] & S[1])
    return Q(f"How many cells of a four-variable Karnaugh map (A, B, C, D) contain a 1 for $F = {_tex_group(g1)} + {_tex_group(g2)}$?", ansint(u), [f"The first term covers {len(S[0])} cells and the second covers {len(S[1])}.", f"They share {i} cell{'' if i == 1 else 's'}.", f"${len(S[0])} + {len(S[1])} - {i} = {u}$ cells."], marks=3)


@gen(9, "Testing equivalence")
def c9_diff(r):
    x, y, z = lits(r, r.sample("ABC", 3), .4)
    e, f = r.choice([(("n", A(x, y)), A(N(x), N(y))), (O(x, A(y, z)), A(O(x, y), z)), (("n", O(x, y)), O(N(x), N(y))), (O(x, y), X(x, y)), (O(A(x, y), z), A(x, O(y, z))), (O(x, A(N(x), y)), A(O(x, y), O(x, z))), (X(x, y), O(A(x, N(y)), z)), (A(x, O(y, z)), O(A(x, y), z))])
    a, b = col(e), col(f); d = [format(i, "03b") for i in range(8) if a[i] != b[i]]
    if not d: return None
    return Q(f"A student claims that $F = {tex(e)}$ and $G = {tex(f)}$ are equivalent. For how many of the 8 combinations of A, B and C do F and G have different values?", ansint(len(d)), [f"In the order ABC = 000 to 111, F is {a}.", f"In the same order, G is {b}.", f"They differ for {', '.join(d)}.", f"That is {len(d)} combinations, so the claim is false."], marks=4)


@gen(9, "Naming the law")
def c9_law(r):
    x, y, z = (V(c) for c in r.sample("ABCD", 3)); c0, c1 = ("c", 0), ("c", 1)
    B = [(O(x, A(x, y)), x, "Absorption"), (A(x, O(x, y)), x, "Absorption"), (O(x, N(x)), c1, "Complement"), (A(x, N(x)), c0, "Complement"), (O(x, x), x, "Idempotent"), (A(x, x), x, "Idempotent"), (O(x, c0), x, "Identity"), (A(x, c1), x, "Identity"), (A(x, O(y, z)), O(A(x, y), A(x, z)), "Distributive"), (O(x, A(y, z)), A(O(x, y), O(x, z)), "Distributive"),
         (("n", O(x, y)), A(N(x), N(y)), "De Morgan"), (("n", A(x, y)), O(N(x), N(y)), "De Morgan"), (O(x, c1), c1, "Null"), (A(x, c0), c0, "Null")]
    a, b, n = r.choice(B); w = [t for t in ["Absorption", "Complement", "Idempotent", "Identity", "Distributive", "De Morgan", "Null"] if t != n]; r.shuffle(w)
    return mcq(r, f"Which law is used in this step? ${tex(a)} = {tex(b)}$", n, w, f"This is the {n if n == 'De Morgan' else n.lower()} law.")


# ================================================================== 10 CPU and assembly
def lmc(lines, inputs=()):
    """Run an LMC program given as (label, op, arg); returns outputs and final memory."""
    addr = {l: i for i, (l, _, _) in enumerate(lines) if l}
    mem = {i: int(a or 0) for i, (_, op, a) in enumerate(lines) if op == "DAT"}
    pc = acc = n = 0; out, inp = [], list(inputs)
    while n < 5000:
        n += 1
        _, op, a = lines[pc]; pc += 1
        t = addr.get(a)
        if op == "LDA": acc = mem[t]
        elif op == "STA": mem[t] = acc
        elif op == "ADD": acc += mem[t]
        elif op == "SUB": acc -= mem[t]
        elif op == "INP": acc = inp.pop(0)
        elif op == "OUT": out.append(acc)
        elif op == "BRA": pc = t
        elif op == "BRZ": pc = t if acc == 0 else pc
        elif op == "BRP": pc = t if acc >= 0 else pc
        elif op == "HLT": return out, {l: mem[i] for l, i in addr.items() if i in mem}
    raise RuntimeError("LMC program did not halt")


def asm(lines):
    return code("\n".join(f"{l or '':<7}{op:<5}{a if a is not None else ''}".rstrip() for l, op, a in lines), "text")


LMCNOTE = "This program uses the Little Man Computer instructions."


@gen(10, "Tracing assembly language")
def c10_line(r):
    x, y, z = r.randint(5, 60), r.randint(2, 40), r.randint(1, 30)
    ops = [("ADD", "y"), ("SUB", "y"), ("ADD", "x"), ("ADD", "z"), ("SUB", "z")]
    p, q, s = r.choice(ops), r.choice(ops), r.choice(ops)
    L = [(None, "LDA", "x"), (None, *p), (None, "STA", "z"), (None, *q), (None, *s), (None, "OUT", None), (None, "HLT", None), ("x", "DAT", str(x)), ("y", "DAT", str(y)), ("z", "DAT", str(z))]
    out = lmc(L)[0][0]
    if out < 0: return None
    d = {"x": x, "y": y, "z": z}; acc = x; st = [f"LDA x loads {x}."]
    for i, (o, a) in enumerate((p, q, s)):
        acc += d[a] if o == "ADD" else -d[a]; st.append(f"{o} {a} gives {acc}.")
        if acc < 0: return None
        if i == 0: d["z"] = acc; st.append(f"STA z changes z to {acc}.")
    return Q(LMCNOTE + asm(L) + "\nWhat number is output?", ansint(out), st + [f"The output is {out}."], marks=3)


@gen(10, "Loops in assembly language")
def c10_loop(r):
    a, b, s = r.randint(2, 15), r.randint(2, 7), r.randint(0, 9); op = r.choice(["ADD", "ADD", "SUB"])
    if op == "SUB": s = a * b + r.randint(0, 20)
    L = [("loop", "LDA", "n"), (None, "BRZ", "end"), (None, "SUB", "one"), (None, "STA", "n"), (None, "LDA", "t"), (None, op, "a"), (None, "STA", "t"), (None, "BRA", "loop"), ("end", "LDA", "t"), (None, "OUT", None), (None, "HLT", None), ("n", "DAT", str(b)), ("a", "DAT", str(a)), ("t", "DAT", str(s)), ("one", "DAT", "1")]
    out = lmc(L)[0][0]
    return Q(LMCNOTE + asm(L) + "\nWhat number is output?", ansint(out), [f"The loop runs until n reaches 0, which is {b} times.", f"Each pass {'adds ' + str(a) + ' to' if op == 'ADD' else 'takes ' + str(a) + ' from'} t.", f"${s} {'+' if op == 'ADD' else '-'} {b} \\times {a} = {out}$, so the output is {out}."], marks=3)


@gen(10, "Branches in assembly language")
def c10_seq(r):
    a, d = r.randint(8, 30), r.randint(3, 8)
    L = [(None, "INP", None), ("top", "SUB", "d"), (None, "BRP", "show"), (None, "HLT", None), ("show", "OUT", None), (None, "BRA", "top"), ("d", "DAT", str(d))]
    out = lmc(L, [a])[0]
    if not 2 <= len(out) <= 7: return None
    return Q(LMCNOTE + " BRP branches when the accumulator is zero or positive." + asm(L) + f"\nThe input is {a}. List the numbers output, in order, separated by commas.", ansseq(out), [f"Each pass takes {d} from the accumulator.", f"The values are {', '.join(map(str, out))} and then {out[-1]-d}, which is negative, so the program halts.", f"The output is {', '.join(map(str, out))}."], marks=3)


@gen(10, "AQA assembly language")
def c10_aqa(r):
    a, b, n, k = r.randint(1, 12), r.randint(1, 9), r.randint(2, 6), r.choice(["add", "shift", "mix"])
    x, y, i, body = a, b, n, {"add": "ADD R0, R0, R1", "shift": "LSL R0, R0, #1", "mix": "ADD R0, R0, R2"}[k]
    if k == "shift": n = i = r.randint(2, 4)
    for _ in range(n):
        x = x + y if k == "add" else x * 2 if k == "shift" else x + i
        i -= 1
    src = f"        MOV R0, #{a}\n        MOV R1, #{b}\n        MOV R2, #{n}\nloop:   {body}\n        SUB R2, R2, #1\n        CMP R2, #0\n        BNE loop\n        HALT"
    say = {"add": f"adds R1 = {b} to R0", "shift": "doubles R0 with a left shift", "mix": f"adds R2 to R0, with R2 going from {n} down to 1"}[k]
    return Q("In this program # marks an immediate value, and BNE branches if the values compared are not equal. The first register named in ADD, SUB and LSL receives the result." + code(src, "text") + "\nWhat value is in R0 at the end?", ansint(x), [f"The loop runs {n} times, until R2 is 0.", f"Each pass {say}.", f"R0 ends as {x}."], marks=3)


@gen(10, "Addressing modes")
def c10_addr(r):
    ix = r.randint(1, 5); a, b = r.sample(range(20, 60), 2)
    while a + ix == b: b += 7
    m = {a: b, b: r.randint(1, 19), a + ix: r.randint(61, 99)}
    if b in (a, a + ix): return None
    e = r.choice([x for x in range(20, 70) if x not in m]); m[e] = r.randint(1, 99)
    T = ", ".join(f"location {k} holds {m[k]}" for k in sorted(m)); mode = r.choice(["direct", "indirect", "indexed", "immediate"])
    v = {"direct": m[a], "indirect": m[m[a]], "indexed": m[a + ix], "immediate": a}[mode]
    st = {"direct": [f"The operand {a} is the address of the data.", f"Location {a} holds {v}."], "indirect": [f"Location {a} holds {b}, which is the address of the data.", f"Location {b} holds {v}."], "indexed": [f"The address is ${a} + {ix} = {a+ix}$.", f"Location {a+ix} holds {v}."], "immediate": ["The operand is the value itself.", f"The value is {v}."]}[mode]
    return Q(f"In memory, {T}. The index register holds {ix}. A load instruction has the operand {a}. What value is loaded with {mode} addressing?", ansint(v), st, marks=2)


@gen(10, "Buses and instruction formats")
def c10_fmt(r):
    k = r.choice(["addr", "op", "opd", "bytes"])
    if k == "addr":
        n = r.randint(10, 24); return Q(f"A processor has {n} address lines. How many different memory locations can it address?", ansint(2 ** n), ["Each line carries one bit of the address.", f"$2^{{{n}}} = {2**n}$ locations."], marks=1)
    w = r.choice([12, 16, 24]); o = r.randint(4, 8)
    if k == "op": return Q(f"An instruction is {w} bits long. The operand uses {w-o} bits and the rest is the opcode. How many different operations can there be at most?", ansint(2 ** o), [f"The opcode has ${w} - {w-o} = {o}$ bits.", f"$2^{o} = {2**o}$ operations."], marks=2)
    if k == "opd":
        c = r.randint(2 ** (o - 1) + 1, 2 ** o); return Q(f"An instruction is {w} bits long and the processor has {c} different operations. The opcode uses as few bits as possible, and the remaining bits hold one direct address. How many locations can be addressed?", ansint(2 ** (w - o)), [f"$2^{o-1} = {2**(o-1)}$ is too few and $2^{o} = {2**o}$ is enough, so the opcode has {o} bits.", f"The operand has ${w} - {o} = {w-o}$ bits.", f"$2^{{{w-o}}} = {2**(w-o)}$ locations."], marks=3)
    d = r.choice([16, 32, 64]); n = r.randint(3, 60) * 8
    return Q(f"A data bus is {d} bits wide. How many transfers are needed to move {n} bytes?", ansint(-(-n * 8 // d)), [f"Each transfer moves ${d} \\div 8 = {d//8}$ bytes.", f"${n} \\div {d//8}$, rounded up if needed, is {-(-n*8//d)} transfers."], marks=2)


@gen(10, "Pipelining")
def c10_pipe(r):
    n, s = r.randint(5, 200), r.randint(3, 6)
    p, t = n * s, s + n - 1
    if r.random() < .4: return Q(f"{n} instructions go through a {s}-stage pipeline. Each stage takes one clock cycle and there are no stalls. How many cycles are needed?", ansint(t), [f"The first instruction takes {s} cycles.", f"The other {n-1} each finish one cycle later.", f"${s} + {n-1} = {t}$ cycles."], marks=2)
    if r.random() < .5: return Q(f"{n} instructions each need {s} stages of one clock cycle. How many cycles are saved by using a {s}-stage pipeline with no stalls?", ansint(p - t), [f"Without a pipeline: ${n} \\times {s} = {p}$ cycles.", f"With a pipeline: ${s} + {n-1} = {t}$ cycles.", f"${p} - {t} = {p-t}$ cycles saved."], marks=3)
    b = r.randint(2, 9)
    return Q(f"{n} instructions run in a {s}-stage pipeline with one cycle per stage. {b} taken branches each waste {s-1} cycles through flushing, and there are no other stalls. How many cycles are needed?", ansint(t + b * (s - 1)), [f"Without stalls: ${s} + {n-1} = {t}$ cycles.", f"Flushing adds ${b} \\times {s-1} = {b*(s-1)}$ cycles.", f"The total is {t+b*(s-1)} cycles."], marks=3)


@gen(10, "Processor speed")
def c10_time(r):
    f, c, n = r.choice([1, 2, 2.5, 4, 5]), r.randint(1, 6), r.choice([2, 4, 5, 6, 8, 10, 12, 15, 20])
    v = n * c / f
    return Q(f"A program executes {n} billion instructions ({n} × 10⁹) at an average of {c} clock cycle{'s' * (c > 1)} each on a {f} GHz processor. How long does it take in seconds?", exact(v), [f"Cycles needed: ${n} \\times {c} = {n*c}$ billion.", f"The clock gives {f} billion cycles each second.", f"${n*c} \\div {f} = {exact(v)[1]}$ seconds."], marks=2)


@gen(10, "Registers and components")
def c10_reg(r):
    return term_q(r, "Which part of the computer is described? {}.", [("Holds the address of the next instruction", "Program counter"), ("Holds the address about to be read from or written to", "Memory address register"), ("Holds data that has just come from memory", "Memory data register"), ("Holds the instruction being executed", "Current instruction register"), ("Carries out calculations and logical operations", "Arithmetic logic unit"),
        ("Decodes instructions and sends signals to other parts", "Control unit"), ("Holds the result of the latest calculation in the Little Man Computer", "Accumulator"), ("Carries addresses from the processor to memory", "Address bus"), ("Carries instructions and data in both directions", "Data bus"), ("Carries read and write signals", "Control bus"), ("Fast memory that keeps recently used data near the processor", "Cache"), ("Holds flags such as zero, negative and overflow", "Status register")])


# ================================================================== 11 Operating systems and translators
def _jobs(r, n=None, lo=1, hi=9):
    n = n or r.randint(3, 4)
    return list(zip("ABCDE", r.sample(range(lo, hi + 1), n)))


def _say(jobs):
    return ", ".join(f"{a} ({b})" for a, b in jobs)


@gen(11, "Paging")
def c11_page(r):
    S = r.choice([256, 512, 1024, 2048, 4096]); n = r.randint(4, 6); T = r.sample(range(1, 20), n); p = r.randrange(n); d = r.randint(1, S - 1); a = p * S + d; f = T[p]
    if r.random() < .3: return Q(f"The page size is {S} bytes. Give the page number and the offset for the logical address {a}, in that order, separated by a comma. Pages are numbered from 0.", ansseq([p, d]), [f"${a} \\operatorname{{DIV}} {S} = {p}$.", f"${a} \\operatorname{{MOD}} {S} = {d}$.", f"The answer is {p}, {d}."], marks=2)
    return Q(f"The page size is {S} bytes. The page table maps " + ", ".join(f"page {i} to frame {x}" for i, x in enumerate(T)) + f". Find the physical address for the logical address {a}.", ansint(f * S + d), [f"Page: ${a} \\operatorname{{DIV}} {S} = {p}$.", f"Offset: ${a} \\operatorname{{MOD}} {S} = {d}$.", f"Page {p} is in frame {f}.", f"${f} \\times {S} + {d} = {f*S+d}$."], marks=4)


@gen(11, "Paging")
def c11_need(r):
    S = r.choice([2, 4, 8, 16]); M = r.randint(20, 400)
    if M % S == 0: return None
    n = -(-M // S)
    if r.random() < .5: return Q(f"A program of {M} KB is loaded using {S} KB pages. How many pages does it need?", ansint(n), [f"${M} \\div {S} = {exact(M/S)[1]}$.", f"Round up, because the last page is only partly used: {n} pages."], marks=1)
    return Q(f"A program of {M} KB is loaded using {S} KB pages. How many KB are wasted in the last page?", ansint(n * S - M), [f"${M} \\div {S} = {exact(M/S)[1]}$, so {n} pages are needed.", f"They hold ${n} \\times {S} = {n*S}$ KB.", f"${n*S} - {M} = {n*S-M}$ KB are wasted."], marks=2)


@gen(11, "Round robin")
def c11_rr(r):
    J = _jobs(r); s = r.choice([2, 3]); q, t, done, tl = list(J), 0, {}, []
    while q:
        a, l = q.pop(0); u = min(s, l); tl.append(f"{a} {t} to {t+u}"); t += u
        if l > u: q.append((a, l - u))
        else: done[a] = t
    fin = sorted(done, key=done.get)
    if r.random() < .5:
        return Q(f"Processes arrive together at time 0 and join the queue in this order, with the time each needs in brackets: {_say(J)}. They are scheduled by round robin with a time slice of {s}. A process that finishes early gives up the rest of its slice, and switching takes no time. List the completion times of {', '.join(a for a, _ in J)}, in that order, separated by commas.", ansseq([done[a] for a, _ in J]), ["The order of running is " + "; ".join(tl) + ".", *[f"{a} finishes at {done[a]}." for a in fin], f"The answer is {', '.join(str(done[a]) for a, _ in J)}."], marks=4)
    return Q(f"Processes arrive together at time 0 and join the queue in this order, with the time each needs in brackets: {_say(J)}. They are scheduled by round robin with a time slice of {s}. A process that finishes early gives up the rest of its slice, and switching takes no time. List the processes in the order in which they finish, separated by commas.", ansseq(fin), ["The order of running is " + "; ".join(tl) + ".", "They finish at " + ", ".join(f"{a} {done[a]}" for a in fin) + ".", f"The order is {', '.join(fin)}."], marks=3)


@gen(11, "Comparing schedules")
def c11_mean(r):
    J = _jobs(r, 4, 1, 12); k = r.choice(["fcfs", "sjf", "wait"]); O_ = J if k == "fcfs" else sorted(J, key=lambda x: x[1]); t, c = 0, {}
    for a, b in O_: t += b; c[a] = t
    name = "first come first served" if k == "fcfs" else "shortest job first"
    base = f"Jobs arrive together at time 0 and join the queue in this order, with the time each needs in brackets: {_say(J)}. They are run by {name}, each to completion. "
    if k == "wait":
        w = [c[a] - b for a, b in J]; v = sum(w) / 4
        return Q(base + "Find the mean waiting time (completion time minus the time needed).", exact(v), ["The order is " + ", ".join(a for a, _ in O_) + ".", f"Waiting times for {', '.join(a for a, _ in J)}: {', '.join(map(str, w))}.", f"The mean is ${sum(w)} \\div 4 = {exact(v)[1]}$."], marks=3)
    v = sum(c.values()) / 4
    return Q(base + "Find the mean completion time.", exact(v), ["The order is " + ", ".join(a for a, _ in O_) + ".", f"They finish at {', '.join(str(c[a]) for a, _ in O_)}.", f"The mean is ${sum(c.values())} \\div 4 = {exact(v)[1]}$."], marks=3)


@gen(11, "Interrupts")
def c11_int(r):
    P = r.sample(range(2, 9), 2); names = r.sample(["a printer", "a disk", "a timer", "a keyboard", "a network card"], 2); L = r.randint(4, 9); L2 = r.randint(2, 6); s = r.randint(5, 20); g = r.randint(1, L - 1)
    hi = P[1] > P[0]
    f1 = s + L + (L2 if hi else 0); f2 = s + g + L2 if hi else s + L + L2
    return Q(f"A program of priority 1 is running. At time {s} an interrupt from {names[0]} (priority {P[0]}) arrives, and its service routine needs {L} ms. At time {s+g} an interrupt from {names[1]} (priority {P[1]}) arrives, and its routine needs {L2} ms. A higher number is a higher priority, times are in ms, and saving registers takes no time. Give the times at which the first and the second routine finish, in that order, separated by a comma.", ansseq([f1, f2]),
             [(f"Priority {P[1]} is higher than {P[0]}, so the first routine is paused and its registers are pushed onto the stack." if hi else f"Priority {P[1]} is lower than {P[0]}, so the second interrupt waits."), (f"The second runs from {s+g} to {f2}, and the first then has {L-g} ms left." if hi else f"The first runs from {s} to {f1}, and the second then runs."), f"The first finishes at {f1} and the second at {f2}."], marks=3)


@gen(11, "Stages of compilation")
def c11_stage(r):
    return sort_q(r, "In which stage of compilation does this happen: {0}?", [("comments are removed", "Lexical analysis"), ("the source is split into tokens", "Lexical analysis"), ("whitespace is removed", "Lexical analysis"), ("the tokens are checked against the grammar", "Syntax analysis"), ("an abstract syntax tree is built", "Syntax analysis"), ("a missing closing bracket is reported", "Syntax analysis"),
        ("object code is produced from the tree", "Code generation"), ("machine instructions are chosen for each part of the tree", "Code generation"), ("instructions that have no effect are removed", "Optimisation"), ("the object code is changed so that it runs faster", "Optimisation"), ("identifiers are first entered in the symbol table", "Lexical analysis"), ("a calculation repeated in a loop is moved outside it to save time", "Optimisation")],
        ["Lexical analysis", "Syntax analysis", "Code generation", "Optimisation"], "This happens in {1}: {0}.")


@gen(11, "Tokens")
def c11_tok(r):
    import re
    a, b, c = r.sample(["total", "price", "count", "rate", "x", "y", "score", "tax"], 3); n, m = r.randint(2, 99), r.randint(2, 9)
    s = r.choice([f"{a} = {b} * {n} + {c}", f"{a} = ({b} + {c}) * {n}", f"if {a} > {n}:", f"while {a} < {b} + {n}:", f"{a} = {b} - {c} / ({n} + {m})", f"print({a} + {n})"])
    cm = r.choice(["", "  # update", "  # check this", "   # step " + str(m)]); t = re.findall(r"\w+|[^\w\s]", s)
    return Q(f"Lexical analysis splits this line of Python into tokens. Each keyword, identifier, number, operator, bracket and colon is one token. How many tokens are passed on to syntax analysis?" + code(s + cm), ansint(len(t)), ["Whitespace" + (" and the comment are" if cm else " is") + " removed.", f"The tokens are {', '.join('`' + x + '`' for x in t)}.", f"That is {len(t)} tokens."], marks=2)


@gen(11, "Key terms")
def c11_terms(r):
    return term_q(r, "Which term matches this description? {}.", [("Translates a whole high-level program into machine code before it runs", "Compiler"), ("Translates and runs a program one statement at a time", "Interpreter"), ("Translates mnemonics into machine code", "Assembler"), ("Joins compiled modules and libraries into one executable", "Linker"), ("Copies an executable into main memory so that it can run", "Loader"), ("Lets the operating system use a particular piece of hardware", "Device driver"),
        ("Divides memory into blocks of equal size", "Paging"), ("Divides a program into blocks of different sizes that match its structure", "Segmentation"), ("Uses secondary storage as if it were RAM", "Virtual memory"), ("Spends most of the time swapping pages in and out", "Disk thrashing"), ("Asks the processor for attention", "Interrupt"), ("Is run by a virtual machine and not directly by the processor", "Bytecode")])


# ================================================================== 12 Data structures
@gen(12, "Stacks")
def c12_stack(r):
    s, ops, popped, n = [], [], [], 0; vals = r.sample(range(1, 50), 9)
    while len(ops) < 8:
        if s and r.random() < .42: ops.append("pop()"); popped.append(s.pop())
        else: v = vals.pop(); ops.append(f"push({v})"); s.append(v)
    if len(popped) < 2 or len(s) < 2: return None
    if r.random() < .5: return Q(f"These operations are carried out on an empty stack: `{', '.join(ops)}`. List the items left, from the bottom to the top, separated by commas.", ansseq(s), ["Each pop removes the item pushed most recently.", f"The items popped are {', '.join(map(str, popped))}.", f"The stack holds {', '.join(map(str, s))}."], marks=2)
    return Q(f"These operations are carried out on an empty stack: `{', '.join(ops)}`. List the values popped, in order, separated by commas.", ansseq(popped), ["Each pop removes the item pushed most recently.", f"The values popped are {', '.join(map(str, popped))}."], marks=2)


@gen(12, "Circular queues")
def c12_circ(r):
    m = r.randint(5, 8); f = r.randrange(m); c = r.randint(1, m - 2); a = r.randint(1, m - c); d = r.randint(1, c + a - 1)
    nf = (f + d) % m; nc = c + a - d; rear = (f + c + a - 1) % m
    return Q(f"A circular queue is held in an array with positions 0 to {m-1}. The front item is at position {f} and the queue holds {c} item{'s' * (c > 1)}. Then {a} item{'s are' if a > 1 else ' is'} enqueued and {d} item{'s are' if d > 1 else ' is'} dequeued. Give the position of the front item and the position of the rear item afterwards, in that order, separated by a comma.", ansseq([nf, rear]),
             [f"The rear item starts at $({f} + {c} - 1) \\bmod {m} = {(f+c-1)%m}$.", f"After enqueuing {a}, the rear is at $({(f+c-1)%m} + {a}) \\bmod {m} = {rear}$.", f"After dequeuing {d}, the front is at $({f} + {d}) \\bmod {m} = {nf}$.", f"The answer is {nf}, {rear}."], marks=3)


def _rpn(r):
    """A random three- or four-operand expression as (infix, postfix, value, steps)."""
    n = r.choice([3, 4]); nums = [r.randint(1, 9) for _ in range(n)]
    def build(ns):
        if len(ns) == 1: return str(ns[0]), str(ns[0]), ns[0], 9
        i = r.randint(1, len(ns) - 1); a, b = build(ns[:i]), build(ns[i:]); o = r.choice("+-*")
        p = 1 if o in "+-" else 2; v = a[2] + b[2] if o == "+" else a[2] - b[2] if o == "-" else a[2] * b[2]
        L = f"({a[0]})" if a[3] < p else a[0]; R = f"({b[0]})" if b[3] < p or b[3] == p else b[0]
        return f"{L} {o} {R}", f"{a[1]} {b[1]} {o}", v, p
    return build(nums)


@gen(12, "Reverse Polish notation")
def c12_rpn(r):
    inf, post, v, _ = _rpn(r); s, st = [], []
    for t in post.split():
        if t in "+-*": b = s.pop(); a = s.pop(); s.append({"+": a + b, "-": a - b, "*": a * b}[t]); st.append(f"At `{t}`: pop {b} and {a}, and push {s[-1]}.")
        else: s.append(int(t))
    if r.random() < .55: return Q(f"Evaluate the reverse Polish expression `{post}`.", ansint(v), ["Push numbers; at an operator pop two, with the first popped as the right-hand operand."] + st + [f"The value is {v}."], marks=3)
    return Q(f"Convert `{inf}` to reverse Polish notation. Operators of equal priority are done from left to right. Keep the numbers in the same order and put spaces between the symbols.", ansstr(post), ["Write each operator after both of its operands, starting with the operation that is done first.", f"In reverse Polish it is `{post}`.", f"The answer is {post}."], marks=2)


NAMES = ["Ant", "Bee", "Cat", "Dog", "Elk", "Fox", "Gnu", "Hen", "Jay", "Owl", "Pig", "Rat", "Yak"]


@gen(12, "Linked lists")
def c12_list(r):
    n = 5; w = r.sample(NAMES, n); o = r.sample(range(n), n); nx = {a: b for a, b in zip(o, o[1:] + [None])}
    t = "\n\n| Index | Data | Next |\n|---|---|---|\n" + "\n".join(f"| {i} | {w[i]} | {nx[i] if nx[i] is not None else 'null'} |" for i in range(n)) + "\n\n"
    if r.random() < .5: return Q(f"A linked list is held in this table, with the start pointer equal to {o[0]}.{t}List the data in the order of the linked list, separated by commas.", ansseq([w[i] for i in o]), [f"Start at index {o[0]}.", f"The indexes visited are {', '.join(map(str, o))}.", f"The data in order is {', '.join(w[i] for i in o)}."], marks=3)
    k = r.randint(0, n - 2); a = o[k]
    return Q(f"A linked list is held in this table, with the start pointer equal to {o[0]}.{t}A new item is placed at index {n} and must come straight after {w[a]}. Give the new Next value of index {n} and then the new Next value of index {a}, separated by a comma.", ansseq([nx[a], n]), [f"{w[a]} is at index {a} and points to {nx[a]}.", f"The new node takes over that pointer, so its Next is {nx[a]}.", f"Then index {a} points to the new node at {n}.", f"The answer is {nx[a]}, {n}."], marks=3)


@gen(12, "Hash tables")
def c12_hash(r):
    m = r.choice([7, 9, 10, 11, 13]); ks = r.sample(range(10, 99), 5); tb, st, pos = {}, [], []
    for k in ks:
        h = k % m; p = h
        while p in tb: p = (p + 1) % m
        tb[p] = k; pos.append(p); st.append(f"${k} \\bmod {m} = {h}$" + (f", so {k} goes in {h}." if p == h else f", which is taken, so {k} moves along to {p}."))
    if all(k % m == p for k, p in zip(ks, pos)): return None
    return Q(f"A hash table has positions 0 to {m-1}. The hash function is key MOD {m}, and collisions use linear probing (try the next position, going back to 0 after {m-1}). The keys {', '.join(map(str, ks))} are inserted in that order into an empty table. List the position of each key, in the same order, separated by commas.", ansseq(pos), st + [f"The positions are {', '.join(map(str, pos))}."], marks=4)


@gen(12, "Arrays in memory")
def c12_addr(r):
    b, s = r.randint(10, 90) * 100, r.choice([1, 2, 4, 8])
    if r.random() < .45:
        i = r.randint(3, 60); return Q(f"An array has items of {s} byte{'s' * (s > 1)} each and starts at address {b}. The first item has index 0. What is the address of index {i}?", ansint(b + i * s), ["Address = start + index × size.", f"${b} + {i} \\times {s} = {b+i*s}$."], marks=2)
    R, C = r.randint(5, 12), r.randint(5, 20); i, j = r.randrange(1, R), r.randrange(C)
    return Q(f"A 2D array has {R} rows and {C} columns, with items of {s} byte{'s' * (s > 1)} each, stored row by row from address {b}. Rows and columns are numbered from 0. What is the address of the item in row {i}, column {j}?", ansint(b + (i * C + j) * s), [f"Items before it: ${i} \\times {C} + {j} = {i*C+j}$.", f"${b} + {i*C+j} \\times {s} = {b+(i*C+j)*s}$."], marks=3)


@gen(12, "Vectors")
def c12_vec(r):
    n = r.choice([2, 3]); u, v = [r.randint(-5, 9) for _ in range(n)], [r.randint(-5, 9) for _ in range(n)]; d = sum(a * b for a, b in zip(u, v))
    f = lambda w: "[" + ", ".join(map(str, w)) + "]"
    if r.random() < .6: return Q(f"Find the dot product of $u = {f(u)}$ and $v = {f(v)}$.", ansint(d), ["Multiply matching components: " + ", ".join(f"${a} \\times {b if b >= 0 else '(' + str(b) + ')'} = {a*b}$" for a, b in zip(u, v)) + ".", f"Add them: {d}."], marks=2)
    a, b = r.randint(2, 5), r.randint(1, 4); w = [a * x + b * y for x, y in zip(u, v)]
    return Q(f"$u = {f(u)}$ and $v = {f(v)}$. Find ${a}u + {b if b > 1 else ''}v$. Give the components in order, separated by commas.", ansseq(w), [f"${a}u = {f([a*x for x in u])}$.", f"${b if b > 1 else ''}v = {f([b*y for y in v])}$.", f"Add matching components: {', '.join(map(str, w))}."], marks=2)


@gen(12, "Choosing a structure")
def c12_choose(r):
    return sort_q(r, "Which data structure suits this task best: {0}?", [("undoing the most recent action first", "Stack"), ("storing return addresses for subroutine calls", "Stack"), ("evaluating an expression in reverse Polish notation", "Stack"), ("printing documents in the order they were sent", "Queue"), ("holding key presses until the processor is ready for them", "Queue"), ("serving customers in order of arrival", "Queue"),
        ("finding a customer's record quickly from their email address", "Hash table"), ("counting how many times each word occurs in a book", "Hash table"), ("looking up the price of a product from its code", "Hash table"), ("treating the most urgent patients first", "Priority queue"), ("running the most important waiting process next", "Priority queue"), ("sending emergency messages ahead of ordinary ones", "Priority queue")],
        ["Stack", "Queue", "Hash table", "Priority queue"], "For {0}, use: {1}.")
