"""Generators for chapters 1 to 6 (A-level): programming, functions, OOP, testing, binary, data representation."""
from .core import *


# ------------------------------------------------------------------ helpers (also used by part1b)
def exact(v, unit=""):
    """A terminating decimal shown in full (ansnum shortens to 4 s.f.)."""
    v = float(v)
    s = str(int(v)) if v.is_integer() else f"{v:.10f}".rstrip("0")
    return {"t": "num", "v": v, "tol": 1e-5}, s, s + (r"\text{ " + unit + "}" if unit else "")


def sort_q(r, stem, bank, cats, ex="{0} belongs under {1}."):
    """An mcq made from a bank of (item, category) pairs."""
    item, cat = r.choice(bank)
    wrongs = [c for c in cats if c != cat]
    r.shuffle(wrongs)
    return mcq(r, stem.format(item), cat, wrongs, ex.format(item, cat))


def tc(n, bits=8):
    return format(n % 2 ** bits, f"0{bits}b")


def untc(s):
    s = s.replace(".", "")
    return int(s, 2) - (2 ** len(s) if s[0] == "1" else 0)


# ================================================================== 1 Programming fundamentals
@gen(1, "DIV and MOD")
def c1_units(r):
    big, small, k, noun = r.choice([("minutes", "seconds", 60, "a timer"), ("hours", "minutes", 60, "a journey"), ("weeks", "days", 7, "a holiday plan"), ("dozens", "eggs", 12, "a farm order"), ("feet", "inches", 12, "a plank")])
    n = r.randint(3 * k, 14 * k)
    a, b = divmod(n, k)
    return Q(f"{noun.capitalize()} is recorded as {n} {small}. Using DIV and MOD with {k}, give the number of whole {big} and the {small} left over, in that order, separated by a comma.",
             ansseq([a, b]), [f"${n} \\operatorname{{DIV}} {k} = {a}$, because ${a} \\times {k} = {a*k}$.", f"${n} \\operatorname{{MOD}} {k} = {n} - {a*k} = {b}$.", f"The answer is {a}, {b}."], marks=2)


@gen(1, "DIV and MOD")
def c1_digits(r):
    n = r.randint(1000, 9999)
    e, how = r.choice([("n // 10 % 10", "removes the units digit, then takes the next one"), ("n // 100 % 10", "removes two digits, then takes the next one"), ("n % 100 // 10", "keeps the last two digits, then drops the units"),
                       ("n // 1000 + n % 10", "adds the first digit to the last digit"), ("n % 100 - n // 100", "takes the first two digits (as a number) from the last two")])
    src = f"n = {n}\nprint({e})"
    out = run(src)
    return Q(code(src) + "\nWhat is output?", ansint(int(out)), [f"`//` gives the whole-number quotient and `%` gives the remainder.", f"The expression {how}.", f"The output is {out}."], marks=2)


@gen(1, "Loops")
def c1_loop_total(r):
    a, st = r.randint(1, 5), r.choice([1, 2, 3])
    b = a + st * r.randint(3, 5) + r.choice([0, 1])
    e, f = r.choice([("i", lambda i: i), ("i * i", lambda i: i * i), ("2 * i + 1", lambda i: 2 * i + 1), ("i % 3", lambda i: i % 3), ("10 - i", lambda i: 10 - i)])
    src = f"total = 0\nfor i in range({a}, {b}, {st}):\n    total = total + {e}\nprint(total)"
    vals = list(range(a, b, st))
    return Q(code(src) + "\nWhat is output?", ansint(int(run(src))), [f"`i` takes the values {', '.join(map(str, vals))}.", f"The amounts added are {', '.join(str(f(i)) for i in vals)}.", f"The output is {sum(f(i) for i in vals)}."], marks=3)


@gen(1, "Loops")
def c1_while(r):
    x, m, lim = r.randint(1, 6), r.choice([2, 3]), r.randint(40, 300)
    c = r.randint(1, 4)
    src = f"x = {x}\nn = 0\nwhile x < {lim}:\n    x = x * {m} + {c}\n    n = n + 1\nprint(n, x)"
    vals, y = [x], x
    while y < lim:
        y = y * m + c
        vals.append(y)
    return Q(code(src) + "\nGive the two values output, in order, separated by a comma.", ansseq(run(src).split()), [f"The loop runs while x is less than {lim}.", f"x takes the values {', '.join(map(str, vals))}.", f"There were {len(vals)-1} passes, so the output is {len(vals)-1}, {y}."], marks=3)


@gen(1, "Nested loops")
def c1_nested(r):
    n, k = r.randint(3, 9), r.randint(2, 7)
    kind = r.choice(["full", "tri", "tri1"])
    inner = {"full": str(k), "tri": "i", "tri1": "i + 1"}[kind]
    src = f"c = 0\nfor i in range({n}):\n    for j in range({inner}):\n        c = c + 1\nprint(c)"
    v = int(run(src))
    counts = [k if kind == "full" else i if kind == "tri" else i + 1 for i in range(n)]
    return Q(code(src) + "\nWhat is output?", ansint(v), ["The output is the number of times the inner body runs.", f"The inner loop makes {', '.join(map(str, counts))} passes for i = 0 to {n-1}.", f"The total is {v}."], marks=2)


TIMES2 = r" \times 2"
WORDS = ["PROCESSOR", "ALGORITHM", "KEYBOARD", "DATABASE", "INTERNET", "FUNCTION", "VARIABLE", "COMPILER", "REGISTER", "HARDWARE", "SOFTWARE", "PROTOCOL", "ENCRYPTION", "RECURSION"]


@gen(1, "Strings")
def c1_slice(r):
    w = r.choice(WORDS)
    a = r.randint(0, 3); b = r.randint(a + 2, len(w) - 1); c = r.randint(0, len(w) - 1)
    e = r.choice([f"w[{a}:{b}]", f"w[{a}:{b}] + w[{c}]", f"w[{c}] + w[{a}:{b}]"])
    src = f'w = "{w}"\nprint({e})'
    out = run(src)
    steps = ["Indexing starts at 0, and a slice stops before its second number.", f"`w[{a}:{b}]` is `{w[a:b]}`."]
    if f"w[{c}]" in e: steps.append(f"`w[{c}]` is `{w[c]}`.")
    return Q(code(src) + "\nWhat is output?", ansstr(out), steps + [f"The output is `{out}`."], marks=2)


