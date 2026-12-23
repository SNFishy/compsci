"""Shared helpers for the computer science question generators.

A generator takes a random.Random and returns Q(...) or mcq(...). Answers must be COMPUTED by code, never typed in.
chk types: int (exact) · num (3 s.f. tolerance) · bits · hex · str (program output: spacing, quotes and case forgiven) · seq (list in order) · text (word answers)
"""
import random, io, contextlib, math, re


def fmt(v, sf=3):
    if isinstance(v, int) or float(v).is_integer() and abs(v) < 1e15:
        return str(int(v))
    return f"{v:.{sf}g}" if 1e-3 <= abs(v) < 10 ** sf else f"{v:.{sf}g}" if abs(v) < 1e-3 else str(round(v, 1))


def commas(n):
    return f"{n:,}"


# ---------------------------------------------------------------- answer kinds: each returns (chk, typed answer, shown answer)
def ansint(v):
    return {"t": "int", "v": int(v)}, str(int(v)), f"{int(v):,}".replace(",", "{,}")


def ansnum(v, tol=0.006, unit=""):
    s = fmt(float(v), 4)
    return {"t": "num", "v": float(v), "tol": tol}, s, s + (r"\text{ " + unit + "}" if unit else "")


def tt(s):
    s = str(s)
    for a, b in (("\\", r"\textbackslash "), ("{", r"\{"), ("}", r"\}"), ("_", r"\_"), ("%", r"\%"), ("&", r"\&"), ("#", r"\#"), ("^", r"\char94 "), ("~", r"\char126 ")):
        s = s.replace(a, b) if a not in "{}" or a == "{" or a == "}" else s
    return r"\texttt{" + s.replace(" ", r"\ ").replace("[[", "[{}[") + "}"


def ansbits(s):
    return {"t": "bits", "v": s.replace(" ", "")}, s, tt(s)


def anshex(s):
    s = s.upper()
    return {"t": "hex", "v": s}, s, tt(s)


def ansstr(s):
    """Exact program output (spacing, quotes and letter case are forgiven)."""
    return {"t": "str", "v": str(s)}, str(s), tt(s).replace("\n", r"} \ \texttt{")


def ansseq(items):
    items = [str(i) for i in items]
    return {"t": "seq", "items": items}, ", ".join(items), tt(", ".join(items))


def anstext(shown, *alts):
    return {"t": "text", "alts": [shown, *alts]}, shown, r"\text{" + shown + "}"


# ---------------------------------------------------------------- code in questions
def code(src, lang="python"):
    return f"\n```{lang}\n{src.strip(chr(10))}\n```\n"


def run(src):
    """What a Python program prints."""
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(compile(src, "<q>", "exec"), {"__name__": "__main__"})
    return buf.getvalue().rstrip("\n")


# ---------------------------------------------------------------- question builders
def Q(q, answer, work, marks=2, hint=None, lvl=None):
    """answer: one of the ans*() results. work: list of worked steps; the last step should reach the answer."""
    chk, typed, shown = answer
    pts, need = [], max(0, marks - 1)
    steps = list(work[:-1]) or list(work)
    if need:
        per = max(1, math.ceil(len(steps) / need))
        for i in range(need):
            ch = steps[i * per:(i + 1) * per]
            pts.append((ch[-1] if ch else "Correct method shown") + " ✓")
    pts.append(f"Answer: ${shown}$ ✓")
    return {"q": q, "ans": shown, "chk": chk, "a": typed, "work": list(work), "marks": marks, "ms": pts, "lvl": lvl or (1 if marks <= 2 else 2 if marks <= 4 else 3), "hint": hint}


def mcq(r, q, right, wrongs, ex=""):
    """Multiple choice: right answer plus 3 distinct wrong ones."""
    opts = [str(right)]
    for w in wrongs:
        if str(w) not in opts:
            opts.append(str(w))
    if len(opts) < 4:
        return None
    opts = opts[:4]
    order = list(range(4))
    r.shuffle(order)
    return {"kind": "mcq", "q": q, "opts": [opts[i] for i in order], "ans": order.index(0), "ex": ex, "marks": 1, "lvl": 1}


GENS = {}    # chapter -> [(fn, topic, weight)]


def gen(ch, topic, weight=1):
    def deco(f):
        GENS.setdefault(ch, []).append((f, topic, weight))
        f.ch, f.topic = ch, topic
        return f
    return deco


def make_from(f, seed):
    for tries in range(40):
        out = f(random.Random(f"{seed}|{tries}"))
        if out:
            for k in ("q", "ex"):          # "A 8 KiB cache" -> "An 8 KiB cache"
                if out.get(k):
                    out[k] = re.sub(r"\b([Aa]) (8\d{0,2}|11|18)(?=[- ](?:[a-z]|[KMGT]i?B\b))", r"\1n \2", out[k])
            out.update(ch=f.ch, topic=f.topic, gen=f.__name__)
            return out
    raise RuntimeError(f"generator {f.__name__} failed")


def make(ch, i, salt=""):
    G = GENS[ch]
    return make_from(G[i % len(G)][0], f"{salt}|{ch}|{i}")
