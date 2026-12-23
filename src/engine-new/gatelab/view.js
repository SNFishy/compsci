// Logic gate builder.  await dv.view("_Scripts/gatelab")
const GL_G = { AND: [2, (a, b) => a & b], OR: [2, (a, b) => a | b], NOT: [1, a => 1 - a], XOR: [2, (a, b) => a ^ b], NAND: [2, (a, b) => 1 - (a & b)], NOR: [2, (a, b) => 1 - (a | b)], XNOR: [2, (a, b) => 1 - (a ^ b)], IN: [0], OUT: [1] };
const GL_W = 74, GL_H = 46;
// C = {n: [{id, t, x, y, v, l}], w: [{a, b, p}]}: wire from node a's output to input p of node b
const glEval = (C, prev) => {
  const v = {}; for (const n of C.n) v[n.id] = n.t === "IN" ? n.v || 0 : (prev && prev[n.id]) || 0;
  const src = {}; for (const w of C.w) src[w.b + "|" + w.p] = w.a;
  let k = 0, ch = true; const lim = C.n.length * 4 + 8;
  for (; k < lim && ch; k++) { ch = false; for (const n of C.n) { if (n.t === "IN") continue; const g = GL_G[n.t], ar = Array.from({ length: g[0] }, (_, p) => { const s = src[n.id + "|" + p]; return s == null ? 0 : v[s]; }); const o = n.t === "OUT" ? ar[0] : g[1](...ar); if (o !== v[n.id]) { v[n.id] = o; ch = true; } } }
  return { v, stable: !ch };
};
const glIO = C => ({ I: C.n.filter(n => n.t === "IN").sort((a, b) => a.l < b.l ? -1 : 1), O: C.n.filter(n => n.t === "OUT").sort((a, b) => a.y - b.y) });
const glLoop = C => { const st = {}, out = {}; for (const w of C.w) (out[w.a] = out[w.a] || []).push(w.b); const go = u => { st[u] = 1; for (const x of out[u] || []) { if (st[x] === 1 || (!st[x] && go(x))) return true; } st[u] = 2; return false; }; return C.n.some(n => !st[n.id] && go(n.id)); };
const glTable = C => { const { I, O } = glIO(C), rows = []; for (let m = 0; m < 1 << I.length; m++) { const D = { w: C.w, n: C.n.map(n => { const i = I.indexOf(n); return i < 0 ? n : { ...n, v: (m >> (I.length - 1 - i)) & 1 }; }) }; const r = glEval(D); rows.push([I.map((_, i) => (m >> (I.length - 1 - i)) & 1), O.map(o => r.v[o.id])]); } return { I, O, rows }; };
const glExpr = (C, id, d = 0) => { const n = C.n.find(x => x.id === id); if (!n) return "0"; if (n.t === "IN") return n.l; if (d > 14) return "…"; const a = p => { const w = C.w.find(w => w.b === id && w.p === p); return w ? glExpr(C, w.a, d + 1) : "0"; }; if (n.t === "OUT") return a(0); if (n.t === "NOT") return `NOT ${/ /.test(a(0)) ? `(${a(0)})` : a(0)}`; const br = s => / /.test(s) ? `(${s})` : s; return `${br(a(0))} ${n.t} ${br(a(1))}`; };
const glMk = (nodes, wires) => ({ n: nodes.map(([id, t, x, y, l]) => ({ id, t, x, y, v: 0, l: l || "" })), w: wires.map(([a, b, p]) => ({ a, b, p: p || 0 })) });
const GL_EX = {
  "Half adder": () => glMk([[1, "IN", 20, 60, "A"], [2, "IN", 20, 190, "B"], [3, "XOR", 220, 60], [4, "AND", 220, 180], [5, "OUT", 420, 60, "Sum"], [6, "OUT", 420, 180, "Carry"]], [[1, 3], [2, 3, 1], [1, 4], [2, 4, 1], [3, 5], [4, 6]]),
  "Full adder": () => glMk([[1, "IN", 20, 40, "A"], [2, "IN", 20, 130, "B"], [3, "IN", 20, 260, "Cin"], [4, "XOR", 160, 60], [5, "XOR", 330, 80], [6, "AND", 330, 180], [7, "AND", 330, 280], [8, "OR", 480, 230], [9, "OUT", 620, 80, "Sum"], [10, "OUT", 620, 230, "Cout"]], [[1, 4], [2, 4, 1], [4, 5], [3, 5, 1], [4, 6], [3, 6, 1], [1, 7], [2, 7, 1], [6, 8], [7, 8, 1], [5, 9], [8, 10]]),
  "2-to-1 multiplexer": () => glMk([[1, "IN", 20, 40, "A"], [2, "IN", 20, 150, "B"], [3, "IN", 20, 270, "S"], [4, "NOT", 150, 200], [5, "AND", 290, 60], [6, "AND", 290, 220], [7, "OR", 440, 140], [8, "OUT", 580, 140, "Q"]], [[1, 5], [4, 5, 1], [3, 4], [2, 6], [3, 6, 1], [5, 7], [6, 7, 1], [7, 8]]),
  "SR latch (NOR)": () => glMk([[1, "IN", 20, 60, "R"], [2, "IN", 20, 220, "S"], [3, "NOR", 230, 70], [4, "NOR", 230, 210], [5, "OUT", 450, 70, "Q"], [6, "OUT", 450, 210, "Q′"]], [[1, 3], [4, 3, 1], [3, 4], [2, 4, 1], [3, 5], [4, 6]]),
};
const GL_Q = [["AND from NANDs", "Build A AND B using only NAND gates.", 2, a => [a[0] & a[1]], ["NAND"]], ["OR from NANDs", "Build A OR B using only NAND gates.", 2, a => [a[0] | a[1]], ["NAND"]], ["NOT from a NOR", "Build NOT A using only NOR gates.", 1, a => [1 - a[0]], ["NOR"]],
  ["XOR without XOR", "Build A XOR B using only AND, OR and NOT.", 2, a => [a[0] ^ a[1]], ["AND", "OR", "NOT"]], ["De Morgan", "Build NOT (A OR B) without any OR, NOR, XOR or XNOR gate.", 2, a => [1 - (a[0] | a[1])], ["AND", "NOT", "NAND"]], ["Majority vote", "One output: 1 when at least two of A, B, C are 1.", 3, a => [a[0] + a[1] + a[2] >= 2 ? 1 : 0]],
  ["Half adder", "Two outputs, top one Sum and bottom one Carry.", 2, a => [a[0] ^ a[1], a[0] & a[1]]], ["Odd parity", "One output: 1 when an odd number of A, B, C are 1.", 3, a => [a[0] ^ a[1] ^ a[2]]], ["Multiplexer", "Inputs A, B, C. Output A when C is 0, and B when C is 1.", 3, a => [a[2] ? a[1] : a[0]]], ["Full adder", "Inputs A, B, C. Top output Sum, bottom output Carry.", 3, a => [a[0] ^ a[1] ^ a[2], a[0] + a[1] + a[2] >= 2 ? 1 : 0]]];