@gen(1, "Selection")
def c1_select(r):
    a, b, c = r.sample(range(2, 20), 3)
    t = r.randint(10, 26)
    src = f"a, b, c = {a}, {b}, {c}\nif a > b and b > c:\n    print(a - c)\nelif a + b > {t}:\n    print(a + b)\nelif c > a or c > b:\n    print(c * 2)\nelse:\n    print(0)"
    c1, c2, c3 = a > b and b > c, a + b > t, c > a or c > b
    st = [f"`a > b and b > c` is {c1}."]
    if not c1: st.append(f"`a + b > {t}` is {c2}, as a + b = {a+b}.")
    if not c1 and not c2: st.append(f"`c > a or c > b` is {c3}.")
    out = run(src)
    return Q(code(src) + "\nWhat is output?", ansint(int(out)), st + ["Only the first true branch runs.", f"The output is {out}."], marks=2)


@gen(1, "Data types")
def c1_types(r):
    return sort_q(r, "Which data type is most suitable for {0}?", [("the number of cars in a car park", "Integer"), ("whether a user is logged in", "Boolean"), ("the height of a person in metres", "Real"), ("a postcode", "String"), ("the temperature 21.5 degrees", "Real"), ("a mobile phone number", "String"),
                  ("the number of pages in a book", "Integer"), ("whether a light is on", "Boolean"), ("a person's surname", "String"), ("the mean of several marks", "Real"), ("the year a film was released", "Integer"), ("whether a payment has been made", "Boolean"), ("an email address", "String"), ("the mass of a parcel in kilograms", "Real")],
                  ["Integer", "Real", "Boolean", "String"], "For {0}, the best type is {1}.")


@gen(1, "Conditions")
def c1_bool(r):
    x, y = r.randint(1, 9), r.randint(1, 9)
    p = [f"x > {r.randint(1, 9)}", f"y <= {r.randint(1, 9)}", f"x != y", f"x + y == {x + y + r.choice([0, 0, 1])}"]
    a, b, c = r.sample(p, 3)
    e = r.choice([f"not ({a}) or {b} and {c}", f"{a} and not ({b} or {c})", f"({a} or {b}) and {c}", f"{a} and {b} or {c}"])
    A, B, C = (eval(z, {"x": x, "y": y}) for z in (a, b, c))
    v = eval(e, {"x": x, "y": y})
    return Q(f"x = {x} and y = {y}. Is this expression True or False?\n\n`{e}`", ansstr(v), [f"`{a}` is {A}.", f"`{b}` is {B}.", f"`{c}` is {C}.", f"Applying brackets, then not, and, or gives {v}."], marks=2)


# ================================================================== 2 Functions, recursion and scope
@gen(2, "Recursion")
def c2_trace(r):
    k = r.randint(0, 5)
    a, b = r.randint(1, 4), r.randint(1, 3)
    n = r.randint(3, 6)
    body = r.choice([f"n + f(n - 1)", f"{b+1} * f(n - 1) + 1", f"f(n - 1) + {a} * n", f"{b+1} * f(n - 1) - {a}"])
    src = f"def f(n):\n    if n == 0:\n        return {k}\n    return {body}\n\nprint(f({n}))"
    env = {}
    exec(src.rsplit("\n", 1)[0], env)
    vals = [env["f"](i) for i in range(n + 1)]
    return Q(code(src) + "\nWhat is output?", ansint(vals[-1]), [f"Base case: f(0) = {k}.", *[f"f({i}) = {vals[i]}." for i in range(1, n)], f"f({n}) = {vals[-1]}, so the output is {vals[-1]}."], marks=3)


@gen(2, "Recursion")
def c2_two(r):
    a, b = r.randint(12, 90), r.randint(8, 60)
    if r.random() < .5:
        src = f"def g(a, b):\n    if b == 0:\n        return a\n    return g(b, a % b)\n\nprint(g({a}, {b}))"
        t, x, y = [], a, b
        while True:
            t.append(f"g({x}, {y})")
            if y == 0: break
            x, y = y, x % y
        v = x
    else:
        a, b = r.randint(2, 12), r.randint(5, 20)
        src = f"def g(a, b):\n    if b == 0:\n        return 0\n    if b % 2 == 1:\n        return a + g(a * 2, b // 2)\n    return g(a * 2, b // 2)\n\nprint(g({a}, {b}))"
        t, x, y = [], a, b
        while y: t.append(f"g({x}, {y})"); x, y = x * 2, y // 2
        t.append(f"g({x}, 0)"); v = a * b
    assert int(run(src)) == v
    return Q(code(src) + "\nWhat is output?", ansint(v), [f"The calls are {', '.join(t)}.", "The last call is the base case, and the results are then passed back up.", f"The output is {v}."], marks=3)


@gen(2, "Recursion")
def c2_calls(r):
    n = r.randint(4, 40); d = r.choice([1, 2, 3]); base = r.choice([0, 1])
    src = f"def h(n):\n    if n <= {base}:\n        return n\n    return h(n - {d}) + 1"
    c, m, seq = 1, n, [n]
    while m > base: m -= d; c += 1; seq.append(m)
    show = ", ".join(map(str, seq)) if len(seq) < 9 else ", ".join(map(str, seq[:3])) + ", ..., " + str(seq[-1])
    return Q(code(src) + f"\nHow many calls of `h` are made in total when `h({n})` is evaluated, counting the first call?", ansint(c), [f"The argument falls by {d} each time: {show}.", f"The calls stop when the argument is {base} or less.", f"That is {c} calls."], marks=2)


@gen(2, "Recursion")
def c2_fibcalls(r):
    n = r.randint(4, 8); p, q = r.choice([(1, 2), (1, 3), (2, 3), (1, 1)])
    a, b = r.randint(1, 3), r.randint(1, 3)
    lim = max(p, q)
    src = f"def t(n):\n    if n < {lim}:\n        return {a}\n    return t(n - {p}) + t(n - {q}) + {b}\n\nprint(t({n}))"
    v = {}
    for i in range(n + 1): v[i] = a if i < lim else v[i - p] + v[i - q] + b
    assert int(run(src)) == v[n]
    return Q(code(src) + "\nWhat is output?", ansint(v[n]), [f"For n below {lim} the value is {a}.", *[f"t({i}) = {v[i-p]} + {v[i-q]} + {b} = {v[i]}." for i in range(lim, n)], f"t({n}) = {v[n-p]} + {v[n-q]} + {b} = {v[n]}."], marks=4)


@gen(2, "Scope")
def c2_scope(r):
    x, a, b, y = r.randint(1, 20), r.randint(1, 9), r.randint(2, 5), r.randint(1, 9)
    g = r.random() < .5
    src = f"x = {x}\n\ndef f(y):\n" + ("    global x\n" if g else "") + f"    x = y * {b}\n    return x + {a}\n\nz = f({y})\nprint(x, z)"
    out = run(src)
    return Q(code(src) + "\nGive the two values output, in order, separated by a comma.", ansseq(out.split()), [f"Inside f, x becomes ${y} \\times {b} = {y*b}$ and the function returns ${y*b} + {a} = {y*b+a}$.",
             ("`global x` means the main program's x is changed." if g else f"That x is local, so the main program's x is still {x}."), f"The output is {', '.join(out.split())}."], marks=3)


