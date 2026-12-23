"""Reference pages: All Definitions, All Equations (formulae), Proof Index, the Formula Book and the Statistical Tables;
plus _Data/explore.json (chapter mind maps built from the Simple Notes)."""
import re
import texfix
from pagekit import fm, site, dv, back, subnav, lede, about, pagefoot, join, cards
from hubs import SUB


def _ref(title, kind, folder_lede):
    return join(fm(["oc-wide", "oc-site"], [f"oc/{kind.lower()}"]), site("Chapters"),
                back([["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [None, title]]), subnav(SUB["Chapters"], kind if kind != "Equations" else "Formulae"),
                f"# {title}", lede(folder_lede), dv("reference", {"kind": kind}), pagefoot([("Chapters", "← Back to Chapters"), ("00 Home", "⌂ Home")]))


def _sheet(title, lede_txt, body, label, about_txt):
    return join(fm(["oc-wide", "oc-site", "oc-datasheet"], ["oc/datasheet"]), site("Look Up"),
                back([["00 Home", "⌂ Home"], ["Look Up", "Look Up"], [None, title]]), subnav(SUB["Look Up"], label),
                f"# {title}", lede(lede_txt), about(about_txt), body, pagefoot([("Look Up", "← Back to Look Up"), ("00 Home", "⌂ Home")]))


def _tab(groups):
    out = []
    for g, rows in groups:
        out.append(f"## {g}\n| Result | Formula | Chapter |\n|---|---|---|\n" + "\n".join(f"| {n} | ${f.replace(chr(92) + '|', chr(92) + 'Vert ').replace('|', chr(92) + 'vert ')}$ | [[{c:02d} Equations\\|{c}]] |" for n, f, c in rows))
    return "\n\n".join(out)


LEVELS = [("A-level", 1, 18), ("University Year 1", 19, 28), ("University Year 2", 29, 38), ("University Year 3", 39, 46)]


def formula_book(CHS):
    return [(name, [(e["name"].replace("|", "or"), e["latex"].replace("\n", " "), n) for n in range(a, b + 1) if n in CHS for e in CHS[n]["eqns"] if e["latex"]]) for name, a, b in LEVELS]


def tables_page():
    T = lambda head, rows: "| " + " | ".join(head) + " |\n|" + "---|" * len(head) + "\n" + "\n".join("| " + " | ".join(map(str, r)) + " |" for r in rows)
    p2 = T(["Power", "Value", "Power", "Value"], [(f"$2^{{{k}}}$", f"{2**k:,}", f"$2^{{{k+16}}}$", f"{2**(k+16):,}") for k in range(17)])
    hx = T(["Denary", "Binary", "Hex", "Denary", "Binary", "Hex"], [(i, f"`{i:04b}`", f"`{i:X}`", i + 8, f"`{i+8:04b}`", f"`{i+8:X}`") for i in range(8)])
    asc = T(["Characters", "Denary", "Hex"], [("space", 32, "`20`"), ("`0` to `9`", "48 to 57", "`30` to `39`"), ("`A` to `Z`", "65 to 90", "`41` to `5A`"), ("`a` to `z`", "97 to 122", "`61` to `7A`")])
    unit = T(["Decimal unit", "Bytes", "Binary unit", "Bytes"], [("1 kB", "1,000", "1 KiB", "1,024"), ("1 MB", "1,000,000", "1 MiB", "1,048,576"), ("1 GB", "1,000,000,000", "1 GiB", "1,073,741,824"), ("1 TB", "1,000,000,000,000", "1 TiB", "1,099,511,627,776")])
    sort = T(["Sort", "Best", "Average", "Worst", "Extra space", "Stable"], [("Bubble (with early stop)", "$O(n)$", "$O(n^2)$", "$O(n^2)$", "$O(1)$", "Yes"), ("Insertion", "$O(n)$", "$O(n^2)$", "$O(n^2)$", "$O(1)$", "Yes"), ("Selection", "$O(n^2)$", "$O(n^2)$", "$O(n^2)$", "$O(1)$", "No (swapping version)"),
             ("Merge", "$O(n\\log n)$", "$O(n\\log n)$", "$O(n\\log n)$", "$O(n)$", "Yes"), ("Quick", "$O(n\\log n)$", "$O(n\\log n)$", "$O(n^2)$", "$O(\\log n)$ on average", "No"), ("Heap", "$O(n\\log n)$", "$O(n\\log n)$", "$O(n\\log n)$", "$O(1)$", "No")])
    ds = T(["Structure", "Look-up", "Insert", "Delete", "Note"], [("Array, by index", "$O(1)$", "$O(n)$", "$O(n)$", "Insert and delete shift items"), ("Linked list, node known", "$O(n)$ to find", "$O(1)$", "$O(1)$", "Doubly linked for delete"), ("Hash table", "$O(1)$ average", "$O(1)$ average", "$O(1)$ average", "$O(n)$ worst case"),
           ("Balanced search tree", "$O(\\log n)$", "$O(\\log n)$", "$O(\\log n)$", "Keeps order"), ("Binary heap", "min in $O(1)$", "$O(\\log n)$", "min in $O(\\log n)$", "Priority queue")])
    port = T(["Port", "Service", "Transport"], [(20, "FTP data", "TCP"), (21, "FTP control", "TCP"), (22, "SSH, SFTP", "TCP"), (25, "SMTP", "TCP"), (53, "DNS", "UDP and TCP"), (80, "HTTP", "TCP"), (110, "POP3", "TCP"), (143, "IMAP", "TCP"), (443, "HTTPS", "TCP (HTTP/3 uses UDP)")])
    lmc = T(["Instruction", "Code", "What it does"], [("`HLT`", "000", "Stop"), ("`ADD x`", "1xx", "ACC = ACC + memory[x]"), ("`SUB x`", "2xx", "ACC = ACC − memory[x]"), ("`STA x`", "3xx", "memory[x] = ACC"), ("`LDA x`", "5xx", "ACC = memory[x]"), ("`BRA x`", "6xx", "Go to x"), ("`BRZ x`", "7xx", "Go to x if ACC is 0"), ("`BRP x`", "8xx", "Go to x if ACC is 0 or more"), ("`INP`", "901", "ACC = input"), ("`OUT`", "902", "Output ACC"), ("`DAT n`", "n", "Reserve a location holding n")])
    gate = T(["A", "B", "AND", "OR", "XOR", "NAND", "NOR", "XNOR"], [(a, b, a & b, a | b, a ^ b, 1 - (a & b), 1 - (a | b), 1 - (a ^ b)) for a in (0, 1) for b in (0, 1)])
    body = "\n\n".join(f"## {t}\n{x}" for t, x in [("Powers of two", p2), ("Binary and hexadecimal", hx), ("ASCII", asc), ("Units of storage", unit), ("Sorting algorithms", sort), ("Data structures", ds), ("Logic gates", gate), ("Assembly instructions (LMC style)", lmc), ("Common ports", port)])
    return _sheet("Reference Tables", "Numbers and tables you keep needing: powers of two, hex, ASCII, Big-O, gates, ports and the assembly instruction set.", body, "Tables",
                  "Use these while you practise, but learn the powers of two up to 2 to the 10, the hex digits and the sorting costs: exams expect them from memory.")


def pages(CHS, S):
    out = {}
    out["02 Definitions/All Definitions.md"] = _ref("All Definitions", "Definitions", "One chapter of definitions at a time. Pick a chapter chip, or search every chapter at once.")
    out["03 Equations/All Equations.md"] = _ref("All Equations", "Equations", "Every formula in the course with what each symbol means and when to use it. Pick a chapter or search them all.")
    rows = []
    for n, C in sorted(CHS.items()):
        if C["derivs"]:
            rows.append(f"## Chapter {n} · {C['title']}\n" + "\n".join(f"- [[{n:02d} Derivations#{d['name']}|{d['name']}]] → {d['goal']}" for d in C["derivs"]))
    out["04 Derivations/Proof Index.md"] = join(fm(["oc-wide", "oc-site"], ["oc/derivations"]), site("Chapters"), back([["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [None, "Proof Index"]]),
                                                subnav(SUB["Chapters"], "Proofs"), "# Proof Index", lede(f"All {S['derivs']} proofs and derivations, chapter by chapter. Practise them in [[Build the Proof]]."),
                                                "\n\n".join(rows), pagefoot([("Chapters", "← Back to Chapters"), ("00 Home", "⌂ Home")]))
    out["05 Formulae/Formula Book.md"] = _sheet("Formula Book", "Every formula, law and complexity result in the course, with the chapter that teaches it.",
                                                _tab(formula_book(CHS)), "Formula Book", "A-level Computer Science gives you no formula booklet, so treat the A-level part as a list to learn. The chapter link opens the meaning of each symbol.")
    out["05 Formulae/Reference Tables.md"] = tables_page()
    return out


def explore_json(CHS):
    mind = {}
    strip = lambda s: re.sub(r"\[\[[^|\]]*\|([^\]]+)\]\]", r"\1", s).replace("[[", "").replace("]]", "").replace("**", "").replace("`", "")
    for n, C in sorted(CHS.items()):
        br, links = [], []
        for h, body in re.findall(r"^## (.+?)\n(.*?)(?=^## |\Z)", C["simple"], flags=re.S | re.M):
            if re.match(r"Common mistakes", h):
                continue
            if re.match(r"Links to related", h):
                for m in re.finditer(r"^- \[\[(\d+) Simple Notes\|[^·]*· ([^\]]+)\]\]:\s*(.+)$", body, flags=re.M):
                    links.append({"n": int(m.group(1)), "t": m.group(2).strip(), "why": m.group(3).strip()})
                continue
            pts = [strip(re.sub(r"^- ", "", x)).strip() for x in body.split("\n") if x.startswith("- ")]
            leaves = [m.group(1) for m in re.finditer(r"\[\[[^|\]]*\|([^\]]+)\]\]", body)][:3] or [texfix.trunc(p, 30) for p in pts[:2]]
            t = re.sub(r"\s*\(\d+\.\d+\)\s*$", "", h)
            br.append({"t": t, "h": h, "leaves": leaves, "pts": pts})
        mind[str(n)] = {"title": C["title"], "page": f"{n:02d} Simple Notes", "branches": br, "links": links}
    return {"mind": mind, "motd": [], "timeline": []}