const glCheck = (C, q) => { const { I, O, rows } = glTable(C), want = Array.from({ length: q[2] }, (_, i) => "ABC"[i]); const outs = q[3](Array(q[2]).fill(0)).length;
  if (I.map(n => n.l).join() !== want.join()) return `Use exactly these inputs: ${want.join(", ")}.`; if (O.length !== outs) return `This build needs ${outs} output${outs > 1 ? "s" : ""}.`; if (glLoop(C)) return "This build should have no feedback loops.";
  if (q[4]) { const bad = C.n.find(n => !["IN", "OUT", ...q[4]].includes(n.t)); if (bad) return `Only ${q[4].join(", ")} gates are allowed here.`; }
  const r = rows.find(([a, o]) => q[3](a).some((v, i) => v !== o[i])); return r ? `Not yet. With ${want.map((l, i) => `${l} = ${r[0][i]}`).join(", ")} the output should be ${q[3](r[0]).join(" and ")}, but yours gives ${r[1].join(" and ")}.` : ""; };
if (typeof module !== "undefined" && typeof dv === "undefined") module.exports = { glTable, glExpr, glEval, glCheck, GL_EX, GL_Q, glMk, glLoop };
if (typeof dv !== "undefined") {
  const root = dv.container.createDiv({ cls: "lab gl" }), KEY = "oc-gatelab";
  let C = null, sel = null, val = {}, stable = true, uid = 100, quiz = null, hist = [];
  const doneQ = (() => { try { return JSON.parse(localStorage.getItem(KEY + "-done") || "{}"); } catch (e) { return {}; } })();
  try { C = JSON.parse(localStorage.getItem(KEY) || "null"); } catch (e) {} if (!C || !C.n) C = GL_EX["Half adder"](); uid = Math.max(100, ...C.n.map(n => n.id)) + 1;
  root.innerHTML = `
    <div class="lab-panel"><div class="gl-tray" aria-label="Add a part">${["IN", "OUT", "AND", "OR", "NOT", "XOR", "NAND", "NOR", "XNOR"].map(t => `<button data-t="${t}"><svg viewBox="-4 -4 ${GL_W + 8} ${GL_H + 8}" width="48" height="32">${"" + glShape(t)}</svg><span>${t === "IN" ? "Switch" : t === "OUT" ? "Lamp" : t}</span></button>`).join("")}</div>
      <div class="gl-wrap"><svg class="gl-svg" viewBox="0 0 720 360" role="application" aria-label="Circuit board"></svg></div>
      <p class="gl-msg" aria-live="polite"></p>
      <div class="lab-row"><button class="lab-b" data-a="undo">Undo</button><button class="lab-b" data-a="del">Delete selected</button><button class="lab-b" data-a="clear">Clear</button><label class="lab-l">Load <select class="gl-ex dropdown"><option value="">an example…</option>${Object.keys(GL_EX).map(k => `<option>${k}</option>`).join("")}</select></label></div></div>
    <div class="sl-two"><div class="lab-panel"><h3>Truth table</h3><div class="gl-tt"></div><h3>Expression</h3><div class="gl-exp"></div></div>
      <div class="lab-panel"><h3>Builds</h3><div class="lab-chips gl-qs"></div><div class="gl-q"></div></div></div>`;
  const q = s => root.querySelector(s), svg = q(".gl-svg"), msg = t => { q(".gl-msg").textContent = t; };
  const save = () => localStorage.setItem(KEY, JSON.stringify(C)), snap = () => { hist.push(JSON.stringify(C)); if (hist.length > 60) hist.shift(); };
  const outP = n => [n.x + GL_W + 10, n.y + GL_H / 2], inP = (n, p) => [n.x - 10, n.y + (GL_G[n.t][0] === 1 ? GL_H / 2 : p ? GL_H - 11 : 11)];
  const path = (a, b) => { const back = b[0] < a[0] + 10, d = back ? 60 : Math.max(24, (b[0] - a[0]) / 2); return `M${a[0]} ${a[1]}C${a[0] + d} ${a[1] + (back ? 50 : 0)} ${b[0] - d} ${b[1] + (back ? 50 : 0)} ${b[0]} ${b[1]}`; };
  const solve = keep => { const r = glEval(C, keep ? val : null); val = r.v; stable = r.stable; };
  const draw = () => {
    const by = Object.fromEntries(C.n.map(n => [n.id, n]));
    svg.innerHTML = C.w.map((w, i) => { const d = path(outP(by[w.a]), inP(by[w.b], w.p)); return `<g class="gl-w ${val[w.a] ? "on" : ""}" data-w="${i}"><path class="hit" d="${d}"/><path d="${d}"/></g>`; }).join("") +
      C.n.map(n => { const k = GL_G[n.t][0], o = val[n.id];
        return `<g class="gl-n ${sel && sel.id === n.id ? "sel" : ""} ${o ? "on" : ""} t-${n.t}" data-n="${n.id}" transform="translate(${n.x} ${n.y})" tabindex="0" role="button" aria-label="${n.t === "IN" ? `Switch ${n.l}, now ${o}` : n.t === "OUT" ? `Lamp ${n.l}, now ${o}` : n.t + " gate, output " + o}">` +
          Array.from({ length: k }, (_, p) => { const y = inP(n, p)[1] - n.y; return `<path class="lead" d="M-10 ${y}H8"/>`; }).join("") + (n.t !== "OUT" ? `<path class="lead" d="M${GL_W - 8} ${GL_H / 2}H${GL_W + 10}"/>` : "") + glShape(n.t) +
          `<text x="${GL_W / 2 - (["IN", "OUT"].includes(n.t) ? 0 : 3)}" y="${GL_H / 2 + 5}">${n.t === "IN" || n.t === "OUT" ? `${n.l} = ${o}` : n.t}</text>` +
          Array.from({ length: k }, (_, p) => `<g class="port ${sel && sel.id === n.id && sel.p === p ? "sel" : ""}" data-in="${p}"><circle class="hit" cx="-10" cy="${inP(n, p)[1] - n.y}" r="17"/><circle cx="-10" cy="${inP(n, p)[1] - n.y}" r="6"/></g>`).join("") + (n.t !== "OUT" ? `<g class="port ${sel && sel.id === n.id && sel.out ? "sel" : ""}" data-out="1"><circle class="hit" cx="${GL_W + 10}" cy="${GL_H / 2}" r="17"/><circle cx="${GL_W + 10}" cy="${GL_H / 2}" r="6"/></g>` : "") + `</g>`; }).join("");
    const { I, O } = glIO(C), loop = glLoop(C);
    if (loop) { q(".gl-tt").innerHTML = `<p class="lab-p">This circuit has a feedback loop, so its output depends on its past, not only on its inputs. Flip the switches and watch what it remembers.</p>`; q(".gl-exp").innerHTML = `<p class="lab-p">No fixed expression: this is sequential logic.</p>`; }
    else if (!I.length || !O.length) { q(".gl-tt").innerHTML = `<p class="lab-p">Add at least one switch and one lamp.</p>`; q(".gl-exp").innerHTML = ""; }
    else if (I.length > 5) q(".gl-tt").innerHTML = `<p class="lab-p">Truth tables are shown for up to 5 switches.</p>`;
    else { const T = glTable(C), cur = I.map(n => n.v || 0).join(""); q(".gl-tt").innerHTML = `<div class="gl-ts"><table><tr>${I.map(n => `<th>${n.l}</th>`).join("")}${O.map(n => `<th class="o">${n.l}</th>`).join("")}</tr>${T.rows.map(([a, o]) => `<tr class="${a.join("") === cur ? "cur" : ""}">${a.map(v => `<td>${v}</td>`).join("")}${o.map(v => `<td class="o v${v}">${v}</td>`).join("")}</tr>`).join("")}</table></div>`;
      q(".gl-exp").innerHTML = O.map(o => `<div class="gl-e"><b>${o.l}</b> = <code>${glExpr(C, o.id)}</code></div>`).join(""); }
    if (!stable) msg("This loop never settles: the output keeps flipping. In a real circuit it would oscillate."); save();
  };
  const label = t => { const used = new Set(C.n.map(n => n.l)); if (t === "IN") return [..."ABCDEFGH"].find(c => !used.has(c)); for (const c of ["Q", "R", "S", "T", "U", "V"]) if (!used.has(c)) return c; return "Q" + uid; };
  const upd = (m, keep) => { solve(keep); if (m != null) msg(m); draw(); };
  const add = t => { if (C.n.length >= 40) return msg("That's the limit of 40 parts."); if (t === "IN" && C.n.filter(n => n.t === "IN").length >= 8) return msg("Eight switches is the limit."); snap(); const x0 = t === "IN" ? 20 : t === "OUT" ? 610 : 240; let x = x0, y = 20, g = 0; while (C.n.some(n => Math.abs(n.x - x) < 90 && Math.abs(n.y - y) < 56) && g++ < 40) { y += 60; if (y > 300) { y = 20; x += t === "OUT" ? -100 : 100; } }
    const n = { id: uid++, t, x: Math.max(20, Math.min(620, x)), y, v: 0, l: t === "IN" || t === "OUT" ? label(t) : "" }; C.n.push(n); sel = { id: n.id }; upd(t === "IN" || t === "OUT" ? "Added. Tap a dot to start a wire." : `Added ${t}. Drag it into place, then wire its dots.`, true); };
  const connect = (a, b, p) => { snap(); C.w = C.w.filter(w => !(w.b === b && w.p === p)); C.w.push({ a, b, p }); sel = null; upd("Wired.", true); };
  const tapPort = (id, out, p) => { const n = C.n.find(x => x.id === id); if (sel && sel.out && !out) return connect(sel.id, id, p); if (sel && sel.p != null && out) return connect(id, sel.id, sel.p); sel = out ? { id, out: true } : { id, p }; draw(); msg(out ? `Now tap an input dot to join it to ${n.l || n.t}.` : "Now tap an output dot to feed this input."); };
  const flip = n => { n.v = n.v ? 0 : 1; upd(`${n.l} is now ${n.v}.`, true); };
  const del = () => { if (!sel) return msg("Tap a part first, then delete it. Tap a wire to remove just the wire."); snap(); C.n = C.n.filter(n => n.id !== sel.id); C.w = C.w.filter(w => w.a !== sel.id && w.b !== sel.id); sel = null; upd("Deleted.", true); };
  const pt = e => { const r = svg.getBoundingClientRect(); return [(e.clientX - r.left) * 720 / r.width, (e.clientY - r.top) * 360 / r.height]; };
  let drag = null;
  svg.addEventListener("pointerdown", e => { const P = e.target.closest(".port"), N = e.target.closest(".gl-n"), W = e.target.closest(".gl-w"); if (P) return tapPort(Number(N.dataset.n), !!P.dataset.out, P.dataset.in != null ? Number(P.dataset.in) : null);
    if (N) { const n = C.n.find(x => x.id === Number(N.dataset.n)), [x, y] = pt(e); drag = { n, dx: x - n.x, dy: y - n.y, x, y, mv: false, b: JSON.stringify(C) }; try { svg.setPointerCapture(e.pointerId); } catch (_) {} e.preventDefault(); return; }
    if (W) { snap(); C.w.splice(Number(W.dataset.w), 1); return upd("Wire removed.", true); } sel = null; draw(); });
  svg.addEventListener("pointermove", e => { if (!drag) return; const [x, y] = pt(e); if (!drag.mv && Math.hypot(x - drag.x, y - drag.y) < 6) return; if (!drag.mv) { drag.mv = true; hist.push(drag.b); } drag.n.x = Math.round(Math.max(14, Math.min(720 - GL_W - 14, x - drag.dx)) / 5) * 5; drag.n.y = Math.round(Math.max(4, Math.min(360 - GL_H - 4, y - drag.dy)) / 5) * 5; draw(); });
  const up = () => { if (!drag) return; const d = drag; drag = null; if (!d.mv) { sel = { id: d.n.id }; if (d.n.t === "IN") return flip(d.n); msg("Selected. Drag to move, or press Delete selected."); } draw(); }; svg.addEventListener("pointerup", up); svg.addEventListener("pointercancel", () => { drag = null; });
  svg.addEventListener("keydown", e => { const N = e.target.closest(".gl-n"); if (!N) return; const n = C.n.find(x => x.id === Number(N.dataset.n)), mv = { ArrowLeft: [-10, 0], ArrowRight: [10, 0], ArrowUp: [0, -10], ArrowDown: [0, 10] }[e.key]; const re = () => { const g = svg.querySelector(`[data-n="${n.id}"]`); if (g) g.focus(); };
    if (e.key === "Enter" || e.key === " ") { e.preventDefault(); if (n.t === "IN") flip(n); else { sel = { id: n.id }; draw(); } re(); } if (e.key === "Delete" || e.key === "Backspace") { e.preventDefault(); sel = { id: n.id }; del(); } if (mv) { e.preventDefault(); n.x = Math.max(14, Math.min(632, n.x + mv[0])); n.y = Math.max(4, Math.min(310, n.y + mv[1])); draw(); re(); } });
  const drawQ = () => { q(".gl-qs").innerHTML = GL_Q.map((x, i) => `<button data-q="${i}" class="${quiz === i ? "is-on" : ""}">${doneQ[i] ? "✓ " : ""}${x[0]}</button>`).join(""); const n = Object.keys(doneQ).length;
    q(".gl-q").innerHTML = quiz == null ? `<p class="lab-p">${n} of ${GL_Q.length} solved. Pick one to start with a clear board.</p>` : `<p class="gl-qt">${GL_Q[quiz][1]}</p><button class="lab-b is-main" data-a="check">Check my circuit</button><p class="gl-qr" aria-live="polite"></p>`; };
  root.addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return; const a = b.dataset.a;
    if (b.dataset.t) return add(b.dataset.t); if (a === "undo") { if (!hist.length) return msg("Nothing to undo."); C = JSON.parse(hist.pop()); sel = null; return upd("Undone.", true); } if (a === "del") return del(); if (a === "clear") { snap(); C = { n: [], w: [] }; sel = null; return upd("Cleared. Undo brings it back."); }
    if (b.dataset.q != null) { quiz = Number(b.dataset.q); snap(); const k = GL_Q[quiz], o = k[3](Array(k[2]).fill(0)).length; C = glMk([...Array.from({ length: k[2] }, (_, i) => [uid++, "IN", 20, 40 + i * 100, "ABC"[i]]), ...Array.from({ length: o }, (_, i) => [uid++, "OUT", 610, 60 + i * 140, o === 2 ? ["Sum", "Carry"][i] : "Q"])], []); sel = null; upd("Inputs and outputs are ready. Add gates and wire them."); return drawQ(); }
    if (a === "check") { const r = glCheck(C, GL_Q[quiz]), el = q(".gl-qr"); if (!r) { doneQ[quiz] = 1; localStorage.setItem(KEY + "-done", JSON.stringify(doneQ)); drawQ(); const x = q(".gl-qr"); x.className = "gl-qr ok"; x.textContent = `Correct, with ${C.n.filter(n => !["IN", "OUT"].includes(n.t)).length} gates. Every row of the truth table matches.`; } else { el.className = "gl-qr bad"; el.textContent = r; } } });
  q(".gl-ex").onchange = e => { if (!e.target.value) return; snap(); C = GL_EX[e.target.value](); uid = Math.max(uid, 100); sel = null; quiz = null; drawQ(); upd(`${e.target.value} loaded. Tap the switches.`); e.target.value = ""; };
  solve(); draw(); drawQ(); msg("Tap a switch to flip it. Tap an output dot, then an input dot, to add a wire.");
}
function glShape(t) {
  const W = 74, H = 46, b = `<circle class="sh" cx="${W - 9}" cy="${H / 2}" r="5"/>`, and = x => `<path class="sh" d="M8 2H${x - 23}A21 21 0 0 1 ${x - 23} ${H - 2}H8Z"/>`, or = x => `<path class="sh" d="M6 2H26Q${x - 14} 4 ${x} ${H / 2}Q${x - 14} ${H - 4} 26 ${H - 2}H6Q18 ${H / 2} 6 2Z"/>`;
  return { IN: `<rect class="sh" x="4" y="6" width="${W - 10}" height="${H - 12}" rx="17"/>`, OUT: `<rect class="sh" x="4" y="4" width="${W - 8}" height="${H - 8}" rx="10"/>`, AND: and(W - 4), NAND: and(W - 14) + b, OR: or(W - 4), NOR: or(W - 14) + b, XOR: or(W - 4) + `<path class="sh nf" d="M0 2Q12 ${H / 2} 0 ${H - 2}"/>`, XNOR: or(W - 14) + b + `<path class="sh nf" d="M0 2Q12 ${H / 2} 0 ${H - 2}"/>`, NOT: `<path class="sh" d="M8 2L${W - 14} ${H / 2}L8 ${H - 2}Z"/>` + b }[t];
}