@gen(2, "Passing parameters")
def c2_byref(r):
    a, b, k, m = r.randint(2, 15), r.randint(2, 15), r.randint(1, 9), r.randint(2, 4)
    r1, r2 = r.choice([(True, False), (False, True), (True, True)])
    m1, m2 = ("byRef" if r1 else "byVal"), ("byRef" if r2 else "byVal")
    src = f"procedure change(x : {m1}, y : {m2})\n    x = x + {k}\n    y = y * {m} + x\nendprocedure\n\na = {a}\nb = {b}\nchange(a, b)\nprint(a, b)"
    nx = a + k; ny = b * m + nx
    return Q(code(src, "text") + "\nGive the values of a and b that are output, in order, separated by a comma.", ansseq([nx if r1 else a, ny if r2 else b]),
             [f"Inside the procedure x becomes {nx}, and y becomes ${b} \\times {m} + {nx} = {ny}$.", f"x is passed {'by reference, so a changes to ' + str(nx) if r1 else 'by value, so a stays at ' + str(a)}.", f"y is passed {'by reference, so b changes to ' + str(ny) if r2 else 'by value, so b stays at ' + str(b)}.", f"The output is {nx if r1 else a}, {ny if r2 else b}."], marks=3)


@gen(2, "Map, filter and reduce")
def c2_hof(r):
    L = r.sample(range(1, 15), 5); t, k = r.randint(4, 9), r.randint(2, 5)
    kind = r.choice(["mf", "f", "r"])
    if kind == "mf":
        src = f"nums = {L}\na = map(lambda x: x * {k}, nums)\nb = filter(lambda x: x % 2 == 0, a)\nprint(sum(b))"
        a = [x * k for x in L]; b = [x for x in a if x % 2 == 0]; v = sum(b)
        st = [f"map gives {a}.", f"filter keeps the even values: {b}.", f"The sum is {v}."]
    elif kind == "f":
        src = f"nums = {L}\na = filter(lambda x: x > {t}, nums)\nb = map(lambda x: x - {t}, a)\nprint(sum(b))"
        a = [x for x in L if x > t]; b = [x - t for x in a]; v = sum(b)
        st = [f"filter keeps {a}.", f"map gives {b}.", f"The sum is {v}."]
    else:
        src = f"from functools import reduce\nnums = {L}\nprint(reduce(lambda a, b: a + b * {k}, nums, 0))"
        v = sum(L) * k
        st = [f"The running value starts at 0, and each step adds {k} times the next item.", f"That is ${k} \\times {sum(L)}$.", f"The output is {v}."]
    assert int(run(src)) == v
    return Q(code(src) + "\nWhat is output?", ansint(v), st, marks=3)


@gen(2, "Function composition")
def c2_comp(r):
    a, b, c, x = r.randint(2, 6), r.randint(1, 9), r.randint(1, 9), r.randint(1, 8)
    f, g = f"{a}x + {b}", r.choice([f"x^2 - {c}", f"x^2 + {c}"])
    G = lambda z: z * z + (c if "+" in g else -c)
    F = lambda z: a * z + b
    if r.random() < .5:
        return Q(f"$f(x) = {f}$ and $g(x) = {g}$. Find $(g \\circ f)({x})$.", ansint(G(F(x))), ["$g \\circ f$ means apply f first.", f"$f({x}) = {F(x)}$.", f"$g({F(x)}) = {G(F(x))}$."], marks=2)
    return Q(f"$f(x) = {f}$ and $g(x) = {g}$. Find $(f \\circ g)({x})$.", ansint(F(G(x))), ["$f \\circ g$ means apply g first.", f"$g({x}) = {G(x)}$.", f"$f({G(x)}) = {F(G(x))}$."], marks=2)


@gen(2, "Key terms")
def c2_terms(r):
    B = [("A variable that can be used only inside the subroutine where it is declared", "Local variable"), ("The value passed to a subroutine in a call", "Argument"), ("The variable in a subroutine's definition that receives a value", "Parameter"), ("The input for which a recursive function makes no further call", "Base case"),
         ("The data pushed onto the call stack for one call", "Stack frame"), ("A subroutine that returns a value", "Function"), ("A subroutine that does not return a value", "Procedure"), ("The error caused by recursion that never stops", "Stack overflow"), ("A function that takes another function as an argument", "Higher-order function"),
         ("The part of a program in which a variable can be used", "Scope"), ("Sending a subroutine a copy of the data", "Passing by value"), ("Sending a subroutine the address of the data", "Passing by reference")]
    q, a = r.choice(B)
    w = [t for _, t in B if t != a]; r.shuffle(w)
    return mcq(r, f"Which term matches this description? {q}.", a, w, f"{a}: {q[0].lower()}{q[1:]}.")


# ================================================================== 3 Object-oriented programming
@gen(3, "Objects and state")
def c3_state(r):
    a, b, d, w, c = r.randint(20, 90), r.randint(20, 90), r.randint(5, 30), r.randint(5, 19), r.randint(1, 4)
    ali = r.random() < .5
    src = f"class Acc:\n    def __init__(self, bal):\n        self.bal = bal\n    def pay(self, n):\n        self.bal = self.bal + n\n\np = Acc({a})\nq = {'p' if ali else f'Acc({b})'}\np.pay({d})\nq.pay(-{w})\nprint(p.bal, q.bal)"
    out = run(src).split()
    st = ["`q = p` copies the reference, so p and q are the same object.", f"Both calls change it: ${a} + {d} - {w} = {out[0]}$."] if ali else [f"p and q are separate objects. p has ${a} + {d} = {out[0]}$.", f"q has ${b} - {w} = {out[1]}$."]
    return Q(code(src) + "\nGive the two values output, in order, separated by a comma.", ansseq(out), st + [f"The output is {', '.join(out)}."], marks=3)


@gen(3, "Polymorphism")
def c3_poly(r):
    a, b, c = r.sample(range(2, 12), 3); n = r.randint(3, 9)
    k = r.choice(["+", "*"])
    objs = [r.choice("PQR") for _ in range(4)]
    if len(set(objs)) < 2: return None
    src = f"class P:\n    def f(self, x): return x + {a}\nclass Q(P):\n    def f(self, x): return x * {b}\nclass R(P):\n    pass\n\nfor obj in [{', '.join(o + '()' for o in objs)}]:\n    print(obj.f({n}))"
    out = run(src).split()
    return Q(code(src) + "\nList the values output, in order, separated by commas.", ansseq(out), [f"P's version gives ${n} + {a} = {n+a}$.", f"Q overrides f, giving ${n} \\times {b} = {n*b}$.", "R has no f of its own, so it inherits P's version.", f"The output is {', '.join(out)}."], marks=3)


