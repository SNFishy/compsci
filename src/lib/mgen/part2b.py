"""Generators for chapters 19 to 23."""
from .core import *
from itertools import product as _prod
from math import comb as _C, factorial as _F, gcd as _g


def _jn(x):
    return ", ".join(map(str, x))


def _set(s):
    return r"\{" + ", ".join(map(str, sorted(s))) + r"\}" if s else r"\varnothing"


# ================================================================= 19 logic, sets, relations
_FORM = [("P \\rightarrow Q", lambda p, q, s: not p or q), ("\\neg P \\lor Q", lambda p, q, s: not p or q), ("P \\land \\neg Q", lambda p, q, s: p and not q), ("Q \\rightarrow P", lambda p, q, s: not q or p),
         ("P \\leftrightarrow Q", lambda p, q, s: p == q), ("P \\lor Q", lambda p, q, s: p or q), ("\\neg (P \\land Q)", lambda p, q, s: not (p and q)), ("P", lambda p, q, s: p)]
_TAIL = [("({}) \\rightarrow R", lambda a, s: not a or s), ("({}) \\land R", lambda a, s: a and s), ("({}) \\lor \\neg R", lambda a, s: a or not s), ("R \\rightarrow ({})", lambda a, s: not s or a), ("({}) \\leftrightarrow R", lambda a, s: a == s)]


@gen(19, "Propositional logic")
def tt_rows(r):
    (a, f), (b, h) = r.choice(_FORM[:7]), r.choice(_TAIL)
    n = sum(bool(h(f(p, q, s), s)) for p, q, s in _prod([True, False], repeat=3))
    m = sum(bool(f(p, q, None)) for p, q in _prod([True, False], repeat=2))
    return Q(f"The truth table of ${b.format(a)}$ has 8 rows. In how many of them is the formula true?", ansint(n),
             [f"${a}$ is true in {m} of the 4 rows for P and Q.", "Take R = true and R = false in turn: " + " and ".join(f"true rows when R is {str(s).lower()}: {sum(bool(h(f(p, q, s), s)) for p, q in _prod([True, False], repeat=2))}" for s in (True, False)) + ".", f"The formula is true in {n} rows."], marks=3)


@gen(19, "Propositional logic")
def implic_mcq(r):
    P = [("the disk is full", "the disk is not full", "the backup fails", "the backup does not fail"), ("a number ends in 0", "a number does not end in 0", "it is a multiple of 5", "it is not a multiple of 5"),
         ("the cache is cold", "the cache is not cold", "the first request is slow", "the first request is not slow"), ("the list is empty", "the list is not empty", "the loop does not run", "the loop runs"), ("a user is an admin", "a user is not an admin", "they can delete files", "they cannot delete files")]
    p, np, q, nq = r.choice(P)
    con, inv, cpos, neg, raw = f"If {q}, then {p}.", f"If {np}, then {nq}.", f"If {nq}, then {np}.", f"{p[0].upper()+p[1:]} and {nq}.", f"If {p}, then {nq}."
    s = f"If {p}, then {q}."
    k = r.randrange(3)
    if k == 0: return mcq(r, f"Which statement is logically equivalent to this one? \"{s}\"", cpos, [con, inv, neg, raw], "This is the contrapositive.")
    if k == 1: return mcq(r, f"Which statement is the converse of this one? \"{s}\"", con, [cpos, inv, neg, raw], "The converse swaps the two parts.")
    return mcq(r, f"Which statement is the negation of this one? \"{s}\"", neg, [cpos, inv, con, raw], "An implication is false only when the first part is true and the second is false.")


@gen(19, "Quantifiers")
def quant_mcq(r):
    x, p, np = r.choice([("server", "has a backup", "has no backup"), ("test", "passed", "did not pass"), ("file", "is encrypted", "is not encrypted"), ("student", "submitted the work", "did not submit the work"), ("packet", "arrived", "did not arrive"), ("loop", "terminates", "does not terminate")])
    al, ex, nn, som = f"Every {x} {p}.", f"Some {x} {p}.", f"No {x} {p}.", f"Some {x} {np}."
    if r.random() < .5: return mcq(r, f"What is the negation of \"{al}\"?", som, [nn, ex, f"Exactly one {x} {np}."], "Swap \"every\" for \"some\" and negate the inside.")
    return mcq(r, f"What is the negation of \"{ex}\"?", nn, [som, al, f"Not every {x} {p}."], "Swap \"some\" for \"every\" and negate the inside. \"Every one does not\" is the same as \"no one does\".")


@gen(19, "Sets")
def set_ops(r):
    U = range(1, 13)
    A, B, C = (set(r.sample(U, r.randint(4, 6))) for _ in range(3))
    t, v, w = r.choice([("(A \\cup B) \\cap C", (A | B) & C, ("A \\cup B", A | B)), ("A \\setminus (B \\cap C)", A - (B & C), ("B \\cap C", B & C)), ("(A \\cap B) \\cup C", (A & B) | C, ("A \\cap B", A & B)),
                      ("(A \\setminus B) \\cup (B \\setminus A)", A ^ B, ("A \\setminus B", A - B)), ("(A \\cup B) \\setminus C", (A | B) - C, ("A \\cup B", A | B))])
    if not v: return None
    return Q(f"$A = {_set(A)}$, $B = {_set(B)}$ and $C = {_set(C)}$. List the members of ${t}$ in ascending order.", ansseq(sorted(v)),
             [f"${w[0]} = {_set(w[1])}$.", f"${t} = {_set(v)}$."], marks=2)


@gen(19, "Sets")
def set_sizes(r):
    n, m, k = r.randint(3, 10), r.randint(2, 9), r.randrange(4)
    if k == 0: return Q(f"A set has {n} elements. How many subsets does it have, including the empty set and the set itself?", ansint(2 ** n), ["Each element is either in or out of a subset.", f"$2^{{{n}}} = {2**n}$."], marks=1)
    if k == 1: return Q(f"$\\lvert A \\rvert = {n}$ and $\\lvert B \\rvert = {m}$. How many elements does $A \\times B$ have?", ansint(n * m), ["Each element of A pairs with each element of B.", f"{n} × {m} = {n*m}."], marks=1)
    if k == 2:
        n, m = r.randint(2, 5), r.randint(2, 5)
        return Q(f"$\\lvert A \\rvert = {n}$ and $\\lvert B \\rvert = {m}$. How many different functions are there from A to B?", ansint(m ** n), [f"Each of the {n} elements of A can go to any of {m} elements of B.", f"${m}^{n} = {m**n}$."], marks=2)
    a, b = r.randint(20, 60), r.randint(20, 60)
    i = r.randint(3, 18)
    return Q(f"$\\lvert A \\rvert = {a}$, $\\lvert B \\rvert = {b}$ and $\\lvert A \\cap B \\rvert = {i}$. Find $\\lvert A \\cup B \\rvert$.", ansint(a + b - i), ["Elements in both sets are counted twice, so subtract them once.", f"{a} + {b} - {i} = {a+b-i}."], marks=2)


