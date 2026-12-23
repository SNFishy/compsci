// Sorting visualiser.  await dv.view("_Scripts/sortlab")
// Every algorithm runs once and records a list of frames; the player only shows frames, so stepping back is exact.
const SL_CODE = {
  bubble: ["Bubble sort", `def bubble_sort(a):
    n = len(a)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swapped = True
        if not swapped:
            break`, "O(n)", "O(n²)", "O(n²)", "Stable", "O(1)"],
  insertion: ["Insertion sort", `def insertion_sort(a):
    for i in range(1, len(a)):
        item = a[i]
        j = i - 1
        while j >= 0 and a[j] > item:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = item`, "O(n)", "O(n²)", "O(n²)", "Stable", "O(1)"],
  selection: ["Selection sort", `def selection_sort(a):
    n = len(a)
    for i in range(n - 1):
        low = i
        for j in range(i + 1, n):
            if a[j] < a[low]:
                low = j
        a[i], a[low] = a[low], a[i]`, "O(n²)", "O(n²)", "O(n²)", "Not stable", "O(1)"],
  merge: ["Merge sort", `def merge_sort(a, lo, hi):
    if hi - lo < 2:
        return
    mid = (lo + hi) // 2
    merge_sort(a, lo, mid)
    merge_sort(a, mid, hi)
    left, right = a[lo:mid], a[mid:hi]
    i = j = 0
    for k in range(lo, hi):
        if j == len(right) or (i < len(left) and left[i] <= right[j]):
            a[k] = left[i]; i += 1
        else:
            a[k] = right[j]; j += 1`, "O(n log n)", "O(n log n)", "O(n log n)", "Stable", "O(n)"],
  quick: ["Quick sort", `def quick_sort(a, lo, hi):
    if lo >= hi:
        return
    pivot = a[hi]
    i = lo
    for j in range(lo, hi):
        if a[j] < pivot:
            a[i], a[j] = a[j], a[i]
            i += 1
    a[i], a[hi] = a[hi], a[i]
    quick_sort(a, lo, i - 1)
    quick_sort(a, i + 1, hi)`, "O(n log n)", "O(n log n)", "O(n²)", "Not stable", "O(log n) average"],
  heap: ["Heap sort", `def heap_sort(a):
    n = len(a)
    for i in range(n // 2 - 1, -1, -1):
        sift_down(a, i, n)
    for end in range(n - 1, 0, -1):
        a[0], a[end] = a[end], a[0]
        sift_down(a, 0, end)

def sift_down(a, i, n):
    while 2 * i + 1 < n:
        c = 2 * i + 1
        if c + 1 < n and a[c + 1] > a[c]:
            c += 1
        if a[i] >= a[c]:
            return
        a[i], a[c] = a[c], a[i]
        i = c`, "O(n log n)", "O(n log n)", "O(n log n)", "Not stable", "O(1)"],
};
const slRun = (alg, src) => {
  const a = src.slice(), n = a.length, F = []; let cmp = 0, wr = 0; const done = new Set();
  const f = (line, note, c = [], w = [], x = {}) => F.push({ a: a.slice(), line, note, c, w, d: [...done], cmp, wr, ...x });
  const swap = (i, j) => { [a[i], a[j]] = [a[j], a[i]]; if (i !== j) wr += 2; };
  f(1, `Start with ${n} items.`);
  if (alg === "bubble") {
    for (let i = 0; i < n - 1; i++) { let s = false;
      for (let j = 0; j < n - 1 - i; j++) { cmp++; f(6, `Compare ${a[j]} and ${a[j + 1]}.`, [j, j + 1]); if (a[j] > a[j + 1]) { swap(j, j + 1); s = true; f(7, `${a[j + 1]} is bigger than ${a[j]}, so they swap.`, [], [j, j + 1]); } }
      done.add(n - 1 - i);
      if (!s) { for (let k = 0; k < n; k++) done.add(k); f(10, `Pass ${i + 1} made no swaps, so the list is sorted. Stop early.`); break; }
      f(9, `End of pass ${i + 1}: ${a[n - 1 - i]} has bubbled to its final place.`); }
  } else if (alg === "insertion") {
    for (let i = 1; i < n; i++) { const it = a[i]; let j = i - 1; f(3, `Pick up ${it}. Everything to its left is already in order.`, [i]);
      while (j >= 0) { cmp++; f(5, `Is ${a[j]} bigger than ${it}? ${a[j] > it ? "Yes, shift it right." : "No, stop here."}`, [j]); if (a[j] <= it) break; a[j + 1] = a[j]; wr++; f(6, `Shift ${a[j]} one place right.`, [], [j + 1], { gap: j }); j--; }
      a[j + 1] = it; wr++; f(8, `Drop ${it} into position ${j + 1}.`, [], [j + 1]); }
  } else if (alg === "selection") {
    for (let i = 0; i < n - 1; i++) { let low = i; f(4, `Look for the smallest item from position ${i} onwards.`, [i]);
      for (let j = i + 1; j < n; j++) { cmp++; f(6, `Is ${a[j]} smaller than the best so far, ${a[low]}?`, [j, low]); if (a[j] < a[low]) { low = j; f(7, `Yes: ${a[j]} is the new smallest.`, [j]); } }
      swap(i, low); done.add(i); f(8, low === i ? `${a[i]} was already in place.` : `Swap ${a[i]} into position ${i}.`, [], [i, low]); }
  } else if (alg === "merge") {
    const go = (lo, hi) => { if (hi - lo < 2) return; const mid = (lo + hi) >> 1; f(4, `Split positions ${lo} to ${hi - 1} at ${mid}.`, [], [], { r: [lo, hi - 1] }); go(lo, mid); go(mid, hi);
      const L = a.slice(lo, mid), R = a.slice(mid, hi); let i = 0, j = 0; f(7, `Merge [${L.join(", ")}] with [${R.join(", ")}].`, [], [], { r: [lo, hi - 1] });
      for (let k = lo; k < hi; k++) { const both = i < L.length && j < R.length; if (both) cmp++; const left = j === R.length || (i < L.length && L[i] <= R[j]); const why = both ? `${L[i]} against ${R[j]}: ` : ""; const v = left ? L[i++] : R[j++]; a[k] = v; wr++; if (lo === 0 && hi === n) done.add(k); f(left ? 11 : 13, `${why}take ${v} from the ${left ? "left" : "right"} half.`, [], [k], { r: [lo, hi - 1] }); } };
    go(0, n);
  } else if (alg === "quick") {
    const go = (lo, hi) => { if (lo > hi) return; if (lo === hi) { done.add(lo); return; } const p = a[hi]; let i = lo; f(4, `Partition positions ${lo} to ${hi} around the pivot ${p}.`, [], [], { p: hi, r: [lo, hi] });
      for (let j = lo; j < hi; j++) { cmp++; f(7, `Is ${a[j]} less than the pivot ${p}?`, [j], [], { p: hi, r: [lo, hi] }); if (a[j] < p) { swap(i, j); f(8, i === j ? `Yes. ${a[i]} is already in the small part.` : `Yes: swap ${a[i]} into the small part.`, [], [i, j], { p: hi, r: [lo, hi] }); i++; } }
      swap(i, hi); done.add(i); f(10, `The pivot ${a[i]} goes to position ${i}, its final place.`, [], [i, hi], { r: [lo, hi] }); go(lo, i - 1); go(i + 1, hi); };
    go(0, n - 1);
  } else {
    const sift = (i, m) => { while (2 * i + 1 < m) { let c = 2 * i + 1; if (c + 1 < m) { cmp++; f(12, `Which child is bigger, ${a[c]} or ${a[c + 1]}?`, [c, c + 1], [], { p: i }); if (a[c + 1] > a[c]) c++; } cmp++; f(14, `Compare parent ${a[i]} with child ${a[c]}.`, [i, c]); if (a[i] >= a[c]) return; swap(i, c); f(16, `Swap: ${a[i]} moves up, ${a[c]} sifts down.`, [], [i, c]); i = c; } };
    for (let i = (n >> 1) - 1; i >= 0; i--) { f(4, `Build the heap: sift down from position ${i}.`, [i]); sift(i, n); }
    for (let e = n - 1; e > 0; e--) { swap(0, e); done.add(e); f(6, `${a[e]} is the largest left: move it to position ${e}.`, [], [0, e]); sift(0, e); }
  }
  for (let k = 0; k < n; k++) done.add(k); f(0, `Sorted. ${cmp} comparisons and ${wr} writes to the list.`);
  return F;
};
if (typeof module !== "undefined" && typeof dv === "undefined") module.exports = { slRun, SL_CODE };
if (typeof dv !== "undefined") {
  const $ = (t, c, h) => { const e = document.createElement(t); if (c) e.className = c; if (h != null) e.innerHTML = h; return e; };
  const root = dv.container.createDiv({ cls: "lab sl" });
  const S = Object.assign({ alg: "bubble", n: 12, kind: "random", sp: 5 }, (() => { try { return JSON.parse(localStorage.getItem("oc-sortlab") || "{}"); } catch (e) { return {}; } })());
  const keep = () => localStorage.setItem("oc-sortlab", JSON.stringify({ alg: S.alg, n: S.n, kind: S.kind, sp: S.sp }));
  let data = [], F = [], i = 0, tm = null;
  const make = () => { const r = m => Math.floor(Math.random() * m), n = S.n; let a = Array.from({ length: n }, () => 5 + r(95));
    if (S.kind === "nearly") { a.sort((x, y) => x - y); for (let k = 0; k < Math.max(1, n / 8); k++) { const p = r(n - 1);[a[p], a[p + 1]] = [a[p + 1], a[p]]; } }
    if (S.kind === "reversed") a.sort((x, y) => y - x); if (S.kind === "sorted") a.sort((x, y) => x - y); if (S.kind === "few") { const v = [20, 45, 70, 95]; a = a.map(() => v[r(4)]); } return a; };
  root.innerHTML = `
    <div class="lab-tabs" role="tablist" aria-label="Algorithm">${Object.entries(SL_CODE).map(([k, v]) => `<button data-alg="${k}">${v[0].replace(" sort", "")}</button>`).join("")}</div>
    <div class="lab-panel sl-stage"><div class="sl-bars" role="img" aria-label="The list as bars"></div><p class="sl-note" aria-live="polite"></p>
      <input type="range" class="sl-scrub" min="0" value="0" aria-label="Position in the run">
      <div class="lab-row sl-ctl"><button class="lab-b" data-a="first" aria-label="Back to the start">⏮</button><button class="lab-b" data-a="prev" aria-label="Step back">◀</button><button class="lab-b is-main" data-a="play">Play</button><button class="lab-b" data-a="next" aria-label="Step forward">▶</button><button class="lab-b" data-a="last" aria-label="Jump to the end">⏭</button>
        <label class="lab-l">Speed <input type="range" class="sl-sp" min="1" max="10"></label><span class="sl-st"></span></div></div>
    <div class="sl-two"><div class="lab-panel"><h3 class="sl-name"></h3><div class="sl-facts"></div><div class="sl-code"></div></div>
      <div class="lab-panel"><h3>Data</h3><div class="lab-row"><label class="lab-l">Size <input type="range" class="sl-n" min="4" max="40"><b class="sl-nv"></b></label></div>
        <div class="lab-chips sl-kind">${[["random", "Random"], ["nearly", "Nearly sorted"], ["reversed", "Reversed"], ["sorted", "Sorted"], ["few", "Few values"]].map(([k, t]) => `<button data-k="${k}">${t}</button>`).join("")}</div>
        <button class="lab-b sl-new">New data</button>
        <label class="lab-f">Or type your own numbers<input type="text" class="sl-own" placeholder="7, 3, 9, 1, 4" inputmode="text"></label><p class="sl-err" role="alert"></p>
        <h3>Race</h3><p class="lab-p">Run all six on this exact data and count the work.</p><button class="lab-b sl-race">Race all six</button><div class="sl-res"></div></div></div>`;
  const q = s => root.querySelector(s), bars = q(".sl-bars");
  const stop = () => { clearTimeout(tm); tm = null; q('[data-a="play"]').textContent = "Play"; };
  const show = () => {
    const x = F[i], max = Math.max(...data, 1), min = Math.min(0, ...data), C = new Set(x.c), W = new Set(x.w), D = new Set(x.d), n = x.a.length;
    if (bars.children.length !== n) bars.innerHTML = x.a.map(() => `<div class="sl-b"><i></i><span></span></div>`).join("");
    bars.classList.toggle("is-many", n > 22);
    x.a.forEach((v, k) => { const b = bars.children[k]; b.className = "sl-b" + (W.has(k) ? " w" : C.has(k) ? " c" : x.p === k ? " p" : D.has(k) ? " d" : "") + (x.r && (k < x.r[0] || k > x.r[1]) ? " dim" : ""); b.firstChild.style.height = Math.max(3, 100 * (v - min) / (max - min || 1)) + "%"; b.lastChild.textContent = v; });
    q(".sl-note").textContent = x.note; q(".sl-scrub").max = F.length - 1; q(".sl-scrub").value = i;
    q(".sl-st").innerHTML = `Step <b>${i}</b>/${F.length - 1} · <b>${x.cmp}</b> comparisons · <b>${x.wr}</b> writes`;
    const L = root.querySelectorAll(".sl-code .ln"); L.forEach((e, k) => e.classList.toggle("on", k + 1 === x.line));
  };
  const load = () => { stop(); F = slRun(S.alg, data); i = 0; const c = SL_CODE[S.alg];
    root.querySelectorAll("[data-alg]").forEach(b => { b.classList.toggle("is-on", b.dataset.alg === S.alg); b.setAttribute("aria-pressed", b.dataset.alg === S.alg); }); root.querySelectorAll("[data-k]").forEach(b => b.classList.toggle("is-on", b.dataset.k === S.kind));
    q(".sl-name").textContent = c[0]; q(".sl-facts").innerHTML = [["Best", c[2]], ["Average", c[3]], ["Worst", c[4]], ["Space", c[6]], ["", c[5]]].map(([a, b]) => `<span>${a ? a + " " : ""}<b>${b}</b></span>`).join("");
    q(".sl-code").innerHTML = `<div class="oc-code"><pre><code>${c[1].split("\n").map(l => `<span class="ln">${window.ocHi ? window.ocHi(l, "python") : l}\n</span>`).join("")}</code></pre></div>`;
    q(".sl-n").value = S.n; q(".sl-nv").textContent = data.length; q(".sl-sp").value = S.sp; q(".sl-res").innerHTML = ""; show(); };
  const step = d => { i = Math.max(0, Math.min(F.length - 1, i + d)); show(); };
  const tick = () => { if (!root.isConnected) return; if (i >= F.length - 1) return stop(); step(S.sp >= 9 ? S.sp - 7 : 1); tm = setTimeout(tick, [0, 1400, 900, 600, 400, 260, 170, 110, 60, 30, 16][S.sp]); };
  const play = () => { if (tm) return stop(); if (i >= F.length - 1) i = 0; q('[data-a="play"]').textContent = "Pause"; tm = setTimeout(tick, 10); };
  root.addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return;
    if (b.dataset.alg) { S.alg = b.dataset.alg; keep(); load(); } else if (b.dataset.k) { S.kind = b.dataset.k; keep(); data = make(); q(".sl-own").value = ""; load(); }
    else if (b.dataset.a === "play") play(); else if (b.dataset.a) { stop(); if (b.dataset.a === "first") i = 0; if (b.dataset.a === "last") i = F.length - 1; step(b.dataset.a === "prev" ? -1 : b.dataset.a === "next" ? 1 : 0); }
    else if (b.classList.contains("sl-new")) { data = make(); q(".sl-own").value = ""; load(); }
    else if (b.classList.contains("sl-race")) { const R = Object.keys(SL_CODE).map(k => { const L = slRun(k, data).pop(); return [SL_CODE[k][0], L.cmp, L.wr]; }), m = Math.max(...R.map(r => r[1] + r[2]), 1); R.sort((x, y) => x[1] + x[2] - y[1] - y[2]);
      q(".sl-res").innerHTML = R.map(r => `<div class="sl-rr"><span>${r[0]}</span><i style="width:${Math.max(2, 100 * (r[1] + r[2]) / m)}%"></i><small>${r[1]} comparisons, ${r[2]} writes</small></div>`).join("") + `<p class="lab-p">Counts for this list of ${data.length}. Try size 40, then switch between random and nearly sorted.</p>`; } });
  q(".sl-scrub").oninput = e => { stop(); i = Number(e.target.value); show(); };
  q(".sl-sp").oninput = e => { S.sp = Number(e.target.value); keep(); };
  q(".sl-n").oninput = e => { S.n = Number(e.target.value); keep(); data = make(); q(".sl-own").value = ""; load(); };
  q(".sl-own").onchange = e => { const t = e.target.value.trim(); if (!t) return; const v = t.split(/[\s,;]+/).filter(Boolean).map(Number); const bad = v.some(x => !Number.isFinite(x)) ? "Use numbers separated by commas." : v.length < 2 || v.length > 40 ? "Give between 2 and 40 numbers." : ""; q(".sl-err").textContent = bad; if (!bad) { data = v; load(); } };
  root.tabIndex = 0; root.addEventListener("keydown", e => { if (/INPUT|TEXTAREA/.test(e.target.tagName)) return; if (e.key === "ArrowRight") { e.preventDefault(); stop(); step(1); } if (e.key === "ArrowLeft") { e.preventDefault(); stop(); step(-1); } });
  data = make(); load();
}