@gen(3, "Method look-up")
def c3_lookup(r):
    a, b, c = r.sample(range(1, 30), 3); k = r.randint(2, 5)
    sup = r.random() < .5
    src = f"class A:\n    def g(self): return {a}\n    def h(self): return self.g() * {k}\nclass B(A):\n    def g(self): return " + (f"super().g() + {b}" if sup else str(b)) + f"\n\nprint(A().h(), B().h())"
    out = run(src).split(); gb = a + b if sup else b
    return Q(code(src) + "\nGive the two values output, in order, separated by a comma.", ansseq(out), [f"For an A object, g gives {a}, so h gives ${a} \\times {k} = {out[0]}$.", f"B inherits h, but `self.g()` finds B's own g first" + (f", which gives ${a} + {b} = {gb}$." if sup else f", which gives {gb}."), f"So B's h gives ${gb} \\times {k} = {out[1]}$, and the output is {', '.join(out)}."], marks=3)


@gen(3, "Inheritance")
def c3_ctor(r):
    a, b, m = r.randint(2, 20), r.randint(2, 9), r.randint(2, 6)
    src = f"class Shape:\n    def __init__(self, w):\n        self.w = w\n        self.n = 1\nclass Box(Shape):\n    def __init__(self, w, d):\n        super().__init__(w + {m})\n        self.n = self.n + d\n\nx = Box({a}, {b})\nprint(x.w * x.n)"
    v = int(run(src))
    return Q(code(src) + "\nWhat is output?", ansint(v), [f"The superclass constructor sets `w` to ${a} + {m} = {a+m}$ and `n` to 1.", f"Then `n` becomes $1 + {b} = {1+b}$.", f"The output is ${a+m} \\times {1+b} = {v}$."], marks=3)


@gen(3, "Inheritance and composition")
def c3_count(r):
    p, q, s = r.randint(2, 7), r.randint(2, 7), r.randint(2, 4)
    if r.random() < .5:
        return Q(f"Characters in a game have one of {p} ways of moving, one of {q} weapons and one of {s} kinds of armour. If a separate subclass is written for every combination, how many subclasses are needed?", ansint(p * q * s), ["Each combination needs its own class, so multiply the numbers of options.", f"${p} \\times {q} \\times {s} = {p*q*s}$, so {p*q*s} subclasses."], marks=2)
    return Q(f"Characters in a game have one of {p} ways of moving, one of {q} weapons and one of {s} kinds of armour. With composition there is one class for each option and a single `Character` class that holds one of each. How many classes are needed in total?", ansint(p + q + s + 1), ["Each option needs one class, so add the numbers of options.", f"${p} + {q} + {s} = {p+q+s}$ option classes.", f"Adding `Character` gives {p+q+s+1}."], marks=2)


@gen(3, "Class relationships")
def c3_rel(r):
    B = [("a poodle and a dog", "Inheritance"), ("a football club and its players, who can move to another club", "Aggregation"), ("a building and its floors", "Composition"), ("a savings account and an account", "Inheritance"), ("a playlist and songs that stay in the library if it is deleted", "Aggregation"), ("an invoice and its invoice lines, which are deleted with it", "Composition"),
         ("a tablet and a computer", "Inheritance"), ("a school department and teachers who still exist if it closes", "Aggregation"), ("a chessboard and its squares", "Composition"), ("a van and a vehicle", "Inheritance"), ("a museum exhibition and paintings that are on loan", "Aggregation"), ("a book and its chapters", "Composition")]
    return sort_q(r, "Which relationship best describes {0}?", B, ["Inheritance", "Aggregation", "Composition", "Overloading"], "{0}: {1}. Inheritance is 'is a', aggregation is a weak 'has a' and composition is a strong 'has a'.")


@gen(3, "Key terms")
def c3_terms(r):
    B = [("Keeping data private and changing it only through methods", "Encapsulation"), ("A subclass taking on the methods of a superclass", "Inheritance"), ("The same method call behaving differently for objects of different classes", "Polymorphism"), ("Creating an object from a class", "Instantiation"), ("A subclass replacing a method that it inherited", "Overriding"),
         ("The method that sets up a new object", "Constructor"), ("A method that returns the value of a private attribute", "Getter"), ("A method that can be called without creating an object", "Static method"), ("A method with no body that subclasses must supply", "Abstract method"), ("Access from the class and its subclasses only", "Protected"), ("Access from inside the class only", "Private")]
    q, a = r.choice(B)
    w = [t for _, t in B if t != a]; r.shuffle(w)
    return mcq(r, f"Which object-oriented term matches this description? {q}.", a, w, f"{a}: {q[0].lower()}{q[1:]}.")


# ================================================================== 4 Testing and software development
@gen(4, "Boundary data")
def c4_bound(r):
    a = r.randint(0, 40); b = a + r.randint(5, 90)
    w = r.choice(["an age", "a percentage mark", "a number of tickets", "a room number", "a quantity", "a speed setting"])
    return Q(f"A program accepts {w} as a whole number from {a} to {b} inclusive. List the four boundary test values (each limit, and the value just outside it) in ascending order, separated by commas.", ansseq([a - 1, a, b, b + 1]),
             [f"The limits {a} and {b} should be accepted.", f"The values just outside, {a-1} and {b+1}, should be rejected.", f"In order: {a-1}, {a}, {b}, {b+1}."], marks=2)


@gen(4, "Kinds of test data")
def c4_kind(r):
    a = r.choice([1, 5, 10, 18, 20]); b = a + r.choice([10, 15, 30, 50])
    kind = r.choice(["Normal data", "Boundary data that should be accepted", "Boundary data that should be rejected", "Erroneous data of the wrong type"])
    v = {"Normal data": r.randint(a + 3, b - 3), "Boundary data that should be accepted": r.choice([a, b]), "Boundary data that should be rejected": r.choice([a - 1, b + 1]), "Erroneous data of the wrong type": r.choice(['"seven"', '"ten"', '"x"'])}[kind]
    cats = ["Normal data", "Boundary data that should be accepted", "Boundary data that should be rejected", "Erroneous data of the wrong type"]
    return mcq(r, f"A program should accept whole numbers from {a} to {b} inclusive. What kind of test data is {v}?", kind, [c for c in cats if c != kind], f"The range is {a} to {b}, so {v} is: {kind.lower()}.")