@gen(19, "Relations")
def eq_class(r):
    m, n = r.randint(3, 9), r.randint(20, 90)
    a = r.randint(m, 40)
    if r.random() < .4:
        return Q(f"On the set of integers from 0 to {n}, let a R b when a - b is a multiple of {m}. How many equivalence classes does R have?", ansint(m), ["Two integers are related when they have the same remainder.", f"All the remainders 0 to {m-1} occur, so there are {m} classes."], marks=1)
    n = r.randint(3 * m, 6 * m)
    v = [x for x in range(n + 1) if (x - a) % m == 0]
    return Q(f"On the set of integers from 0 to {n}, let a R b when a - b is a multiple of {m}. List the equivalence class of {a % m if a > n else a} in ascending order.", ansseq(v),
             [f"The remainder on division by {m} is {a % m}.", f"Start at {a % m} and add {m} each time.", f"The class is {_jn(v)}."], marks=2)


@gen(19, "Relations")
def rel_prop(r):
    V = [1, 2, 3]
    allp = [(a, b) for a in V for b in V]
    R = set(r.sample(allp, r.randint(3, 6)))
    if r.random() < .5: R |= {(a, a) for a in V}
    if r.random() < .5: R |= {(b, a) for a, b in R}
    props = lambda R: (all((a, a) in R for a in V), all((b, a) in R for a, b in R), all((a, d) in R for a, b in R for c, d in R if b == c))
    N = ["reflexive", "symmetric", "transitive"]
    f = lambda t: "It is " + " and ".join(n for n, x in zip(N, t) if x) + (" only" if sum(t) == 1 else ", but not " + [n for n, x in zip(N, t) if not x][0] if sum(t) == 2 else "") if sum(t) < 3 and sum(t) else "It is an equivalence relation" if sum(t) else "It has none of the three properties"
    p = props(R)
    o = [t for t in _prod([True, False], repeat=3) if t != p]
    w = []
    if not p[0]: a = [a for a in V if (a, a) not in R][0]; w.append(f"({a}, {a}) is missing, so it is not reflexive.")
    if not p[1]: a, b = [(a, b) for a, b in sorted(R) if (b, a) not in R][0]; w.append(f"({a}, {b}) is present but ({b}, {a}) is not, so it is not symmetric.")
    if not p[2]: a, b, d = [(a, b, d) for a, b in sorted(R) for c, d in sorted(R) if b == c and (a, d) not in R][0]; w.append(f"({a}, {b}) and ({b}, {d}) are present but ({a}, {d}) is not, so it is not transitive.")
    return mcq(r, f"On the set $\\{{1, 2, 3\\}}$, the relation R is {{{', '.join(str(x) for x in sorted(R))}}}. Consider the properties reflexive, symmetric and transitive. Which statement is true?", f(p), [f(t) for t in r.sample(o, 4)], " ".join(w) or "All three properties hold.")


@gen(19, "Relations")
def closure_size(r):
    n = r.choice([4, 5])
    allp = [(a, b) for a in range(1, n + 1) for b in range(1, n + 1) if a != b]
    E = set(r.sample(allp, r.randint(n - 1, n)))
    R = set(E)
    while True:
        N = R | {(a, d) for a, b in R for c, d in R if b == c}
        if N == R: break
        R = N
    if len(R) == len(E): return None
    return Q(f"R is the relation {{{', '.join(str(x) for x in sorted(E))}}} on the integers from 1 to {n}. How many pairs are in its transitive closure? Count pairs such as (1, 1) if they are in it.", ansint(len(R)),
             ["(a, b) is in the closure when b can be reached from a in one or more steps.", *[f"From {a} you can reach " + (_jn(sorted(b for x, b in R if x == a)) or "nothing") + "." for a in range(1, n + 1)], f"There are {len(R)} pairs."], marks=4)


# ================================================================= 20 proof and induction
@gen(20, "Loop invariants")
def inv_value(r):
    k = r.randrange(3)
    if k == 0:
        x, n = r.randint(2, 4), r.randint(5, 13)
        s = f"x, e = {x}, {n}\nresult = 1\nwhile e > 0:\n    if e % 2 == 1:\n        result = result * x\n    x = x * x\n    e = e // 2\nprint(result)"
        w = ["The invariant is that result × x to the power e never changes.", f"It starts as ${x}^{{{n}}}$ and the loop ends with e = 0.", f"So it prints ${x}^{{{n}}} = {x**n}$."]
    elif k == 1:
        a, b = r.randint(20, 80), r.randint(5, 19)
        s = f"q, rem = 0, {a}\nwhile rem >= {b}:\n    rem = rem - {b}\n    q = q + 1\nprint(q * 100 + rem)"
        w = [f"The invariant is {a} = q × {b} + rem.", f"The loop ends with rem less than {b}, so q = {a//b} and rem = {a%b}.", f"It prints {a//b*100 + a%b}."]
    else:
        a, b = r.randint(6, 40), r.randint(6, 40)
        s = f"a, b, total = {a}, {b}, 0\nwhile a > 0:\n    if a % 2 == 1:\n        total = total + b\n    a = a // 2\n    b = b * 2\nprint(total)"
        w = ["The invariant is that total + a × b never changes.", f"It starts as 0 + {a} × {b} and the loop ends with a = 0.", f"So it prints {a*b}."]
    return Q("What does this program print? An invariant will save you from tracing every step." + code(s), ansint(int(run(s))), w, marks=3)


@gen(20, "Termination")
def gcd_steps(r):
    a, b = r.randint(60, 400), r.randint(20, 59)
    x, y, w = a, b, []
    while y: w.append(f"({x}, {y}): {x} mod {y} = {x % y}."); x, y = y, x % y
    if len(w) < 3: return None
    if r.random() < .5:
        return Q(f"Euclid's algorithm repeats `a, b = b, a % b` while b is not 0. It starts with a = {a} and b = {b}. How many times does the loop body run?", ansint(len(w)), w + [f"b is now 0 after {len(w)} iterations."], marks=3)
    return Q(f"Use Euclid's algorithm to find the greatest common divisor of {a} and {b}.", ansint(x), w + [f"When b is 0, a = {x} is the greatest common divisor."], marks=3)


