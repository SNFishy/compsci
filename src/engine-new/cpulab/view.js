// CPU simulator (Little Man Computer style).  await dv.view("_Scripts/cpulab")
const CL_OP = { HLT: [0], ADD: [100, 1], SUB: [200, 1], STA: [300, 1], LDA: [500, 1], BRA: [600, 1], BRZ: [700, 1], BRP: [800, 1], INP: [901], OUT: [902], DAT: [null] };
const clAsm = src => {
  const L = [], lab = {}, err = [];
  src.split("\n").forEach((raw, ln) => { const s = raw.replace(/(\/\/|;|#).*$/, "").trim(); if (!s) return; const t = s.split(/\s+/); let l = null; if (!CL_OP[t[0].toUpperCase()]) { l = t.shift(); if (!t.length) return err.push([ln, `"${l}" has no instruction after it.`]); if (!/^[A-Za-z_]\w*$/.test(l)) return err.push([ln, `"${l}" is not a valid label.`]); if (lab[l.toLowerCase()] != null) return err.push([ln, `The label "${l}" is used twice.`]); }
    const op = t[0].toUpperCase(); if (!CL_OP[op]) return err.push([ln, `"${t[0]}" is not an instruction.`]); if (t.length > 2) return err.push([ln, `Too many parts after ${op}.`]); if (l) lab[l.toLowerCase()] = L.length; L.push({ op, arg: t[1], ln }); });
  if (L.length > 100) err.push([0, "The program needs more than 100 memory locations."]);
  const mem = Array(100).fill(0), map = {}, kind = {};
  L.forEach((x, i) => { if (i > 99) return; map[i] = x.ln; const [c, need] = CL_OP[x.op];
    if (x.op === "DAT") { const v = x.arg == null ? 0 : Number(x.arg); if (!Number.isInteger(v) || Math.abs(v) > 999) err.push([x.ln, "DAT needs a whole number from -999 to 999."]); mem[i] = v; kind[i] = "data"; return; }
    kind[i] = "code"; if (!need) { if (x.arg != null) err.push([x.ln, `${x.op} takes no address.`]); mem[i] = c; return; } if (x.arg == null) return err.push([x.ln, `${x.op} needs an address or label.`]); let a = /^\d+$/.test(x.arg) ? Number(x.arg) : lab[x.arg.toLowerCase()]; if (a == null) return err.push([x.ln, `There is no label called "${x.arg}".`]); if (a > 99) return err.push([x.ln, "Addresses go from 0 to 99."]); mem[i] = c + a; });
  if (!L.length) err.push([0, "Write at least one instruction."]);
  return { mem, map, kind, err, lab, len: L.length };
};
const clDis = v => { if (v === 0) return "HLT"; if (v === 901) return "INP"; if (v === 902) return "OUT"; const o = Object.entries(CL_OP).find(([k, x]) => x[1] && x[0] === Math.floor(v / 100) * 100); return o && v > 0 ? `${o[0]} ${v % 100}` : null; };
const clNew = (P, inp) => ({ mem: P.mem.slice(), PC: 0, ACC: 0, MAR: 0, MDR: 0, CIR: 0, ph: 0, out: [], inp: inp.slice(), halt: false, wait: false, n: 0, err: "" });
const p2 = n => String(n).padStart(2, "0"), p3 = n => n < 0 ? "-" + String(-n).padStart(3, "0") : String(n).padStart(3, "0");
// one stage of the fetch-decode-execute cycle; returns {note, hi: registers touched, m: memory location, bus}
const clStep = s => {
  if (s.halt) return { note: "The program has stopped. Press Reset to run it again.", hi: [] };
  if (s.ph === 0) { if (s.PC > 99) { s.halt = true; s.err = "The program counter ran past address 99."; return { note: s.err, hi: ["PC"] }; } s.MAR = s.PC; s.ph = 1; return { note: `Fetch: copy the program counter (${p2(s.PC)}) into the MAR.`, hi: ["PC", "MAR"], bus: "address" }; }
  if (s.ph === 1) { s.MDR = s.mem[s.MAR]; s.PC++; s.ph = 2; return { note: `Fetch: read address ${p2(s.MAR)} into the MDR, and add 1 to the program counter.`, hi: ["MAR", "MDR", "PC"], m: s.MAR, bus: "data" }; }
  if (s.ph === 2) { s.CIR = s.MDR; const d = clDis(s.CIR); if (!d) { s.halt = true; s.err = `${s.CIR} at address ${p2(s.PC - 1)} is not an instruction. Did the program run into its data? Add HLT.`; return { note: s.err, hi: ["CIR"] }; } s.ph = 3; return { note: `Decode: copy the MDR into the CIR. ${p3(s.CIR)} means ${d}.`, hi: ["MDR", "CIR"] }; }
  const v = s.CIR, op = clDis(v).split(" ")[0], a = v % 100, end = o => { s.ph = 0; s.n++; return o; }, set = x => { s.ACC = x; if (Math.abs(x) > 999) { s.halt = true; s.err = `Overflow: ${x} does not fit in the accumulator (-999 to 999).`; } };
  if (op === "HLT") { s.halt = true; return end({ note: `Execute: HLT stops the processor after ${s.n + 1} instructions.`, hi: ["CIR"] }); }
  if (op === "INP") { if (!s.inp.length) { s.wait = true; return { note: "Execute: INP is waiting. Type a number in the input box.", hi: ["ACC"] }; } s.wait = false; s.ACC = s.inp.shift(); return end({ note: `Execute: put the input ${s.ACC} in the accumulator.`, hi: ["ACC"] }); }
  if (op === "OUT") { s.out.push(s.ACC); return end({ note: `Execute: output the accumulator, ${s.ACC}.`, hi: ["ACC"] }); }
  if (op === "BRA") { s.PC = a; return end({ note: `Execute: branch always, so the program counter becomes ${p2(a)}.`, hi: ["PC"] }); }
  if (op === "BRZ" || op === "BRP") { const t = op === "BRZ" ? s.ACC === 0 : s.ACC >= 0, q = op === "BRZ" ? "0" : "0 or more"; if (t) s.PC = a; return end({ note: `Execute: is the accumulator (${s.ACC}) ${q}? ${t ? `Yes, so the program counter becomes ${p2(a)}.` : "No, so carry on to the next instruction."}`, hi: t ? ["ACC", "PC"] : ["ACC"] }); }
  s.MAR = a; if (op === "STA") { s.MDR = s.ACC; s.mem[a] = s.MDR; return end({ note: `Execute: store the accumulator (${s.ACC}) at address ${p2(a)}.`, hi: ["ACC", "MAR", "MDR"], m: a, w: true }); }
  s.MDR = s.mem[a]; const b = s.ACC; if (op === "LDA") set(s.MDR); if (op === "ADD") set(b + s.MDR); if (op === "SUB") set(b - s.MDR);
  return end({ note: s.err || (op === "LDA" ? `Execute: load ${s.MDR} from address ${p2(a)} into the accumulator.` : `Execute: the ALU works out ${b} ${op === "ADD" ? "+" : "−"} ${s.MDR} = ${s.ACC}.`), hi: ["MAR", "MDR", "ACC"], m: a, alu: op !== "LDA" });
};
const CL_EX = {
  "Add two numbers": ["        INP\n        STA first\n        INP\n        ADD first\n        OUT\n        HLT\nfirst   DAT", "7, 5", "first = int(input())\nsecond = int(input())\nprint(first + second)"],
  "Larger of two": ["        INP\n        STA a\n        INP\n        STA b\n        SUB a\n        BRP bigb     // b - a >= 0\n        LDA a\n        BRA show\nbigb    LDA b\nshow    OUT\n        HLT\na       DAT\nb       DAT", "12, 30", "a = int(input())\nb = int(input())\nif b - a >= 0:\n    print(b)\nelse:\n    print(a)"],
  "Count down": ["        INP\nloop    OUT\n        BRZ done\n        SUB one\n        BRA loop\ndone    HLT\none     DAT 1", "5", "n = int(input())\nprint(n)\nwhile n != 0:\n    n = n - 1\n    print(n)"],
  "Multiply": ["        INP\n        STA x\n        INP\n        STA count\nloop    LDA count\n        BRZ done\n        SUB one\n        STA count\n        LDA total\n        ADD x\n        STA total\n        BRA loop\ndone    LDA total\n        OUT\n        HLT\nx       DAT\ncount   DAT\ntotal   DAT 0\none     DAT 1", "6, 7", "x = int(input())\ncount = int(input())\ntotal = 0\nwhile count != 0:\n    count = count - 1\n    total = total + x\nprint(total)"],
  "Fibonacci": ["        INP\n        STA count\nloop    LDA count\n        BRZ done\n        SUB one\n        STA count\n        LDA a\n        OUT\n        ADD b\n        STA next\n        LDA b\n        STA a\n        LDA next\n        STA b\n        BRA loop\ndone    HLT\na       DAT 0\nb       DAT 1\nnext    DAT\ncount   DAT\none     DAT 1", "10", "count = int(input())\na, b = 0, 1\nwhile count != 0:\n    count = count - 1\n    print(a)\n    a, b = b, a + b"],
};
if (typeof module !== "undefined" && typeof dv === "undefined") module.exports = { clAsm, clNew, clStep, CL_EX };
if (typeof dv !== "undefined") {
  const KEY = "oc-cpulab", root = dv.container.createDiv({ cls: "lab cl" }), ES = s => String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  let sv = {}; try { sv = JSON.parse(localStorage.getItem(KEY) || "{}"); } catch (e) {}
  const S = Object.assign({ src: CL_EX["Add two numbers"][0], inp: "7, 5", ex: "Add two numbers", sp: 5 }, sv); let P = null, s = null, last = { hi: [], note: "" }, tm = null;
  const RG = [["PC", "Program counter", "address of the next instruction"], ["MAR", "Memory address register", "address being used"], ["MDR", "Memory data register", "value just read or written"], ["CIR", "Current instruction register", "instruction being run"], ["ACC", "Accumulator", "result of the ALU"]];
  root.innerHTML = `<div class="cl-grid">
    <div class="lab-panel cl-ed"><div class="lab-row"><h3>Program</h3><select class="cl-ex dropdown" aria-label="Example program">${Object.keys(CL_EX).map(k => `<option>${k}</option>`).join("")}<option value="">My own program</option></select></div>
      <div class="cl-src"><pre class="cl-ln" aria-hidden="true"></pre><textarea class="cl-ta" spellcheck="false" autocapitalize="off" autocomplete="off" wrap="off" aria-label="Assembly program"></textarea></div><div class="cl-err" role="alert"></div>
      <label class="lab-f">Inputs, in order<input type="text" class="cl-in" placeholder="7, 5"></label><button class="lab-b" data-a="asm">Assemble and reset</button>
      <details class="cl-py"><summary>The same program in Python</summary><div></div></details></div>
    <div class="cl-run"><div class="lab-panel"><div class="cl-ph">${["Fetch", "Fetch", "Decode", "Execute"].map((t, i) => `<span data-p="${i}">${["Fetch: address", "Fetch: read", "Decode", "Execute"][i]}</span>`).join("")}</div>
      <p class="cl-note" aria-live="polite"></p><div class="cl-regs">${RG.map(([k, n, d]) => `<div class="cl-r" data-r="${k}" title="${n}: ${d}"><span>${k}</span><b></b><small>${n}</small></div>`).join("")}<div class="cl-r cl-alu" data-r="ALU"><span>ALU</span><b>+ −</b><small>Arithmetic logic unit</small></div></div>
      <div class="lab-row"><button class="lab-b is-main" data-a="run">Run</button><button class="lab-b" data-a="step">Step</button><button class="lab-b" data-a="inst">Next instruction</button><button class="lab-b" data-a="reset">Reset</button><label class="lab-l">Speed <input type="range" class="cl-sp" min="1" max="10"></label></div>
      <div class="cl-ask" hidden><label>INP is waiting for a number<input type="text" inputmode="numeric" class="cl-askin"></label><button class="lab-b is-main" data-a="give">Enter</button></div>
      <h3>Output</h3><div class="cl-out"></div></div>
      <div class="lab-panel"><h3>Memory</h3><div class="cl-mem"></div><p class="lab-p">Each box is one address from 00 to 99. Teal is the next instruction, amber is being read, red is being written.</p></div></div></div>`;
  const q = x => root.querySelector(x), ta = q(".cl-ta"); q(".cl-mem").innerHTML = Array.from({ length: 100 }, (_, i) => `<div data-m="${i}"><small>${p2(i)}</small><b></b></div>`).join(""); const M = [...q(".cl-mem").children];
  const save = () => localStorage.setItem(KEY, JSON.stringify(S));
  const nums = t => t.split(/[\s,;]+/).filter(Boolean).map(Number);
  const gut = () => { const L = ta.value.split("\n"), rv = {}; if (P) for (const [a, l] of Object.entries(P.map)) rv[l] = a; const cur = s && P ? P.map[s.ph === 0 || s.halt ? s.PC : s.PC - 1] : -1; q(".cl-ln").innerHTML = L.map((_, i) => `<span class="${i === cur && s && !s.halt ? "on" : ""} ${P && P.err.some(e => e[0] === i) ? "bad" : ""}">${rv[i] != null ? p2(rv[i]) : "  "}\n</span>`).join(""); q(".cl-ln").scrollTop = ta.scrollTop; };
  const stop = () => { clearTimeout(tm); tm = null; q('[data-a="run"]').textContent = "Run"; };
  const show = () => { const ok = P && !P.err.length; root.querySelectorAll('[data-a="run"],[data-a="step"],[data-a="inst"],[data-a="reset"]').forEach(b => { b.disabled = !ok; });
    q(".cl-err").innerHTML = P.err.map(e => `<div>Line ${e[0] + 1}: ${ES(e[1])}</div>`).join(""); if (!ok) { q(".cl-note").textContent = "Fix the program, then press Assemble and reset."; gut(); return; }
    for (const [k] of RG) { const r = q(`[data-r="${k}"]`); r.querySelector("b").textContent = k === "PC" || k === "MAR" ? p2(s[k]) : p3(s[k]); r.classList.toggle("on", last.hi.includes(k)); } q(".cl-alu").classList.toggle("on", !!last.alu);
    root.querySelectorAll("[data-p]").forEach(e => e.classList.toggle("on", last.p === Number(e.dataset.p))); q(".cl-note").textContent = last.note;
    M.forEach((e, i) => { e.lastChild.textContent = p3(s.mem[i]); e.className = (P.kind[i] || "") + (last.m === i ? (last.w ? " w" : " r") : "") + (i === s.PC && !s.halt ? " pc" : ""); });
    q(".cl-out").innerHTML = s.out.length ? s.out.map(v => `<span>${v}</span>`).join("") : `<em>Nothing yet</em>`; q(".cl-ask").hidden = !s.wait; gut(); };
  const asm = () => { stop(); P = clAsm(ta.value); const v = nums(q(".cl-in").value); if (v.some(x => !Number.isInteger(x) || Math.abs(x) > 999)) P.err.push([0, "Inputs must be whole numbers from -999 to 999, separated by commas."]); s = clNew(P, P.err.length ? [] : v); last = { hi: [], note: `Assembled into ${P.len} memory locations. Press Step to begin the first fetch.` }; S.src = ta.value; S.inp = q(".cl-in").value; save(); show(); };
  const one = () => { const p = s.ph; last = clStep(s); last.p = p; if (s.wait && s.inp.length === 0) stop(); };
  const tick = () => { if (!root.isConnected) return; const k = S.sp >= 10 ? 40 : 1; for (let j = 0; j < k && !s.halt && !s.wait; j++) one(); show(); if (s.halt || s.wait) return stop(); if (s.n > 20000) { stop(); q(".cl-note").textContent = "Paused after 20,000 instructions. Is there an infinite loop?"; return; } tm = setTimeout(tick, [0, 1800, 1200, 800, 550, 380, 240, 140, 70, 25, 16][S.sp]); };
  root.addEventListener("click", e => { const b = e.target.closest("[data-a]"); if (!b) return; const a = b.dataset.a; if (a === "asm" || a === "reset") return asm();
    if (a === "run") { if (tm) return stop(); if (s.halt) asm(); if (P.err.length) return; b.textContent = "Pause"; return tick(); } if (a === "step") { stop(); one(); return show(); } if (a === "inst") { stop(); do one(); while (s.ph !== 0 && !s.halt && !s.wait); return show(); }
    if (a === "give") { const t = q(".cl-askin").value.trim(), v = Number(t); if (!t || !Number.isInteger(v) || Math.abs(v) > 999) { q(".cl-note").textContent = "Type a whole number from -999 to 999."; return; } s.inp.push(v); s.wait = false; q(".cl-askin").value = ""; one(); show(); } });
  q(".cl-askin").onkeydown = e => { if (e.key === "Enter") q('[data-a="give"]').click(); };
  const py = () => { const x = CL_EX[S.ex]; q(".cl-py").hidden = !x; if (x) q(".cl-py div").innerHTML = window.ocCode ? window.ocCode(x[2], "python") : ES(x[2]); };
  q(".cl-ex").onchange = e => { S.ex = e.target.value; const x = CL_EX[S.ex]; if (x) { ta.value = x[0]; q(".cl-in").value = x[1]; } py(); asm(); };
  ta.oninput = () => { stop(); if (S.ex) { S.ex = ""; q(".cl-ex").value = ""; py(); } P = clAsm(ta.value); S.src = ta.value; save(); q(".cl-err").innerHTML = ""; root.querySelectorAll('[data-a="run"],[data-a="step"],[data-a="inst"]').forEach(b => { b.disabled = true; }); q(".cl-note").textContent = "Program changed. Press Assemble and reset."; s = null; gut(); };
  ta.onscroll = () => { q(".cl-ln").scrollTop = ta.scrollTop; };
  q(".cl-sp").value = S.sp; q(".cl-sp").oninput = e => { S.sp = Number(e.target.value); save(); };
  ta.value = S.src; q(".cl-in").value = S.inp; q(".cl-ex").value = S.ex; py(); asm();
}