@gen(4, "Trace tables")
def c4_trace(r):
    a, b = r.randint(10, 60), r.randint(2, 7)
    src = f"a = {a}\nb = {b}\nc = 0\nwhile a >= b:\n    a = a - b\n    c = c + 1\n    b = b + 1\nprint(a, b, c)"
    st, x, y, c = [], a, b, 0
    while x >= y:
        x -= y; c += 1; y += 1; st.append(f"Pass {c}: a = {x}, b = {y}, c = {c}.")
    out = run(src).split()
    return Q("Trace this program." + code(src) + "\nGive the three values output, in order, separated by commas.", ansseq(out), st + [f"The condition is now false, so the output is {', '.join(out)}."], marks=4)


@gen(4, "Trace tables")
def c4_trace2(r):
    L = r.sample(range(1, 40), 6)
    kind = r.choice(["max", "count", "second"])
    if kind == "max":
        src = f"a = {L}\nm = a[0]\nc = 0\nfor x in a:\n    if x > m:\n        m = x\n        c = c + 1\nprint(m, c)"; pur = "m is the largest item so far and c counts how many times it is replaced."
    elif kind == "count":
        t = r.randint(10, 25)
        src = f"a = {L}\nm = 0\nc = 0\nfor x in a:\n    if x < {t}:\n        m = m + x\n        c = c + 1\nprint(m, c)"; pur = f"m is the total and c the number of items below {t}."
    else:
        src = f"a = {L}\nm = 0\nc = 0\nfor i in range(1, len(a)):\n    if a[i] > a[i - 1]:\n        m = m + a[i] - a[i - 1]\n        c = c + 1\nprint(m, c)"; pur = "m adds up the rises between neighbouring items and c counts the rises."
    out = run(src).split()
    return Q("Trace this program." + code(src) + "\nGive the two values output, in order, separated by a comma.", ansseq(out), [pur, "Work along the list, updating m and c only when the condition is true.", f"The output is {', '.join(out)}."], marks=3)


@gen(4, "Paths and branches")
def c4_paths(r):
    n = r.randint(3, 12)
    if r.random() < .5:
        return Q(f"A subroutine contains {n} independent IF...ELSE statements, one after another and none nested. How many different paths are there through it?", ansint(2 ** n), ["Each decision doubles the number of paths.", f"$2^{{{n}}} = {2**n}$."], marks=2)
    k = r.randint(3, 9)
    return Q(f"A subroutine asks {n} independent yes/no questions one after another. Testing one path takes {k} seconds. How many seconds would it take to test every path once?", ansint(k * 2 ** n), [f"There are $2^{{{n}}} = {2**n}$ paths.", f"${2**n} \\times {k} = {k*2**n}$ seconds."], marks=2)


@gen(4, "Kinds of error")
def c4_err(r):
    B = [("a closing bracket is missing from a print statement", "Syntax error"), ("a program divides by a variable that has the value 0", "Runtime error"), ("a loop runs one time too few and the total is wrong", "Logic error"), ("the keyword `while` is typed as `whlie`", "Syntax error"), ("a program tries to read index 5 of a list with 5 items", "Runtime error"),
         ("a discount is added to a price when it should be taken away", "Logic error"), ("the text `abc` is cast to an integer while the program is running", "Runtime error"), ("a colon is left out after an `if` condition", "Syntax error"), ("`<` is used where `<=` was needed, so one valid value is refused", "Logic error"), ("a program tries to open a file that does not exist", "Runtime error"),
         ("a mean is calculated by dividing by the wrong number", "Logic error"), ("a string has an opening quote mark but no closing one", "Syntax error")]
    return sort_q(r, "Which kind of error is this: {0}?", B, ["Syntax error", "Runtime error", "Logic error", "Overflow error"], "{1}: {0}.")


@gen(4, "Methodologies")
def c4_method(r):
    B = [("each stage is signed off before the next begins", "Waterfall"), ("every cycle includes a careful analysis of risk", "Spiral"), ("two programmers share one computer and release small versions often", "Extreme programming"), ("a prototype is refined with the user until it is accepted", "Rapid application development"), ("the requirements are fixed and fully known, and full documentation is wanted", "Waterfall"),
         ("the project is large and very risky, and risk experts are available", "Spiral"), ("code quality comes first, with pair programming and constant automated tests", "Extreme programming"), ("users are unsure what they want until they have tried a rough version", "Rapid application development"), ("going back to an earlier stage is slow and expensive", "Waterfall"), ("objectives are set, risks analysed, a version built and the next cycle planned, again and again", "Spiral")]
    return sort_q(r, "Which methodology is described? In this project, {0}.", B, ["Waterfall", "Spiral", "Extreme programming", "Rapid application development"], "The description matches {1}: {0}.")


@gen(4, "Finding faults")
def c4_fault(r):
    a, b = r.randint(1, 6), r.randint(8, 16)
    k = r.choice([1, 2])
    good = sum(range(a, b + 1)); src = f"total = 0\ni = {a}\nwhile i < {b}:\n    total = total + i\n    i = i + 1\nprint(total)"
    v = int(run(src))
    return Q(f"This program should add all the whole numbers from {a} to {b} inclusive, but it has a logic error." + code(src) + "\nBy how much is the output too small?", ansint(good - v), [f"The loop stops when i reaches {b}, so {b} is never added.", f"The output is {v}, but the right total is {good}.", f"It is too small by {good - v}."], marks=2)


# ================================================================== 5 Number systems
@gen(5, "Converting bases")
def c5_d2b(r):
    n = r.randint(33, 255); b = format(n, "08b")
    cols = [2 ** (7 - i) for i, c in enumerate(b) if c == "1"]
    if r.random() < .5:
        return Q(f"Convert the denary number {n} to 8-bit unsigned binary.", ansbits(b), [f"Find the powers of 2 that add up to {n}: ${' + '.join(map(str, cols))}$.", f"Put a 1 in each of those columns: {b}."], marks=2)
    return Q(f"Convert the unsigned binary number `{b}` to denary.", ansint(n), [f"Add the column values where there is a 1: ${' + '.join(map(str, cols))}$.", f"The total is {n}."], marks=2)