@gen(20, "Termination")
def variant_iter(r):
    n, d = r.randint(50, 5000), r.choice([2, 3, 4])
    s = f"n = {n}\nsteps = 0\nwhile n > 0:\n    n = n // {d}\n    steps += 1\nprint(steps)"
    v, m = [n], n
    while m: m //= d; v.append(m)
    if r.random() < .5:
        k = r.randint(3, 9)
        m = r.randint(30, 200)
        s = f"n = {m}\nsteps = 0\nwhile n > 0:\n    n = n - {k}\n    steps += 1\nprint(steps)"
        c = -(-m // k)
        return Q("The value of n strictly decreases, so this loop stops. What does it print?" + code(s), ansint(c), [f"n falls by {k} each time and the loop stops when n is 0 or less.", f"{m} ÷ {k}, rounded up, is {c}.", f"It prints {c}."], marks=2)
    return Q("The variant n strictly decreases, so this loop stops. What does it print?" + code(s), ansint(int(run(s))), [f"n takes the values {_jn(v)}.", f"That is {len(v)-1} iterations.", f"It prints {len(v)-1}."], marks=2)


@gen(20, "Induction")
def sum_formula(r):
    k = r.randrange(4)
    if k == 0:
        n = r.randint(20, 300)
        return Q(f"Use a formula to find $1 + 2 + 3 + \\dots + {n}$.", ansint(n * (n + 1) // 2), ["The sum is $n(n+1)/2$.", f"{n} × {n+1} ÷ 2 = {n*(n+1)//2}."], marks=2)
    if k == 1:
        n = r.randint(10, 90)
        return Q(f"The sum of the first n odd numbers is $n^2$. Find $1 + 3 + 5 + \\dots + {2*n-1}$.", ansint(n * n), [f"The last term is 2n - 1 = {2*n-1}, so n = {n}.", f"${n}^2 = {n*n}$."], marks=2)
    if k == 2:
        n = r.randint(6, 16)
        return Q(f"Find $1 + 2 + 4 + 8 + \\dots + 2^{{{n}}}$.", ansint(2 ** (n + 1) - 1), ["The sum is $2^{n+1} - 1$.", f"$2^{{{n+1}}} - 1 = {2**(n+1)-1}$."], marks=2)
    n = r.randint(8, 40)
    return Q(f"Use $\\sum_{{i=1}}^{{n}} i^2 = \\frac{{n(n+1)(2n+1)}}{{6}}$ to find $1^2 + 2^2 + \\dots + {n}^2$.", ansint(n * (n + 1) * (2 * n + 1) // 6), [f"{n} × {n+1} × {2*n+1} = {n*(n+1)*(2*n+1)}.", f"Divide by 6 to get {n*(n+1)*(2*n+1)//6}."], marks=2)


@gen(20, "Strong induction")
def stamps(r):
    a, b = r.randint(3, 9), r.randint(4, 13)
    if a >= b or _g(a, b) != 1: return None
    can = [any((n - b * j) >= 0 and (n - b * j) % a == 0 for j in range(n // b + 1)) for n in range(a * b + 1)]
    f = max(i for i, c in enumerate(can) if not c)
    return Q(f"Postage is made up from {a}p and {b}p stamps, as many as you like of each. Find the smallest n such that every amount of n pence or more can be made. (This n is where the base cases of a strong induction start.)", ansint(f + 1),
             [f"If {a} amounts in a row can be made, every later amount can be made by adding {a}p stamps.", f"{f}p cannot be made.", f"{f+1}p to {f+a}p can all be made, which is {a} amounts in a row.", f"The smallest n is {f+1}."], marks=4)


@gen(20, "Proof methods")
def counterex(r):
    k = r.randrange(3)
    if k == 0:
        a, c = r.choice([1, 2]), r.choice([5, 11, 17, 41, 7, 13, 19, 23])
        f = lambda n: a * n * n + n * (1 if a == 1 else 0) + c
        t = (f"n^2 + n + {c}" if a == 1 else f"2n^2 + {c}")
        pr = lambda m: m > 1 and all(m % d for d in range(2, int(m ** .5) + 1))
        n = 0
        while pr(f(n)): n += 1
        d = next(d for d in range(2, f(n)) if f(n) % d == 0)
        return Q(f"Someone claims that ${t}$ is prime for every natural number $n \\ge 0$. Find the smallest n that is a counterexample.", ansint(n),
                 [f"The first values are {_jn(f(i) for i in range(min(n, 5)))}{', and so on' if n > 5 else ''}, which are prime.", f"At n = {n} the value is {f(n)} = {d} × {f(n)//d}.", f"The smallest counterexample is n = {n}."], marks=3)
    if k == 1:
        c = r.randint(5, 60)
        n = next(n for n in range(1, 200) if 2 ** n > c * n)
        return Q(f"Someone claims that $2^n \\le {c}n$ for every integer $n \\ge 1$. Find the smallest n that is a counterexample.", ansint(n),
                 [f"At n = {n-1}: $2^{{{n-1}}} = {2**(n-1)}$ and {c} × {n-1} = {c*(n-1)}, so the claim holds.", f"At n = {n}: $2^{{{n}}} = {2**n}$ and {c} × {n} = {c*n}, so it fails.", f"The smallest counterexample is n = {n}."], marks=3)
    c = r.randint(3, 25)
    n = next(n for n in range(0, 99) if n * n > c * n + c)
    return Q(f"Someone claims that $n^2 \\le {c}n + {c}$ for every natural number n. Find the smallest n that is a counterexample.", ansint(n),
             [f"At n = {n-1}: {(n-1)**2} and {c*(n-1)+c}, so the claim holds.", f"At n = {n}: {n*n} and {c*n+c}, so it fails.", f"The smallest counterexample is n = {n}."], marks=3)


@gen(20, "Recursion")
def rec_value(r):
    a, b, c, n = r.randint(2, 3), r.randint(1, 6), r.randint(0, 5), r.randint(4, 7)
    s = f"def f(n):\n    if n == 0:\n        return {c}\n    return {a} * f(n - 1) + {b}\nprint(f({n}))"
    v = [c]
    for _ in range(n): v.append(a * v[-1] + b)
    return Q("What does this program print?" + code(s), ansint(int(run(s))), [f"f(0) = {c}.", *[f"f({i}) = {a} × {v[i-1]} + {b} = {v[i]}." for i in range(1, n + 1)]], marks=3)


@gen(20, "Loop invariants")
def inv_mcq(r):
    a = r.choice(["a", "data", "xs", "nums"])
    i, t = r.choice(["i", "k", "j"]), r.choice(["s", "t", "acc"])
    D = [(f"{t} = 0\n{i} = 0\nwhile {i} < len({a}):\n    {t} += {a}[{i}]\n    {i} += 1", f"`{t}` is the sum of the first `{i}` items", [f"`{t}` is the sum of the first `{i} + 1` items", f"`{t}` is the sum of all the items", f"`{t}` equals `{a}[{i}]`"]),
         (f"{t} = {a}[0]\n{i} = 1\nwhile {i} < len({a}):\n    if {a}[{i}] > {t}:\n        {t} = {a}[{i}]\n    {i} += 1", f"`{t}` is the largest of the first `{i}` items", [f"`{t}` is the largest of all the items", f"`{t}` is greater than `{a}[{i}]`", f"`{t}` is the largest of the first `{i} + 1` items"]),
         (f"{t} = 0\n{i} = 0\nwhile {i} < len({a}):\n    if {a}[{i}] == 0:\n        {t} += 1\n    {i} += 1", f"`{t}` is the number of zeros in the first `{i}` items", [f"`{t}` is the number of zeros in the whole list", f"`{t}` equals `{i}`", f"`{t}` is the number of zeros after position `{i}`"]),
         (f"{t} = 1\n{i} = 0\nwhile {i} < n:\n    {t} = {t} * 2\n    {i} += 1", f"`{t}` equals 2 to the power `{i}`", [f"`{t}` equals 2 to the power `n`", f"`{t}` equals 2 to the power `{i} + 1`", f"`{t}` equals `2 * {i}`"])]
    s, ok, w = r.choice(D)
    return mcq(r, "Which statement is true every time the loop condition is tested (a loop invariant)?" + code(s) + ("Assume that the list is not empty." if "[0]" in s else ""), ok, w, "Test it before the first iteration, then check that one iteration keeps it true.")


# ================================================================= 21 counting and probability
@gen(21, "Permutations and combinations")
def choose_n(r):
    n, k = r.randint(6, 14), r.randint(2, 5)
    if r.random() < .5:
        w = r.choice([f"A team of {k} is chosen from {n} people. The order does not matter. How many teams are possible?", f"How many bit strings of length {n} contain exactly {k} ones?", f"How many {k}-element subsets does a set of {n} elements have?"])
        return Q(w, ansint(_C(n, k)), [f"This is a combination: $\\binom{{{n}}}{{{k}}}$.", f"${n}! / ({k}! \\times {n-k}!) = {_C(n,k)}$."], marks=2)
    v = _F(n) // _F(n - k)
    w = r.choice([f"{k} different jobs are given to {k} different people chosen from {n}. How many ways are there to do this?", f"A code uses {k} different symbols chosen from {n}, and order matters. How many codes are there?"])
    return Q(w, ansint(v), ["Order matters and there are no repeats, so multiply the choices for each position.", " × ".join(str(n - i) for i in range(k)) + f" = {v}."], marks=2)


@gen(21, "Permutations and combinations")
def word_perm(r):
    w = r.choice(["LEVEL", "BANANA", "COFFEE", "QUEUE", "PEPPER", "BALLOON", "SUCCESS", "KAYAK", "BINARY", "TABLES", "STACK", "MEMORY", "COMMIT", "CHEESE", "BUFFER", "LETTER", "ADDRESS", "KERNEL", "COOKIE", "PIXEL", "HADOOP", "PROOF", "ACCESS", "ERROR"])
    c = {x: w.count(x) for x in sorted(set(w)) if w.count(x) > 1}
    d = math.prod(_F(v) for v in c.values())
    v = _F(len(w)) // d
    return Q(f"In how many different ways can the letters of {w} be arranged?", ansint(v),
             [f"There are {len(w)} letters, so ${len(w)}! = {_F(len(w))}$ orders if all were different.", ("Repeated letters: " + ", ".join(f"{k} appears {x} times" for k, x in c.items()) + f". Divide by {' × '.join(f'{x}!' for x in c.values())} = {d}.") if c else "No letter is repeated.", f"The number is {v}."], marks=3)


@gen(21, "Counting rules")
def password_n(r):
    k = r.randint(3, 6)
    n1, a, n2, b = r.choice([("lower-case letters", 26, "digits", 10), ("the letters a to f", 6, "digits", 10), ("the letters A, B, C, D", 4, "the symbols # and %", 2), ("the digits 0 to 4", 5, "the letters x, y, z", 3)])
    v = (a + b) ** k - a ** k
    return Q(f"Passwords of length {k} are made from {n1} ({a} symbols) and {n2} ({b} symbols). Repeats are allowed. How many passwords contain at least one of {n2}?", ansint(v),
             [f"All passwords: ${a+b}^{k} = {(a+b)**k}$.", f"Passwords with none of {n2}: ${a}^{k} = {a**k}$.", f"Subtract: {(a+b)**k} - {a**k} = {v}."], marks=3)


@gen(21, "Counting rules")
def incl_excl(r):
    a, b = r.sample([2, 3, 4, 5, 6, 7, 9, 10], 2)
    n = r.randint(60, 900)
    l = a * b // _g(a, b)
    if l in (a, b): return None
    x, y, z = n // a, n // b, n // l
    return Q(f"How many integers from 1 to {n} are divisible by {a} or by {b} (or both)?", ansint(x + y - z),
             [f"Multiples of {a}: {x}.", f"Multiples of {b}: {y}.", f"Multiples of both are multiples of {l}: {z}.", f"{x} + {y} - {z} = {x+y-z}."], marks=3)


@gen(21, "Pigeonhole principle")
def pigeon(r):
    if r.random() < .5:
        n, m = r.randint(6, 60), r.randint(80, 900)
        v = -(-m // n)
        return Q(f"{m} keys are stored in a hash table with {n} slots that uses chaining. What is the largest number k for which you can be certain that some slot holds at least k keys?", ansint(v),
                 [f"{m} ÷ {n} = {m/n:.3f}.", f"Some slot must hold at least the average, rounded up: {v}."], marks=2)
    n, k, t = r.randint(4, 30), r.randint(2, 6), r.choice([("coloured socks", "colours", "sock"), ("jobs", "servers", "job"), ("files", "folders", "file")])
    v = n * (k - 1) + 1
    return Q(f"Items are placed in {n} boxes. What is the smallest number of items that guarantees that some box holds at least {k}, however they are placed?", ansint(v),
             [f"With {k-1} item{'s' if k > 2 else ''} in every box there are {n} × {k-1} = {n*(k-1)} items and no box holds {k}.", f"One more item forces it: {v}."], marks=2)


@gen(21, "Bayes' theorem", 2)
def bayes(r):
    p, s, f = r.choice([.5, 1, 2, 4, 5, 10, 20]), r.choice([80, 85, 90, 95, 98, 99]), r.choice([1, 2, 3, 5, 8, 10])
    a, b = r.choice([("emails", "spam"), ("files", "infected"), ("logins", "malicious"), ("parts", "faulty")])
    x, y = p / 100 * s / 100, (1 - p / 100) * f / 100
    return Q(f"{p}% of {a} are {b}. A check flags {s}% of those that are {b} and {f}% of those that are not. One of the {a} is flagged. What is the probability that it is {b}? Give a decimal to 3 significant figures.", ansnum(x / (x + y)),
             [f"Flagged and {b}: {p/100:g} × {s/100:g} = {x:.6g}.", f"Flagged and not {b}: {1-p/100:g} × {f/100:g} = {y:.6g}.", f"Flagged in total: {x+y:.6g}.", f"{x:.6g} ÷ {x+y:.6g} = {fmt(x/(x+y), 4)}."], marks=4)


@gen(21, "Expected value")
def expect(r):
    k = r.randrange(4)
    if k == 0:
        n, p = r.randint(20, 400), r.choice([.05, .1, .15, .2, .25, .3, .4])
        return Q(f"{n} packets are sent, and each is lost with probability {p}, independently. What is the expected number of lost packets?", ansnum(n * p), ["Use an indicator for each packet and add the expected values.", f"{n} × {p} = {fmt(n*p, 5)}."], marks=1)
    if k == 1:
        p = r.choice([.02, .04, .05, .08, .1, .125, .2, .25, .3, .4])
        return Q(f"Each attempt to connect succeeds with probability {p}, independently. What is the expected number of attempts up to and including the first success?", ansnum(1 / p), ["For independent trials the expected number is $1/p$.", f"1 ÷ {p} = {fmt(1/p, 4)}."], marks=1)
    if k == 2:
        m, n = r.randint(5, 40), r.randint(5, 60)
        v = m * (1 - 1 / m) ** n
        return Q(f"{n} keys are hashed independently and uniformly into {m} slots. What is the expected number of empty slots? Give 3 significant figures.", ansnum(v),
                 [f"One slot is missed by all {n} keys with probability $(1 - 1/{m})^{{{n}}} = {v/m:.5f}$.", f"Add over {m} slots: {m} × {v/m:.5f} = {fmt(v, 4)}."], marks=3)
    n = r.randint(5, 60)
    return Q(f"A list holds {n} different items in random order, with all orders equally likely. What is the expected number of inversions (pairs in the wrong order)?", ansnum(n * (n - 1) / 4), [f"There are {n} × {n-1} ÷ 2 = {n*(n-1)//2} pairs.", "Each is in the wrong order with probability 1/2.", f"The expected number is {n*(n-1)/4:g}."], marks=2)


@gen(21, "Collisions")
def birthday(r):
    m, k = r.choice([100, 200, 365, 500, 1000, 10000]), r.randint(4, 30)
    p = 1.0
    for i in range(k): p *= 1 - i / m
    if 1 - p > .999: return None
    return Q(f"{k} keys are hashed independently and uniformly into {m} slots. What is the probability that at least two keys share a slot? Give 3 significant figures (work it out exactly, not with the approximation).", ansnum(1 - p),
             [f"Find the probability of no collision: ${m}/{m} \\times {m-1}/{m} \\times \\dots$ with {k} factors, the last being {m-k+1}/{m}.", f"No collision: {p:.5f}.", f"At least one collision: 1 - {p:.5f} = {fmt(1-p, 4)}."], marks=3)


@gen(21, "Probability")
def prob_mcq(r):
    a, b = r.choice([.2, .3, .4, .5, .6]), r.choice([.1, .25, .35, .5, .7])
    f = lambda v: f"{v:.4g}"
    k = r.randrange(3)
    if k == 0: return mcq(r, f"A and B are independent, with Pr(A) = {a} and Pr(B) = {b}. What is the probability that at least one of them happens?", f(a + b - a * b), [f(min(1, a + b)), f(a * b), f((1 - a) * (1 - b)), f(abs(a - b)), f(max(a, b))], f"1 - (1 - {a})(1 - {b}).")
    if k == 1:
        i = round(min(a, b) * r.choice([.2, .4, .6]), 4)
        return mcq(r, f"Pr(A) = {a}, Pr(B) = {b} and Pr(A and B) = {i:g}. What is Pr(A given B)?", f(i / b), [f(i / a), f(i), f(a * b), f(a), f(a + b - i)], "Divide the probability of both by the probability of B.")
    n = r.randint(3, 6)
    return mcq(r, f"A disk fails in a year with probability {a}, independently of the others. What is the probability that all {n} disks fail?", f(a ** n), [f(min(1, a * n)), f(1 - (1 - a) ** n), f(1 - a ** n), f((1 - a) ** n), f(a / n)], f"Independent events multiply: {a} to the power {n}.")


@gen(21, "Probability")
def binom_p(r):
    n, k, p = r.randint(4, 10), 0, r.choice([.1, .2, .25, .3, .5, .6])
    k = r.randint(1, 3)
    v = _C(n, k) * p ** k * (1 - p) ** (n - k)
    return Q(f"Each of {n} servers is busy with probability {p}, independently. What is the probability that exactly {k} of them {'is' if k == 1 else 'are'} busy? Give 3 significant figures.", ansnum(v),
             [f"Choose which are busy: $\\binom{{{n}}}{{{k}}} = {_C(n,k)}$.", f"Each choice has probability ${p}^{k} \\times {1-p:g}^{{{n-k}}}$.", f"The probability is {fmt(v, 4)}."], marks=3)


# ================================================================= 22 asymptotics and recurrences
def _pw(e, log=0):
    b = "1" if e == 0 else "n" if e == 1 else f"n^{{{e}}}"
    l = "" if not log else "\\log n"
    return (l if e == 0 else b + (" " + l if l else "")) if log else b


def _master(r):
    b = r.choice([2, 2, 3, 4, 5])
    e = r.choice([0, 1, 1, 2, 2, 3])
    return b, e


@gen(22, "Master theorem", 2)
def master_mcq(r):
    b, e = _master(r)
    a = b ** e
    c = r.choice([0, 1, 2, 3])
    f = _pw(c)
    crit = f"n^{{\\log_{{{b}}} {a}}} = {_pw(e)}"
    if c < e: ans, ex = _pw(e), f"${crit}$ is polynomially larger than ${f}$, so the leaves dominate (case 1)."
    elif c == e: ans, ex = _pw(e, 1), f"${crit}$ matches ${f}$, so every level costs the same (case 2)."
    else: ans, ex = _pw(c), f"${f}$ is polynomially larger than ${crit}$, so the root dominates (case 3)."
    o = [_pw(e), _pw(c), _pw(e, 1), _pw(c, 1), _pw(e + 1), _pw(c + 1), _pw(e + c), _pw(abs(e - 1), 1)]
    o = [f"$\\Theta({x})$" for x in dict.fromkeys(o) if x != ans]
    if len(o) < 3: return None
    r.shuffle(o)
    return mcq(r, f"What is the solution of $T(n) = {'' if a == 1 else a}T(n/{b}) + {f}$?", f"$\\Theta({ans})$", o, ex)


@gen(22, "Master theorem")
def crit_exp(r):
    a, b = r.randint(2, 30), r.randint(2, 7)
    if a == b: return None
    v = math.log(a) / math.log(b)
    return Q(f"Find the critical exponent $\\log_b a$ used in the master theorem for $T(n) = {a}T(n/{b}) + f(n)$. Give 3 significant figures.", ansnum(v),
             [f"$\\log_{{{b}}} {a} = \\ln {a} / \\ln {b}$.", f"The critical exponent is {fmt(v, 4)}."], marks=1)


@gen(22, "Recurrences")
def rec_eval(r):
    a, b, k = r.choice([1, 2, 3, 4]), r.choice([2, 2, 3, 4]), r.randint(3, 5)
    if b == 4: k = 3
    n, c = b ** k, r.randint(1, 5)
    f, t = r.choice([(lambda n: n, "n"), (lambda n: 1, "1"), (lambda n: 2 * n, "2n"), (lambda n: n * n, "n^2")])
    v, m, w = c, 1, [f"T(1) = {c}."]
    for _ in range(k):
        m *= b
        v2 = a * v + f(m)
        w.append(f"T({m}) = {a} × {v} + {f(m)} = {v2}."); v = v2
    return Q(f"$T(n) = {'' if a == 1 else a}T(n/{b}) + {t}$ for $n > 1$, and $T(1) = {c}$. Find $T({n})$.", ansint(v), w, marks=3)


@gen(22, "Recursion trees")
def tree_level(r):
    a, b, i = r.randint(2, 5), r.choice([2, 3, 4]), r.randint(2, 4)
    n = b ** r.randint(i + 1, i + 2)
    k = r.randrange(3)
    s = n // b ** i
    if k == 0: return Q(f"In the recursion tree of $T(n) = {a}T(n/{b}) + n$, the root is level 0. How many nodes are on level {i}?", ansint(a ** i), [f"Each node has {a} children.", f"${a}^{i} = {a**i}$ nodes."], marks=1)
    if k == 1: return Q(f"In the recursion tree of $T(n) = {a}T(n/{b}) + n$ with $n = {n}$, the root is level 0. What is the total work done on level {i}, outside the recursive calls?", ansint(a ** i * s), [f"Level {i} has ${a}^{i} = {a**i}$ nodes.", f"Each has size {n} ÷ {b**i} = {s} and does {s} work.", f"The total is {a**i} × {s} = {a**i*s}."], marks=3)
    return Q(f"In the recursion tree of $T(n) = {a}T(n/{b}) + n^2$ with $n = {n}$, the root is level 0. What is the total work done on level {i}, outside the recursive calls?", ansint(a ** i * s * s), [f"Level {i} has ${a}^{i} = {a**i}$ nodes.", f"Each has size {n} ÷ {b**i} = {s} and does ${s}^2 = {s*s}$ work.", f"The total is {a**i} × {s*s} = {a**i*s*s}."], marks=3)


@gen(22, "Analysing loops")
def loop_sum(r):
    k = r.randrange(4)
    n = r.randint(8, 40)
    if k == 0:
        s = f"count = 0\nfor i in range(1, {n+1}):\n    for j in range(i):\n        count += 1\nprint(count)"; w = [f"The inner loop runs 1, 2, ..., {n} times.", f"The sum is {n} × {n+1} ÷ 2."]
    elif k == 1:
        n = r.randint(20, 900); p, v = 1, []
        while p <= n: v.append(p); p *= 2
        s = f"count = 0\ni = 1\nwhile i <= {n}:\n    for j in range(i):\n        count += 1\n    i = i * 2\nprint(count)"; w = [f"i takes the values {_jn(v)}.", "Add them: this is one less than the next power of 2."]
    elif k == 2:
        n = r.randint(8, 24)
        s = f"count = 0\nfor i in range(1, {n+1}):\n    for j in range({n} // i):\n        count += 1\nprint(count)"; w = [f"The inner loop runs {n} // i times: {_jn(n // i for i in range(1, n + 1))}.", "Add these numbers."]
    else:
        m = r.randint(4, 12)
        n = r.randint(5, 14)
        s = f"count = 0\nfor i in range({n}):\n    for j in range(i, {n}):\n        for k in range({m}):\n            count += 1\nprint(count)"; w = [f"The two outer loops give {n} + {n-1} + ... + 1 = {n*(n+1)//2} pairs.", f"Each pair adds {m}."]
    o = int(run(s))
    return Q("What does this program print?" + code(s), ansint(o), w + [f"It prints {o}."], marks=3)


@gen(22, "Growth rates")
def growth_mcq(r):
    G = [("1000", "$1000$"), ("log", "$\\log n$"), ("logsq", "$(\\log n)^{%d}$" % r.randint(2, 9)), ("sqrt", "$\\sqrt{n}$"), ("n", f"${r.randint(2, 900)}n$"), ("nlog", "$n \\log n$"), ("n2", f"$n^2 + {r.randint(2, 99)}n$"), ("n3", f"${r.choice(['0.01', '0.1', '5'])}n^3$"), ("exp", f"${r.choice(['1.01', '1.5'])}^n$"), ("2n", "$2^n$"), ("fact", "$n!$")]
    c = sorted(r.sample(range(len(G)), 4))
    t = [G[i][1] for i in c]
    o = ", ".join(r.sample(t, 4))
    if r.random() < .5: return mcq(r, f"Which of {o} grows fastest as n becomes very large?", t[3], t[:3], "In order from slowest: " + ", ".join(t) + ".")
    return mcq(r, f"Which of {o} grows most slowly as n becomes very large?", t[0], t[1:], "In order from slowest: " + ", ".join(t) + ".")


@gen(22, "Definitions")
def witness_n0(r):
    a, b, c = r.randint(1, 6), r.randint(5, 90), 0
    c = a + r.randint(1, 5)
    if r.random() < .5:
        n = -(-b // (c - a))
        return Q(f"To show that ${a if a > 1 else ''}n + {b} = O(n)$ with the constant $c = {c}$, you need ${a if a > 1 else ''}n + {b} \\le {c}n$ for all $n \\ge n_0$. What is the smallest integer $n_0$ that works?", ansint(n),
                 [f"Rearrange: ${b} \\le {c-a if c-a > 1 else ''}n$.", f"{b} ÷ {c-a} = {b/(c-a):.4g}, so round up if needed.", f"The smallest $n_0$ is {n}."], marks=2)
    n = 1
    while a * n * n + b * n > c * n * n: n += 1
    return Q(f"To show that ${a if a > 1 else ''}n^2 + {b}n = O(n^2)$ with the constant $c = {c}$, what is the smallest integer $n_0 \\ge 1$ for which ${a if a > 1 else ''}n^2 + {b}n \\le {c}n^2$ for all $n \\ge n_0$?", ansint(n),
             [f"Divide by n and rearrange: ${b} \\le {c-a if c-a > 1 else ''}n$.", f"{b} ÷ {c-a} = {b/(c-a):.4g}, so round up if needed.", f"The smallest $n_0$ is {n}."], marks=2)


@gen(22, "Recurrences")
def unroll_mcq(r):
    c = r.randint(2, 9)
    D = [(f"T(n) = T(n-1) + {c}", "n"), (f"T(n) = T(n-1) + {c}n", "n^2"), (f"T(n) = 2T(n-1) + {c}", "2^n"), (f"T(n) = T(n/2) + {c}", "\\log n"), (f"T(n) = T(n/2) + {c}n", "n"), (f"T(n) = 2T(n/2) + {c}", "n"), (f"T(n) = 2T(n/2) + {c}n", "n \\log n"), (f"T(n) = 3T(n-1) + {c}", "3^n"), (f"T(n) = T(n/3) + T(2n/3) + {c}n", "n \\log n"), (f"T(n) = T(n-2) + {c}", "n")]
    q, a = r.choice(D)
    O = [x for x in ["\\log n", "n", "n \\log n", "n^2", "2^n", "3^n"] if x != a]
    return mcq(r, f"What is the solution of ${q}$, with $T(n)$ constant for small $n$?", f"$\\Theta({a})$", [f"$\\Theta({x})$" for x in r.sample(O, 4)], "Unroll it or draw the recursion tree, and add up the work on each level.")


# ================================================================= 23 lists, amortisation, hash tables
@gen(23, "Dynamic arrays")
def da_copies(r):
    n, c = r.randint(10, 600), r.choice([1, 1, 2, 4, 8, 10])
    g = r.choice([2, 2, 3])
    cap, v = c, []
    while cap < n: v.append(cap); cap *= g
    if len(v) < 2: return None
    if r.random() < .5:
        return Q(f"A dynamic array starts empty with capacity {c}. When an append finds it full, its capacity is multiplied by {g} and every item is copied. How many item copies are made in total during {n} appends?", ansint(sum(v)),
                 [f"It is full when it holds {_jn(v)} items and another is appended.", f"Copies: {' + '.join(map(str, v))}.", f"The total is {sum(v)}."], marks=3)
    return Q(f"A dynamic array starts empty with capacity {c}. When an append finds it full, its capacity is multiplied by {g}. What is its capacity after {n} appends?", ansint(cap),
             [f"The capacity takes the values {_jn(v + [cap])}.", f"The first that is at least {n} is {cap}."], marks=2)


@gen(23, "Dynamic arrays")
def da_fixed(r):
    d, k = r.choice([5, 10, 20, 50, 100]), r.randint(4, 15)
    n = d * k + r.randint(1, d)
    v = d * k * (k + 1) // 2
    return Q(f"An array starts empty with {d} slots. When an append finds it full, it is copied into a new array with {d} more slots. How many item copies are made in total during {n} appends?", ansint(v),
             [f"Copies happen at sizes {d}, {2*d}, ..., {d*k}, which is {k} times.", f"The total is {d} × (1 + 2 + ... + {k}) = {d} × {k*(k+1)//2}.", f"That is {v} copies."], marks=3)


@gen(23, "Amortised analysis")
def counter_flips(r):
    n = r.randint(9, 200)
    if r.random() < .5:
        f = bin(n ^ (n + 1)).count("1")
        return Q(f"A binary counter holds {n}, which is {n:b} in binary. How many bits change when 1 is added? Count a new leading 1 as a change.", ansint(f),
                 [f"{n} + 1 = {n+1}, which is {n+1:b}.", "The trailing 1s become 0 and the next 0 becomes 1.", f"{f} bit{'s' if f > 1 else ''} change."], marks=2)
    t, i, w = 0, 1, []
    while n // i: w.append(n // i); t += n // i; i *= 2
    return Q(f"A binary counter starts at 0 and 1 is added {n} times. How many bit changes are there in total?", ansint(t),
             ["The lowest bit changes every time, the next every 2nd time, the next every 4th time, and so on.", f"{' + '.join(map(str, w))}.", f"The total is {t}, which is less than 2 × {n} = {2*n}."], marks=3)


def _probe(keys, m):
    T, P = [None] * m, {}
    for k in keys:
        i, p = k % m, 1
        while T[i] is not None: i = (i + 1) % m; p += 1
        T[i] = k; P[k] = (i, p)
    return T, P


@gen(23, "Open addressing", 2)
def lin_probe(r):
    m = r.choice([7, 10, 11, 13])
    n = r.randint(m // 2 + 1, m - 2)
    keys = r.sample(range(10, 100), n)
    T, P = _probe(keys, m)
    k = keys[-1]
    if P[k][1] < 2: return None
    w = [f"{x} mod {m} = {x % m}" + (f", placed in slot {P[x][0]} after {P[x][1]} probes." if P[x][1] > 1 else f": slot {x % m} is free.") for x in keys]
    j = r.randrange(3)
    s = f"A hash table has {m} slots numbered from 0, uses h(k) = k mod {m} and handles collisions with linear probing (the next slot, wrapping round). The keys {_jn(keys)} are inserted in that order into an empty table. "
    if j == 0: return Q(s + f"In which slot is {k} stored?", ansint(P[k][0]), w + [f"{k} is in slot {P[k][0]}."], marks=3)
    if j == 1: return Q(s + f"How many slots are looked at in a successful search for {k}, including the slot where it is found?", ansint(P[k][1]), w + [f"The search looks at {P[k][1]} slots."], marks=3)
    fr = [i for i in range(m) if T[i] is None]
    return Q(s + "List the numbers of the empty slots in ascending order.", ansseq(fr), w + [f"The empty slots are {_jn(fr)}."], marks=4)


@gen(23, "Chaining")
def chain_len(r):
    m, n = r.choice([5, 7, 8, 9, 11]), r.randint(8, 12)
    keys = r.sample(range(10, 120), n)
    C = {i: [k for k in keys if k % m == i] for i in range(m)}
    b = max(len(c) for c in C.values())
    s = f"A hash table with chaining has {m} slots and uses h(k) = k mod {m}. The keys {_jn(keys)} are inserted. "
    w = [f"Slot {i}: {_jn(c)}." for i, c in C.items() if c]
    if r.random() < .5: return Q(s + "How many keys are in the longest chain?", ansint(b), w + [f"The longest chain has {b} keys."], marks=2)
    c = sum(len(c) * (len(c) - 1) // 2 for c in C.values())
    return Q(s + "How many pairs of keys collide (have the same slot)?", ansint(c), w + ["A chain of length L contains L(L - 1)/2 colliding pairs.", f"The total is {c} pairs."], marks=3)


@gen(23, "Load factor")
def load_cost(r):
    m = r.choice([50, 64, 100, 128, 200, 256, 500, 1000, 1024])
    k = r.randrange(3)
    if k == 0:
        n = r.randint(m // 4, 3 * m)
        return Q(f"A chained hash table has {m} slots and holds {n} keys. Under simple uniform hashing, what is the expected number of keys looked at in an unsuccessful search? Give 3 significant figures.", ansnum(n / m), ["An unsuccessful search looks through one whole chain.", f"The expected length is the load factor: {n} ÷ {m} = {fmt(n/m, 4)}."], marks=1)
    n = int(m * r.choice([.5, .6, .7, .75, .8, .85, .9]))
    a = n / m
    if k == 1:
        return Q(f"A hash table with open addressing has {m} slots and holds {n} keys. Use the uniform hashing bound $1/(1-\\alpha)$ to find the greatest expected number of probes in an unsuccessful search, to 3 significant figures.", ansnum(1 / (1 - a)), [f"$\\alpha = {n}/{m} = {a:.4g}$.", f"1 ÷ (1 - {a:.4g}) = {fmt(1/(1-a), 4)}."], marks=2)
    v = .5 * (1 + 1 / (1 - a) ** 2)
    return Q(f"A hash table with linear probing has {m} slots and holds {n} keys. Knuth's estimate for an unsuccessful search is $\\frac{{1}}{{2}}\\left(1 + \\frac{{1}}{{(1-\\alpha)^2}}\\right)$ probes. Work it out to 3 significant figures.", ansnum(v), [f"$\\alpha = {n}/{m} = {a:.4g}$.", f"$1/(1-\\alpha)^2 = {1/(1-a)**2:.5g}$.", f"The estimate is {fmt(v, 4)} probes."], marks=2)


@gen(23, "Hash functions")
def poly_hash(r):
    w = "".join(r.choice("abcdefgh") for _ in range(r.randint(3, 4)))
    B, m = r.choice([3, 5, 7, 10, 31]), r.choice([11, 13, 17, 97, 101])
    h, s = 0, []
    for c in w:
        x = ord(c) - 96
        n = (h * B + x) % m
        s.append(f"{c}: ({h} × {B} + {x}) mod {m} = {n}."); h = n
    return Q(f"A string hash starts with h = 0. For each character in turn it sets h = (h × {B} + v) mod {m}, where v is 1 for a, 2 for b, and so on. What is the hash of \"{w}\"?", ansint(h), s, marks=3)


@gen(23, "Choosing a structure")
def struct_mcq(r):
    D = [("reads item number i for random values of i, millions of times, and never inserts in the middle", "Dynamic array", "Arrays give constant-time access by index."),
         ("checks whether each incoming username has been seen before, with no need for any order", "Hash table", "A hash table does this in expected constant time."),
         ("moves nodes, to which it already holds pointers, to the front of a long sequence", "Doubly linked list", "Only a few pointers change."),
         ("often asks for all keys between two given values, and also inserts and deletes keys", "Balanced search tree", "A tree keeps the keys in order."),
         ("counts how many times each word occurs in a large text", "Hash table", "Each word is a key that is looked up and updated."),
         ("scans through all the items again and again, and must use the cache well", "Dynamic array", "The items are next to each other in memory."),
         ("needs the next larger key after a given key, and has frequent insertions", "Balanced search tree", "Finding a successor takes logarithmic time in a balanced tree."),
         ("removes items from the middle of a sequence using a stored pointer to the item", "Doubly linked list", "A known node is unlinked in constant time."),
         ("stores temperatures in time order, adds new ones at the end and reads them by position", "Dynamic array", "Appends take constant amortised time and access by index takes constant time."),
         ("finds a customer record from an exact customer code as fast as possible on average", "Hash table", "This is an exact lookup by key.")]
    d, a, e = r.choice(D)
    who = r.choice(["A program", "A service", "An app"])
    return mcq(r, f"{who} {d}. Which structure suits it best?", a, [x for x in ["Dynamic array", "Hash table", "Doubly linked list", "Balanced search tree"] if x != a], e)
