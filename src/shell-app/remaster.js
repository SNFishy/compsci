// CompSci remaster chrome: left icon rail (desktop), theme toggle and avatar in the top bar, dark mode,
// and a shared line-icon set (window.ZI). The per-page [!site] header stays as the top bar; on desktop its
// section links move into the rail.
(function () {
  const S = (d, w = 22) => `<svg viewBox="0 0 24 24" width="${w}" height="${w}" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${d}</svg>`;
  const P = {
    home: '<path d="M3 10.5 12 3l9 7.5V20a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/>',
    book: '<path d="M2 4.5h6a4 4 0 0 1 4 4V21a3 3 0 0 0-3-3H2z"/><path d="M22 4.5h-6a4 4 0 0 0-4 4V21a3 3 0 0 1 3-3h7z"/>',
    target: '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.4"/>',
    mountain: '<path d="m3 20 6.5-11 4 6.5L16 12l5 8z"/><path d="m8 12 1.5-1.5L11 12"/>',
    exam: '<path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"/><path d="M14 3v6h6M8 14l2.5 2.5L16 11"/>',
    search: '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
    compass: '<circle cx="12" cy="12" r="9"/><path d="m15.5 8.5-2 5-5 2 2-5z"/>',
    chart: '<path d="M3 21h18"/><path d="M6 17v-5M11 17V8M16 17v-7M21 17V5" transform="translate(-1 0)"/>',
    settings: '<path d="M4 7h10M18 7h2M4 17h4M12 17h8"/><circle cx="16" cy="7" r="2"/><circle cx="10" cy="17" r="2"/>',
    moon: '<path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z"/>',
    sun: '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
    star: '<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>',
    cards: '<rect x="3" y="7" width="13" height="14" rx="2"/><path d="M8 7V5a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v11a2 2 0 0 1-2 2h-3"/>',
    flame: '<path d="M12 22c4 0 7-2.7 7-7 0-4-3-6.5-4-10-2 2-2.5 4-2.5 5.5C11 9 10 7.5 10 5.5 7 8 5 11 5 15c0 4.3 3 7 7 7z"/>',
    bolt: '<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
    clock: '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    sigma: '<path d="M18 5H6l6 7-6 7h12"/>',
    calc: '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8 7h8M8 12h.01M12 12h.01M16 12h.01M8 16h.01M12 16h.01M16 16h.01"/>',
    paper: '<path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"/><path d="M14 3v6h6M8 13h8M8 17h5"/>',
    bookmark: '<path d="M6 3h12v18l-6-4-6 4z"/>',
    calendar: '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
    award: '<circle cx="12" cy="9" r="6"/><path d="m8.5 14-1.5 7 5-3 5 3-1.5-7"/>',
    palette: '<path d="M12 3a9 9 0 1 0 0 18c1 0 1.5-.7 1.5-1.5 0-1.2-1-1.5-1-2.5 0-.8.7-1.5 1.5-1.5H16a5 5 0 0 0 5-5c0-4.2-4-7.5-9-7.5z"/><circle cx="7.5" cy="11" r="1"/><circle cx="10" cy="7" r="1"/><circle cx="15" cy="7.5" r="1"/>',
    triangle: '<path d="M12 3 2 20h20z"/>',
    dice: '<rect x="3" y="3" width="18" height="18" rx="3"/><circle cx="8" cy="8" r="1"/><circle cx="16" cy="16" r="1"/><circle cx="12" cy="12" r="1"/>',
    wave: '<path d="M2 12c2.5-6 5-6 7.5 0s5 6 7.5 0 3.5-4 5-2"/>',
    grad: '<path d="m2 9 10-5 10 5-10 5z"/><path d="M6 11v5c3 2.5 9 2.5 12 0v-5"/>',
    arrow: '<path d="M5 12h14M13 6l6 6-6 6"/>',
    prompt: '<path d="m5 6 6 6-6 6M13 19h7"/>',
    code: '<path d="m8 7-5 5 5 5M16 7l5 5-5 5M13.5 4l-3 16"/>',
    chip: '<rect x="6" y="6" width="12" height="12" rx="2"/><rect x="10" y="10" width="4" height="4"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/>',
    gate: '<path d="M7 5h5a7 7 0 0 1 0 14H7zM2 9h5M2 15h5M19 12h3"/>',
    bars: '<path d="M5 21v-6M10 21V9M15 21v-9M20 21V4"/>',
    tree: '<circle cx="12" cy="5" r="2.4"/><circle cx="6" cy="18" r="2.4"/><circle cx="18" cy="18" r="2.4"/><path d="M10.8 7.1 7.2 15.9M13.2 7.1l3.6 8.8"/>',
    play: '<path d="M7 4v16l13-8z" fill="currentColor" stroke="none"/>',
  };
  const ZI = (n, w) => S(P[n] || P.sigma, w);
  window.ZI = ZI;

  // ---------- code: highlighting, and `code` / ``` fences inside questions
  const he = s => String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const KW = /^(?:and|as|assert|break|class|continue|def|del|elif|else|except|finally|for|from|global|if|import|in|is|lambda|nonlocal|not|or|pass|raise|return|try|while|with|yield|async|await|match|case)$/, CT = /^(?:True|False|None|self)$/;
  const SQL = /^(?:select|from|where|and|or|not|insert|into|values|update|set|delete|create|table|primary|foreign|key|references|order|by|group|having|join|inner|left|on|as|asc|desc|int|integer|varchar|char|date|null|begin|commit|rollback|distinct|count|sum|avg|like|between|in)$/i;
  const TOK = /("""[\s\S]*?"""|'''[\s\S]*?'''|[fFrRbB]{0,2}"(?:\\.|[^"\\\n])*"|[fFrRbB]{0,2}'(?:\\.|[^'\\\n])*')|(#[^\n]*)|(\b(?:0x[\da-fA-F_]+|0b[01_]+|\d[\d_]*(?:\.\d+)?(?:e[+-]?\d+)?)\b)|([A-Za-z_]\w*)(?=(\s*\()?)/g;
  window.ocHi = (src, lang) => {
    if (!/^(python|py|sql)$/.test(lang || "")) return he(src);
    let out = "", last = 0, prev = "", m; TOK.lastIndex = 0;
    while ((m = TOK.exec(src))) {
      out += he(src.slice(last, m.index)); last = m.index + m[0].length;
      const w = m[0], sql = lang === "sql";
      const c = m[1] ? "s" : m[2] ? "c" : m[3] ? "n" : (sql ? SQL : KW).test(w) ? "k" : !sql && CT.test(w) ? "n" : !sql && (prev === "def" || prev === "class") ? "d" : m[5] && !sql ? "f" : "";
      if (!m[2]) prev = w; out += c ? `<span class="hl-${c}">${he(w)}</span>` : he(w);
    }
    return out + he(src.slice(last));
  };
  const LN = { python: "Python", py: "Python", sql: "SQL", text: "", asm: "Assembly" };
  window.ocCode = (src, lang) => { src = String(src).replace(/\n$/, ""); const n = LN[lang] || "";
    return `<div class="oc-code${n ? "" : " is-plain"}">${n ? `<div class="oc-code-h"><span>${n}</span><button type="button" class="oc-copy" style="background:none!important;border:0!important;box-shadow:none!important;color:#8fb5af!important" aria-label="Copy code">Copy</button></div>` : ""}<pre><code>${window.ocHi(src, lang)}</code></pre></div>`; };
  window.ocRich = (raw, fn) => {
    const keep = [], put = h => `\u0002${keep.push(h) - 1}\u0003`;
    let s = String(raw == null ? "" : raw).replace(/\n?```(\w*)\n([\s\S]*?)```\n?/g, (_, l, c) => put(window.ocCode(c, l || "text"))).replace(/`([^`\n]+)`/g, (_, c) => put(`<code>${he(c)}</code>`));
    return fn(s).replace(/\u0002(\d+)\u0003/g, (_, i) => keep[i]);
  };
  document.addEventListener("click", e => { const b = e.target.closest && e.target.closest(".oc-copy"); if (!b) return; e.preventDefault(); e.stopPropagation();
    const t = b.closest(".oc-code").querySelector("code").textContent, ok = () => { b.textContent = "Copied"; setTimeout(() => { b.textContent = "Copy"; }, 1400); };
    if (navigator.clipboard) navigator.clipboard.writeText(t).then(ok, () => {}); }, true);

  // ---------- theme
  const root = document.documentElement;
  const setTheme = t => { root.classList.toggle("z-dark", t === "dark"); try { localStorage.setItem("z-theme", t); } catch (e) {} paint(); };
  try { if (localStorage.getItem("compsci:z-theme") === "dark") root.classList.add("z-dark"); } catch (e) {}

  // ---------- rail
  const NAV = [["00 Home", "home", "Home"], ["Chapters", "book", "Learn"], ["Trainers", "target", "Practise"], ["Explore", "chip", "Labs"],
    ["Exam Prep", "exam", "Exams"], ["Look Up", "search", "Look Up"], ["Progress", "chart", "Progress"]];
  const SEC = { "Chapters": "Chapters", "Trainers": "Trainers", "Exams": "Exam Prep", "Look Up": "Look Up", "Labs": "Explore", "Progress": "Progress" };
  let rail;
  const build = () => {
    if (rail || !document.body) return;
    rail = document.createElement("nav"); rail.className = "z-rail"; rail.setAttribute("aria-label", "Sections");
    rail.innerHTML = `<a class="z-logo" href="#/00 Home" title="CompSci">${ZI("prompt", 26)}</a>` +
      NAV.map(([p, ic, l]) => `<a class="z-nav" data-p="${p}" href="#/${p}">${ZI(ic)}<span>${l}</span></a>`).join("") +
      `<i class="z-sp"></i><a class="z-nav" data-p="!settings" href="#!settings">${ZI("settings")}<span>Settings</span></a>`;
    document.body.prepend(rail);
    document.body.classList.add("z-shell");
  };
  const userName = () => { try { return (localStorage.getItem("z-name") || "").trim(); } catch (e) { return ""; } };
  window.ZName = userName;
  const askName = btn => {
    let pop = document.querySelector(".z-pop"); if (pop) { pop.remove(); return; }
    pop = document.createElement("div"); pop.className = "z-pop";
    pop.innerHTML = `<label>Your first name<input type="text" maxlength="30" placeholder="So Home can greet you" value="${userName().replace(/"/g, "&quot;")}"></label><div><button class="z-btn">Save</button><a class="z-link" href="#!settings">Settings and sync</a></div>`;
    document.body.append(pop);
    const r = btn.getBoundingClientRect(); pop.style.top = (r.bottom + 10) + "px"; pop.style.right = Math.max(12, innerWidth - r.right) + "px";
    const inp = pop.querySelector("input"); inp.focus();
    const save = () => { try { localStorage.setItem("z-name", inp.value.trim()); } catch (e) {} pop.remove(); paint(); if (window.OC && OC.rerender && /00 Home|^$/.test(decodeURIComponent(location.hash.slice(2)))) OC.rerender(); };
    pop.querySelector("button").onclick = save; inp.onkeydown = e => { if (e.key === "Enter") save(); if (e.key === "Escape") pop.remove(); };
    pop.querySelector("a").onclick = () => pop.remove();
    setTimeout(() => document.addEventListener("click", function off(e) { if (!pop.contains(e.target) && e.target !== btn && !btn.contains(e.target)) { pop.remove(); document.removeEventListener("click", off); } }), 0);
  };
  const paint = () => {
    build();
    const h = decodeURIComponent(location.hash || "");
    const site = document.querySelector('#oc-page .callout[data-callout="site"] .callout-content p');
    const act = site && site.querySelector("strong a") ? SEC[site.querySelector("strong a").textContent.trim()] : null;
    const cur = h === "#!settings" ? "!settings" : act || (/^#\/?(00 Home)?$/.test(h) || h === "#/00 Home" ? "00 Home" : null);
    if (rail) rail.querySelectorAll(".z-nav").forEach(a => a.classList.toggle("on", a.dataset.p === cur));
    const box = document.querySelector("#oc-page .oc-appbtns");
    if (box && !box.querySelector(".z-theme")) {
      const t = document.createElement("button"); t.className = "oc-iconbtn z-theme"; t.title = "Light or dark"; t.setAttribute("aria-label", "Switch light or dark");
      t.onclick = e => { e.preventDefault(); setTheme(root.classList.contains("z-dark") ? "light" : "dark"); };
      const av = document.createElement("button"); av.className = "z-avatar"; av.title = "Your name"; av.setAttribute("aria-label", "Your name");
      av.onclick = e => { e.preventDefault(); askName(av); };
      box.append(t, av);
    }
    document.querySelectorAll(".z-theme").forEach(t => t.innerHTML = ZI(root.classList.contains("z-dark") ? "sun" : "moon", 19));
    document.querySelectorAll(".z-avatar").forEach(a => a.textContent = (userName()[0] || "C").toUpperCase());
    const meta = document.querySelector('meta[name="theme-color"]'); if (meta) meta.content = root.classList.contains("z-dark") ? "#0a1514" : "#e8f3f1";
  };
  window.ZPaint = paint;
  addEventListener("hashchange", () => setTimeout(paint, 30));
  const start = () => {
    paint();
    const pg = document.getElementById("oc-page");
    if (pg) new MutationObserver(() => { clearTimeout(start.t); start.t = setTimeout(paint, 40); }).observe(pg, { childList: true });
    document.addEventListener("keydown", e => { if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") { e.preventDefault(); location.hash = "#/Search"; } });
  };
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start); else start();
})();
