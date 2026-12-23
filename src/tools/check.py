"""python3 src/tools/check.py 1,2,3 : check the content and generators of these chapters."""
import sys, os, re, json, subprocess, io, contextlib
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(H, "lib"))
import content
chs = [int(c) for c in sys.argv[1].split(",")] if len(sys.argv) > 1 else list(range(1, 47))
bad = []
MIN = dict(defs=10, eqns=3, cards=8, why=4, mcq=7, tf=6, short=4, derivs=2, order=2, oddone=2, classify=1, cause=5, mistakes=4, spec=2, walk=1, explain=1)
for n in chs:
    p = os.path.join(H, "content", f"ch{n:02d}.md")
    if not os.path.exists(p):
        bad.append(f"ch{n}: no file"); continue
    try:
        C = content.parse(p)
    except Exception as e:
        bad.append(f"ch{n}: parse error {type(e).__name__} {str(e)[:300]}"); continue
    P = lambda m: bad.append(f"ch{n}: {m}")
    for k, m in MIN.items():
        if len(C.get(k, [])) < m: P(f"{k} has {len(C.get(k, []))}, needs {m}")
    if C["n"] != n: P("wrong n")
    secs = re.findall(r"^## (\d+)\.(\d+) .+$", C["source"], flags=re.M)
    if len(secs) < 5 or any(int(a) != n for a, _ in secs): P(f"source sections {secs}")
    if len(re.findall(r"\*\*[^*$]{3,40}\*\*", C["source"])) < 8: P("fewer than 8 bold key terms in source")
    if C["source"].count("[!example]") < 2: P("needs 2 worked examples")
    blocks = re.findall(r"```python\n(.*?)```", C["source"], flags=re.S)
    if len(blocks) < 2: P("needs 2 python blocks")
    for b in blocks:
        try:
            with contextlib.redirect_stdout(io.StringIO()) as o, contextlib.redirect_stderr(io.StringIO()):
                exec(compile(b, "<b>", "exec"), {"__name__": "__main__"})
        except BaseException as e:
            P(f"python block fails: {type(e).__name__} {e} in {b[:70]!r}")
    for s in C["short"] + C["explain"]:
        if len(s["ms"]) != s["marks"]: P(f"marks {s['marks']} but {len(s['ms'])} points: {s['q'][:60]}")
    terms = {t for t, _ in C["defs"]}
    for m in re.finditer(r"\[\[(\d+) Definitions#([^|\]]+)", C["raw"].get("simple", "")):
        if int(m.group(1)) == n and m.group(2) not in terms: P(f"link to missing definition {m.group(2)!r}")
    if not re.search(r"^- \[\[\d\d Simple Notes\|\d+ · ", C["simple"], flags=re.M): P("no links to related chapters in the right shape")
    for name, sec in C["raw"].items():
        if name != "source" and "```" in sec: P(f"fenced code in {name}")
        if len(re.findall(r"(?<!\\)\$", re.sub(r"`[^`]*`", "", re.sub(r"```.*?```", "", sec, flags=re.S)))) % 2: P(f"odd number of $ in {name}")
    for sec in ("defs", "cards", "cause", "mistakes"):
        for l in content.lines(C["raw"].get(sec)):
            if l.count("::") != 1: P(f"{sec} line needs exactly one '::': {l[:70]}")
    for l in content.lines(C["raw"].get("tf")):
        if l.count("::") != 2: P(f"tf line: {l[:70]}")
import mgen
items = []
for n in chs:
    G = mgen.GENS.get(n, [])
    if len(G) < 5: bad.append(f"ch{n}: only {len(G)} generators")
    kinds = 0
    for f, topic, w in G:
        seen = set()
        for i in range(25):
            try:
                it = mgen.make_from(f, f"t{i}")
            except Exception as e:
                bad.append(f"ch{n}: {f.__name__} {type(e).__name__} {str(e)[:200]}"); break
            seen.add(it["q"]); items.append(it)
            if it.get("kind") == "mcq":
                kinds += i == 0
            elif not it["work"]: bad.append(f"ch{n}: {f.__name__} has no work")
        if len(seen) < 8: bad.append(f"ch{n}: {f.__name__} gives only {len(seen)} different questions in 25")
    if G and not kinds: bad.append(f"ch{n}: no mcq generator")
    if G and len(G) - kinds < 4: bad.append(f"ch{n}: needs at least 4 typed-answer generators")
tmp = f"/tmp/items-{os.getpid()}.json"
json.dump(items, open(tmp, "w"))
r = subprocess.run(["node", os.path.join(H, "tools", "validate.js"), tmp, os.path.join(H, "engine-new", "mathcheck", "view.js")], capture_output=True, text=True)
print(r.stdout[-4000:], r.stderr[-1500:])
if r.returncode: bad.append("some generated answers fail their own check (see above)")
print("\n".join(bad) if bad else f"OK: {len(chs)} chapters, no problems")
sys.exit(bool(bad))