@gen(5, "Converting bases")
def c5_hex(r):
    n = r.randint(20, 4095) if r.random() < .4 else r.randint(20, 255); h = format(n, "X")
    k = r.choice(["h2d", "d2h", "b2h", "h2b"])
    if k == "h2d":
        parts = [f"{int(c, 16)} \\times {16**(len(h)-1-i)}" for i, c in enumerate(h)]
        return Q(f"Convert the hexadecimal number `{h}` to denary.", ansint(n), [f"Use the column values: ${' + '.join(parts)}$.", f"The total is {n}."], marks=2)
    if k == "d2h":
        st, m = [], n
        while m: st.append(f"${m} \\div 16 = {m//16}$ remainder {m%16} ({m%16:X})."); m //= 16
        return Q(f"Convert the denary number {n} to hexadecimal.", anshex(h), st + [f"Read the remainders from last to first: {h}."], marks=2)
    b = format(n, f"0{4*len(h)}b"); g = " ".join(b[i:i+4] for i in range(0, len(b), 4))
    if k == "b2h":
        return Q(f"Convert the binary number `{b}` to hexadecimal.", anshex(h), [f"Split into nibbles: {g}.", f"Convert each one: {h}."], marks=2)
    return Q(f"Convert the hexadecimal number `{h}` to binary, using 4 bits for each digit.", ansbits(b), [f"Convert each digit to a nibble: {g}.", f"The binary number is {b}."], marks=2)


@gen(5, "Two's complement")
def c5_neg(r):
    n = r.randint(3, 128); p = format(n, "08b"); f = "".join("10"[int(c)] for c in p); t = tc(-n)
    if r.random() < .5:
        return Q(f"Write $-{n}$ in 8-bit two's complement.", ansbits(t), [f"{n} in 8 bits is {p}.", f"Flip every bit: {f}.", f"Add 1: {t}."], marks=3)
    cols = [str(2 ** (7 - i)) for i, c in enumerate(t) if c == "1" and i]
    return Q(f"The byte `{t}` is in two's complement. Convert it to denary.", ansint(-n), ["The first column is worth $-128$.", f"${' + '.join(['-128'] + cols)}$.", f"The value is $-{n}$."], marks=2)


@gen(5, "Binary addition")
def c5_add(r):
    a, b = r.randint(20, 140), r.randint(20, 110); s = a + b
    if s > 255: return None
    return Q(f"Add the unsigned binary numbers `{a:08b}` and `{b:08b}`. Give the 8-bit result.", ansbits(f"{s:08b}"), ["Add from the right, using $1 + 1 = 10$ and $1 + 1 + 1 = 11$ and carrying as needed.", f"Check in denary: ${a} + {b} = {s}$.", f"The result is {s:08b}."], marks=2)


@gen(5, "Two's complement")
def c5_sub(r):
    a, b = r.randint(5, 120), r.randint(5, 120)
    if a == b: return None
    s = tc(a - b)
    return Q(f"Work out ${a} - {b}$ by adding in 8-bit two's complement. Give the 8-bit result.", ansbits(s), [f"${a}$ is {tc(a)}.", f"$-{b}$ is {tc(-b)}.", f"Add them and ignore any ninth bit: {s}, which is ${a-b}$."], marks=3)


@gen(5, "Overflow")
def c5_over(r):
    a, b = r.randint(130, 250), r.randint(100, 250); s = a + b
    if s < 256: return None
    return Q(f"An 8-bit register holds unsigned integers. {b} is added to a register holding {a}, and any ninth bit is lost. What denary value is left in the register?", ansint(s - 256), [f"${a} + {b} = {s}$, which is more than 255, so overflow occurs.", f"The lost bit is worth 256: ${s} - 256 = {s-256}$."], marks=2)


@gen(5, "Shifts and masks")
def c5_mask(r):
    x, m = r.randint(16, 255), r.randint(1, 254)
    op, sym, f, say = r.choice([("AND", "&", x & m, "1 only where both bits are 1"), ("OR", "|", x | m, "1 where at least one bit is 1"), ("XOR", "^", x ^ m, "1 where the bits differ")])
    return Q(f"Find `{x:08b}` {op} `{m:08b}`. Give 8 bits.", ansbits(f"{f:08b}"), [f"{op} gives {say}, column by column.", f"The result is {f:08b}."], marks=2)


@gen(5, "Shifts and masks")
def c5_shift(r):
    k = r.randint(1, 4)
    if r.random() < .5:
        n = r.randint(3, 255 >> k); v = n << k
        return Q(f"The 8-bit unsigned number `{n:08b}` is shifted left logically by {k} place{'s' * (k > 1)}. Give the result in denary.", ansint(v), [f"The number is {n}.", f"Shifting left by {k} multiplies by $2^{k} = {2**k}$ (no 1 is lost).", f"${n} \\times {2**k} = {v}$."], marks=2)
    n = r.randint(40, 255); v = n >> k
    return Q(f"The 8-bit unsigned number `{n:08b}` is shifted right logically by {k} place{'s' * (k > 1)}. Give the result in denary.", ansint(v), [f"The number is {n}.", f"Shifting right by {k} divides by $2^{k} = {2**k}$ and drops the remainder.", f"${n} \\operatorname{{DIV}} {2**k} = {v}$."], marks=2)


@gen(5, "Fixed point")
def c5_fixed(r):
    f = r.choice([2, 3, 4]); n = r.choice([r.randint(9, 127), r.randint(-127, -9)])
    if n % 2 == 0: return None
    b = tc(n); s = b[:8 - f] + "." + b[8 - f:]; v = n / 2 ** f
    if r.random() < .6:
        return Q(f"The number `{s}` is in 8-bit fixed point two's complement, with {f} bits after the binary point. Convert it to denary.", exact(v), [f"Without the point, the bits stand for {n}.", f"The point moves {f} places, so divide by $2^{f} = {2**f}$.", f"The value is {exact(v)[1]}."], marks=2)
    return Q(f"Write {exact(v)[1]} in 8-bit fixed point two's complement, with {f} bits after the binary point. Give the 8 bits without the point.", ansbits(b), [f"Multiply by $2^{f}$: ${exact(v)[1]} \\times {2**f} = {n}$.", f"Write {n} in 8-bit two's complement: {b}."], marks=3)


def _fp(r, p=8, q=4):
    e = r.randint(-3, 5)
    m = r.choice([r.randint(2 ** (p - 2), 2 ** (p - 1) - 1), r.randint(-2 ** (p - 1), -2 ** (p - 2) - 1)])
    m = m // 8 * 8 if m > 0 else -(-m // 8 * 8)
    b = tc(m, p)
    return (m, e, b) if b[0] != b[1] and m % 16 else None


@gen(5, "Floating point")
def c5_fp2d(r):
    z = _fp(r)
    if not z: return None
    m, e, b = z; v = m / 128 * 2 ** e; mm = exact(m / 128)[1]
    return Q(f"A floating point number has mantissa `{b[0]}.{b[1:]}` and exponent `{tc(e, 4)}`, both in two's complement. Convert it to denary.", exact(v), [f"The exponent is {e}.", f"The mantissa is {mm}.", f"${mm} \\times 2^{{{e}}} = {exact(v)[1]}$."], marks=3)


@gen(5, "Floating point")
def c5_d2fp(r):
    z = _fp(r)
    if not z or z[1] < 1: return None
    m, e, b = z; v = m / 128 * 2 ** e
    return Q(f"Convert {exact(v)[1]} to normalised floating point with an 8-bit mantissa and a 4-bit exponent, both in two's complement. Give the mantissa bits, then the exponent bits, separated by a comma (leave out the binary point).", ansseq([b, tc(e, 4)]),
             [f"Move the binary point until the number is between 0.5 and 1 in size (or exactly $-1$): ${exact(v)[1]} = {exact(m/128)[1]} \\times 2^{{{e}}}$.", f"The mantissa {exact(m/128)[1]} in 8-bit two's complement is {b[0]}.{b[1:]}.", f"The exponent {e} is {tc(e, 4)}.", f"The answer is {b}, {tc(e, 4)}."], marks=4)


@gen(5, "Normalisation")
def c5_norm(r):
    k = r.randint(1, 3); sig = r.choice(["01", "10"]) + "".join(r.choice("01") for _ in range(5 - k)) + "1"
    un = sig[0] * k + sig; un = un.ljust(8, "0")[:8]
    m = untc(un); e = r.randint(-2, 6)
    if sig[0] * k + sig != un.rstrip("0") and len(sig) + k > 8: return None
    nm = tc(m * 2 ** k, 8)
    if untc(nm) != m * 2 ** k or nm[0] == nm[1]: return None
    return Q(f"A floating point number has mantissa `{un[0]}.{un[1:]}` and exponent `{tc(e, 4)}`, both in two's complement. Normalise it. Give the new mantissa bits, then the new exponent bits, separated by a comma (leave out the binary point).", ansseq([nm, tc(e - k, 4)]),
             ["The first two bits of the mantissa must be different.", f"Shift the mantissa left {k} place{'s' * (k > 1)}: {nm[0]}.{nm[1:]}.", f"Reduce the exponent by {k}: ${e} - {k} = {e-k}$, which is {tc(e-k, 4)}.", f"The answer is {nm}, {tc(e-k, 4)}."], marks=3)


@gen(5, "Range of floating point")
def c5_max(r):
    p, q = r.randint(4, 8), r.choice([3, 4]); E = 2 ** (q - 1) - 1; M = 1 - 2 ** -(p - 1)
    if r.random() < .6:
        v = M * 2 ** E
        return Q(f"A floating point format has a {p}-bit mantissa and a {q}-bit exponent, both in two's complement. What is the largest positive number it can represent?", exact(v), [f"The largest mantissa is 0.{'1'*(p-1)}, which is ${exact(M)[1]}$.", f"The largest exponent is $2^{{{q-1}}} - 1 = {E}$.", f"${exact(M)[1]} \\times 2^{{{E}}} = {exact(v)[1]}$."], marks=3)
    return Q(f"A floating point format has a {p}-bit mantissa and a {q}-bit exponent, both in two's complement. What is the most negative number it can represent?", exact(-2 ** E), [f"The most negative mantissa is 1.{'0'*(p-1)}, which is $-1$.", f"The largest exponent is {E}.", f"$-1 \\times 2^{{{E}}} = {-2**E}$."], marks=3)


@gen(5, "Errors")
def c5_err(r):
    f = r.choice([1, 2, 3]); x = r.randint(105, 980) / 100; s = 2 ** f; n = round(x * s); st = n / s
    if abs(x * s - n) < 1e-9 or abs(abs(x * s - int(x * s)) - .5) < .02: return None
    ab = round(abs(x - st), 10)
    if r.random() < .5:
        return Q(f"{x} is stored in binary with {f} bit{'s' * (f > 1)} after the point, rounded to the nearest value available. What is the absolute error?", exact(ab), [f"Values are $1 \\div {s} = {exact(1/s)[1]}$ apart.", f"The nearest to {x} is {exact(st)[1]}.", f"Absolute error: {exact(ab)[1]}."], marks=3)
    v = ab / x * 100
    return Q(f"The true value {x} is stored as {exact(st)[1]}. Find the relative error as a percentage of the true value, to 3 significant figures.", ansnum(v), [f"Absolute error: {exact(ab)[1]}.", f"Divide by the true value: ${exact(ab)[1]} \\div {x}$.", f"Relative error: {fmt(v, 4)}%."], marks=2)


@gen(5, "Range")
def c5_range(r):
    n = r.randint(5, 16)
    k = r.choice(["min", "max", "umax", "pat"])
    a, w, q = {"min": (-2 ** (n-1), [-2 ** (n-1) + 1, -2 ** n, -2 ** (n-1) - 1, 0], f"the most negative integer in {n}-bit two's complement"), "max": (2 ** (n-1) - 1, [2 ** (n-1), 2 ** n - 1, 2 ** n, 2 ** (n-1) + 1], f"the largest integer in {n}-bit two's complement"),
               "umax": (2 ** n - 1, [2 ** n, 2 ** (n-1) - 1, 2 ** (n-1), 2 ** n + 1], f"the largest unsigned integer in {n} bits"), "pat": (2 ** n, [2 ** n - 1, 2 * n, 2 ** (n-1), n * n + 1], f"the number of different patterns of {n} bits")}[k]
    return mcq(r, f"What is {q}?", a, w, f"With n = {n}: patterns $2^n$, unsigned maximum $2^n - 1$, two's complement $-2^{{n-1}}$ to $2^{{n-1}} - 1$.")


# ================================================================== 6 Text, images and sound
@gen(6, "Bitmap size")
def c6_bmp(r):
    w, h = r.choice([200, 320, 400, 500, 640, 800, 1000, 1200]), r.choice([100, 200, 240, 300, 480, 500, 600, 800]); d = r.choice([1, 2, 4, 8, 16, 24])
    b = w * h * d // 8
    if r.random() < .5 or d > 8:
        return Q(f"An image is {w} by {h} pixels with a colour depth of {d} bit{'s' * (d > 1)}. Find the size of the pixel data in bytes.", ansint(b), [f"${w} \\times {h} = {w*h}$ pixels.", f"${w*h} \\times {d} = {w*h*d}$ bits.", f"Divide by 8: {b} bytes."], marks=3)
    return Q(f"An image is {w} by {h} pixels and uses {2**d} different colours. Find the size of the pixel data in bytes, using as few bits per pixel as possible.", ansint(b), [f"$2^{d} = {2**d}$, so {d} bit{'s' * (d > 1)} per pixel.", f"${w} \\times {h} \\times {d} = {w*h*d}$ bits.", f"Divide by 8: {b} bytes."], marks=3)


@gen(6, "Colour depth")
def c6_depth(r):
    c = r.randint(5, 3000); d = math.ceil(math.log2(c))
    return Q(f"An image uses {c} different colours. What is the smallest colour depth, in bits, that will do?", ansint(d), [f"$2^{{{d-1}}} = {2**(d-1)}$ is too few.", f"$2^{{{d}}} = {2**d}$ is enough.", f"So {d} bits per pixel."], marks=2)


@gen(6, "Sound file size")
def c6_sound(r):
    f, b, t, c = r.choice([8000, 11025, 16000, 22050, 44100, 48000]), r.choice([8, 16, 24]), r.choice([5, 10, 20, 30, 60, 90]), r.choice([1, 2])
    v = f * b * t * c // 8
    if r.random() < .7:
        return Q(f"A {'stereo' if c == 2 else 'mono'} sound lasting {t} seconds is sampled at {f} Hz with {b} bits per sample. Find its uncompressed size in bytes.", ansint(v), [f"Samples per channel: ${f} \\times {t} = {f*t}$.", f"Bits: ${f*t} \\times {b}{TIMES2 if c == 2 else ''} = {f*t*b*c}$.", f"Divide by 8: {v} bytes."], marks=3)
    return Q(f"An uncompressed {'stereo' if c == 2 else 'mono'} recording is sampled at {f} Hz with {b} bits per sample and takes up {v} bytes. How many seconds does it last?", ansint(t), [f"Bits stored: ${v} \\times 8 = {v*8}$.", f"Bits per second: ${f} \\times {b} \\times {c} = {f*b*c}$.", f"${v*8} \\div {f*b*c} = {t}$ seconds."], marks=3)


@gen(6, "Transfer time")
def c6_time(r):
    s = r.randint(2, 90); v = r.choice([2, 4, 5, 8, 10, 16, 20, 40])
    return Q(f"A {s} MB file is sent over a link running at {v} Mbit/s. How many seconds does it take? Use 1 MB $= 10^6$ bytes, 1 Mbit $= 10^6$ bits, and ignore any extra data sent.", exact(s * 8 / v), [f"Size in megabits: ${s} \\times 8 = {s*8}$.", f"${s*8} \\div {v} = {exact(s*8/v)[1]}$ seconds."], marks=2)


@gen(6, "Parity")
def c6_parity(r):
    b = "".join(r.choice("01") for _ in range(7)); k = r.choice(["even", "odd"]); n = b.count("1")
    p = n % 2 if k == "even" else 1 - n % 2
    return Q(f"The 7 data bits `{b}` are to be sent with {k} parity, with the parity bit placed at the front. Write the 8 bits sent.", ({"t": "bits", "v": f"{p}{b}", "loose": False}, f"{p}{b}", tt(f"{p}{b}")),
             [f"The number of 1s in the data is {n}.", f"The total must be {k}, so the parity bit is {p}.", f"The byte is {p}{b}."], marks=2)


@gen(6, "Majority voting")
def c6_vote(r):
    d = "".join(r.choice("01") for _ in range(5)); out = []
    flips = r.sample(range(5), r.randint(1, 3))
    for i, c in enumerate(d):
        t = [c] * 3
        if i in flips: j = r.randrange(3); t[j] = "10"[int(c)]
        out.append("".join(t))
    return Q(f"Data is sent with majority voting, each bit being sent three times in a row. The receiver gets `{' '.join(out)}`. What 5 bits of data does it accept?", ({"t": "bits", "v": d, "loose": False}, d, tt(d)), ["In each group of three, take the bit that occurs most often.", f"Groups {', '.join(str(f+1) for f in sorted(flips))} contain{'s' * (len(flips) == 1)} an error that is corrected.".replace("Groups", "Group" if len(flips) == 1 else "Groups"), f"The data is {d}."], marks=2)


@gen(6, "Character codes")
def c6_ascii(r):
    k = r.choice(["U", "L", "D"]); base, first = {"U": (65, "A"), "L": (97, "a"), "D": (48, "0")}[k]
    ch = chr(base + r.randint(2, 25 if k != "D" else 9)); c = ord(ch)
    if r.random() < .5:
        return Q(f"The ASCII code for `{first}` is {base}. What is the code, in denary, for `{ch}`?", ansint(c), [f"`{ch}` comes {c-base} places after `{first}`.", f"${base} + {c-base} = {c}$."], marks=1)
    return Q(f"The ASCII code for `{first}` is {base}. Write the code for `{ch}` in 7-bit binary.", ansbits(f"{c:07b}"), [f"`{ch}` comes {c-base} places after `{first}`, so its code is {c}.", f"{c} in 7-bit binary is {c:07b}."], marks=2)


@gen(6, "Check digits")
def c6_check(r):
    d = [9, 7, 8] + [r.randint(0, 9) for _ in range(9)]; o, e = sum(d[::2]), sum(d[1::2]); t = o + 3 * e; c = (10 - t % 10) % 10
    return Q(f"The first 12 digits of an ISBN-13 are `{''.join(map(str, d))}`. The digits are multiplied by 1, 3, 1, 3 and so on from the left, and added up. The check digit brings the total up to a multiple of 10. Find the check digit.", ansint(c), [f"Digits multiplied by 1 add up to {o}.", f"Digits multiplied by 3 add up to {e}, giving ${3*e}$.", f"The total is {t}, and ${t} \\operatorname{{MOD}} 10 = {t%10}$.", f"The check digit is {c}."], marks=3)


@gen(6, "Nyquist's theorem")
def c6_nyq(r):
    f = r.randint(20, 220) * 100
    if r.random() < .5:
        return Q(f"The highest frequency in a sound is {f} Hz. By Nyquist's theorem, what is the lowest suitable sample rate in Hz?", ansint(2 * f), ["The sample rate must be at least twice the highest frequency.", f"$2 \\times {f} = {2*f}$ Hz."], marks=1)
    return Q(f"A sound is sampled at {2*f} Hz. By Nyquist's theorem, what is the highest frequency in Hz that can be captured?", ansint(f), ["The highest frequency is half the sample rate.", f"${2*f} \\div 2 = {f}$ Hz."], marks=1)


@gen(6, "Scaling and file size")
def c6_scale(r):
    a, d1 = r.choice([2, 3, 4, 5]), r.choice([(8, 16), (8, 24), (4, 8), (2, 8), (1, 8), (12, 24)])
    k = a * a * d1[1] // d1[0]
    return mcq(r, f"A bitmap's width and height are both multiplied by {a}, and its colour depth goes from {d1[0]} to {d1[1]} bits. By what factor does the size of the pixel data grow?", k, [a * d1[1] // d1[0], a * a, a * a + d1[1] // d1[0], 2 * k, a + d1[1] // d1[0], k + 1], f"The number of pixels grows by ${a} \\times {a} = {a*a}$ and the bits per pixel by ${d1[1]//d1[0]}$, giving {k}.")
