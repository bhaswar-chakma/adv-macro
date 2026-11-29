// Lab pages: one screen at a time, Continue unlocks after the task is done.
// Usage in a page's first {ojs} cell:
//   import {initLab, choice, numberBox, unlock, labFrame} from "<relative path>/lab.js"
// Screens are Quarto divs:  ::: {.screen lesson="1" ltitle="…" gate="g1"}
//   - `gate` (optional): Continue stays locked until unlock("g1") is called.
//   - a `.after` div inside a screen stays hidden until its gate is unlocked.
import {parseAnswer} from "./answer-box.js";

const KEY = "lab:" + location.pathname;
const store = {
  get() { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { return {}; } },
  set(v) { try { localStorage.setItem(KEY, JSON.stringify(v)); } catch (e) { /* storage blocked */ } }
};

function el(tag, cls, html) {
  const e = document.createElement(tag);
  if (cls) e.className = cls;
  if (html !== undefined) e.innerHTML = html;
  return e;
}

export function unlock(id) {
  document.dispatchEvent(new CustomEvent("lab-unlock", {detail: id}));
}

// ---------------------------------------------------------------- stepper
export function initLab(root) {
  if (!root || root.dataset.ready) return el("span");
  root.dataset.ready = "1";
  const screens = [...root.querySelectorAll(".screen")];
  const saved = store.get();
  const unlocked = new Set(saved.unlocked || []);
  let i = Math.max(0, Math.min(Number(saved.i) || 0, screens.length - 1));

  const lessons = [];
  screens.forEach((s, k) => {
    const L = s.dataset.lesson;
    let l = lessons.find((x) => x.id === L);
    if (!l) lessons.push(l = {id: L, title: s.dataset.ltitle || "Lesson " + L, first: k, screens: []});
    l.screens.push(k);
  });

  const head = el("div", "lab-head");
  const tabs = el("div", "lab-tabs");
  const bar = el("div", "lab-bar");
  const row = el("div", "lab-row");
  const focus = el("button", "lab-focus");
  // Focus mode: hide the site's left sidebar (remembered for all lab pages).
  const setFocus = (on) => {
    document.body.classList.toggle("lab-focus-on", on);
    focus.innerHTML = on ? "☰<span class=\"lbl\"> Show menu</span>" : "⤢<span class=\"lbl\"> Hide menu</span>";
    focus.title = on ? "Show the site menu again" : "Hide the site menu to see the lesson more clearly";
    try { localStorage.setItem("lab:focus", on ? "1" : "0"); } catch (e) { /* storage blocked */ }
  };
  let focusOn = false;
  try { focusOn = localStorage.getItem("lab:focus") === "1"; } catch (e) { /* storage blocked */ }
  setFocus(focusOn);
  focus.onclick = () => setFocus(!document.body.classList.contains("lab-focus-on"));
  // Full screen: only the lesson (#lab) fills the screen. Where the browser
  // has no element full screen or refuses it (iPhone Safari), the lesson
  // fills the browser window instead (class lab-overlay).
  const full = el("button", "lab-full");
  const canFull = !!(root.requestFullscreen || root.webkitRequestFullscreen) &&
    (document.fullscreenEnabled || document.webkitFullscreenEnabled);
  const fsEl = () => document.fullscreenElement || document.webkitFullscreenElement;
  const isFull = () => fsEl() === root || root.classList.contains("lab-overlay");
  const showFull = () => {
    const on = isFull();
    full.innerHTML = on ? "✕<span class=\"lbl\"> Exit full screen</span>" : "⛶<span class=\"lbl\"> Full screen</span>";
    full.title = on ? "Back to the page (or press Esc)" : "Show only the lesson, full screen";
    document.documentElement.classList.toggle("lab-locked", root.classList.contains("lab-overlay"));
  };
  const overlay = (on) => { root.classList.toggle("lab-overlay", on); showFull(); };
  full.onclick = () => {
    if (fsEl() === root) return (document.exitFullscreen || document.webkitExitFullscreen).call(document);
    if (root.classList.contains("lab-overlay")) return overlay(false);
    if (!canFull) return overlay(true);
    try {
      const p = (root.requestFullscreen || root.webkitRequestFullscreen).call(root);
      if (p && p.catch) p.catch(() => overlay(true));
    } catch (e) { overlay(true); }
  };
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && root.classList.contains("lab-overlay")) overlay(false);
  });
  document.addEventListener("fullscreenchange", showFull);
  document.addEventListener("webkitfullscreenchange", showFull);
  showFull();
  row.append(tabs, focus, full);
  head.append(row, bar);
  root.prepend(head);
  const nav = el("div", "lab-nav");
  const back = el("button", "lab-back", "← Back");
  const next = el("button", "lab-next", "Continue");
  const note = el("span", "lab-note");
  nav.append(back, note, next);
  root.append(nav);

  const lessonOf = (k) => lessons.find((l) => l.screens.includes(k));
  const open = (k) => !screens[k].dataset.gate || unlocked.has(screens[k].dataset.gate);

  // Quarto draws Mermaid diagrams at window load; a hidden (display: none)
  // screen has no layout, so Mermaid would fail there. Until every diagram is
  // drawn, screens holding one stay laid out but off-stage (invisible).
  const mermaidPending = (s) => !!s.querySelector("pre.mermaid-js");
  if (screens.some(mermaidPending)) {
    let tries = 0;
    const wait = setInterval(() => {
      if (!screens.some(mermaidPending) || ++tries > 100) { clearInterval(wait); render(false); }
    }, 300);
  }

  function render(scroll) {
    const L = lessonOf(i);
    screens.forEach((s, k) => {
      const show = k === i;
      if (show && (s.hidden !== false || s.classList.contains("lab-offstage"))) { s.classList.remove("enter"); void s.offsetWidth; s.classList.add("enter"); }
      const offstage = !show && mermaidPending(s);
      s.classList.toggle("lab-offstage", offstage);
      s.hidden = !show && !offstage;
      s.querySelectorAll(".after").forEach((a) => (a.hidden = !open(k)));
    });
    tabs.replaceChildren(...lessons.map((l) => {
      const t = el("button", "lab-tab" + (l === L ? " on" : ""),
        `<span class="n"><span class="w">Lesson </span>${l.id}</span> <span class="t">${l.title}</span>`);
      t.title = `Lesson ${l.id}: ${l.title}`;
      t.onclick = () => { i = l.first; save(); render(true); };
      return t;
    }));
    bar.replaceChildren(...L.screens.map((k) => {
      const d = el("span", "lab-dot" + (k < i ? " done" : k === i ? " now" : ""));
      return d;
    }));
    const lastOfLesson = i === L.screens[L.screens.length - 1];
    const nextLesson = lessons[lessons.indexOf(L) + 1];
    back.disabled = i === 0;
    next.disabled = !open(i) || i === screens.length - 1;
    next.textContent = lastOfLesson && nextLesson ? `Start lesson ${nextLesson.id} →`
      : i === screens.length - 1 ? "All done ✓" : "Continue";
    note.textContent = open(i) ? "" : "Finish the task to continue";
    if (scroll && isFull()) root.scrollTo({top: 0, behavior: "smooth"});
    else if (scroll) {
      const top = root.getBoundingClientRect().top;
      if (top < 0 || top > window.innerHeight * 0.4) root.scrollIntoView({behavior: "smooth", block: "start"});
    }
  }
  function save() { store.set({i, unlocked: [...unlocked]}); }

  back.onclick = () => { if (i > 0) { i--; save(); render(true); } };
  next.onclick = () => { if (open(i) && i < screens.length - 1) { i++; save(); render(true); } };
  document.addEventListener("lab-unlock", (e) => {
    if (unlocked.has(e.detail)) return;
    unlocked.add(e.detail); save(); render(false);
    next.classList.remove("pulse"); void next.offsetWidth; next.classList.add("pulse");
  });
  root.classList.add("lab-on");
  render(false);
  return el("span");
}

// ---------------------------------------------------------------- questions
export function feedback(fb, cls, text) {
  fb.className = "lab-fb " + cls;
  fb.innerHTML = text;
}

// Multiple choice. options: [{label, ok, msg}].
// opts.anyUnlocks: a prediction; any answer unlocks Continue.
// opts.explain: shown with a "Show me" button after two wrong tries.
export function choice(gate, options, opts = {}) {
  const wrap = el("div", "lab-choice");
  const list = el("div", "lab-opts");
  const fb = el("div", "lab-fb");
  let wrong = 0, done = false;
  options.forEach((o) => {
    const b = el("button", "lab-opt", o.label);
    b.onclick = () => {
      if (done || b.classList.contains("wrong")) return;
      if (o.ok || opts.anyUnlocks) {
        done = true;
        b.classList.add(o.ok ? "right" : "wrong");
        if (!o.ok) list.querySelectorAll(".lab-opt").forEach((x, k) => options[k].ok && x.classList.add("right"));
        list.classList.add("locked");
        feedback(fb, o.ok ? "ok" : "no", (o.ok ? "✓ " : "✗ ") + o.msg);
        unlock(gate);
      } else {
        wrong++;
        b.classList.add("wrong");
        feedback(fb, "no", "✗ " + o.msg);
        if (wrong >= 2 && opts.explain) showMe(fb, opts.explain, () => {
          done = true;
          list.querySelectorAll(".lab-opt").forEach((x, k) => options[k].ok && x.classList.add("right"));
          list.classList.add("locked");
          unlock(gate);
        });
      }
    };
    list.append(b);
  });
  wrap.append(list, fb);
  return wrap;
}

export function showMe(fb, explain, then) {
  const b = el("button", "lab-showme", "Show me");
  b.onclick = () => { feedback(fb, "info", explain); then(); };
  fb.append(" ", b);
}

// Typed number. hints: [[x => bool, "message for this mistake"], …].
export function numberBox(gate, target, tol, opts = {}) {
  const wrap = el("div", "lab-num");
  const row = el("div", "lab-numrow");
  const input = el("input");
  input.type = "text";
  input.inputMode = "decimal";
  input.placeholder = opts.placeholder || "your answer";
  const btn = el("button", "lab-check", "Check");
  const fb = el("div", "lab-fb");
  row.append(opts.prefix ? el("span", "lab-prefix", opts.prefix) : "", input, btn);
  let wrong = 0, done = false;
  const go = () => {
    if (done) return;
    const x = parseAnswer(input.value);
    if (input.value.trim() === "") return;
    if (Number.isNaN(x)) return feedback(fb, "no", "Enter a number, e.g. 2.5 or 2,5.");
    if (Math.abs(x - target) <= tol) {
      done = true;
      input.disabled = true; btn.disabled = true;
      input.classList.remove("shake");
      input.classList.add("right");
      feedback(fb, "ok", "✓ " + (opts.ok || "Correct."));
      return unlock(gate);
    }
    wrong++;
    input.classList.remove("shake"); void input.offsetWidth; input.classList.add("shake");
    const h = (opts.hints || []).find(([test]) => test(x));
    feedback(fb, "no", "✗ " + (h ? h[1] : opts.hint || "Not quite. Try again."));
    if (wrong >= 2 && opts.explain) showMe(fb, opts.explain, () => {
      done = true; input.disabled = true; btn.disabled = true; unlock(gate);
    });
  };
  btn.onclick = go;
  input.onkeydown = (e) => { if (e.key === "Enter") go(); };
  wrap.append(row, fb);
  return wrap;
}

// ---------------------------------------------------------------- charts
// A responsive SVG with axes. Returns {svg, g, sx, sy, W, H}.
export function labFrame(d3, {width = 480, height = 360, x, y, xlabel, ylabel,
  xticks, yticks, margin = {top: 30, right: 16, bottom: 50, left: 48}}) {
  const W = width - margin.left - margin.right, H = height - margin.top - margin.bottom;
  const svg = d3.create("svg")
    .attr("viewBox", `0 0 ${width} ${height}`)
    .attr("class", "lab-svg")
    .style("max-width", width + "px");
  const g = svg.append("g").attr("transform", `translate(${margin.left},${margin.top})`);
  const sx = d3.scaleLinear(x, [0, W]);
  const sy = d3.scaleLinear(y, [H, 0]);
  g.append("g").attr("class", "lab-grid")
    .call(d3.axisLeft(sy).ticks(yticks ?? 5).tickSize(-W).tickFormat(""));
  g.append("g").attr("class", "lab-grid").attr("transform", `translate(0,${H})`)
    .call(d3.axisBottom(sx).ticks(xticks ?? 5).tickSize(-H).tickFormat(""));
  g.append("g").attr("class", "lab-axis").attr("transform", `translate(0,${H})`)
    .call(d3.axisBottom(sx).ticks(xticks ?? 5));
  g.append("g").attr("class", "lab-axis").call(d3.axisLeft(sy).ticks(yticks ?? 5));
  if (xlabel) g.append("text").attr("class", "lab-label").attr("x", W).attr("y", H + 45)
    .attr("text-anchor", "end").text(xlabel);
  if (ylabel) g.append("text").attr("class", "lab-label").attr("x", -margin.left + 4).attr("y", -14)
    .attr("text-anchor", "start").text(ylabel);
  return {svg, g, sx, sy, W, H, margin};
}

// Pointer position in data units, clamped to the axes' domains.
export function pointerData(d3, event, fr) {
  const [px, py] = d3.pointer(event, fr.g.node());
  const [x0, x1] = fr.sx.domain(), [y0, y1] = fr.sy.domain();
  return [Math.max(x0, Math.min(x1, fr.sx.invert(px))), Math.max(y0, Math.min(y1, fr.sy.invert(py)))];
}

// ---------------------------------------------------------------- sorting
// Sort items into categories: one row per item, one button per category.
// items: [{text, cat, why, hint}].
export function sortItems(gate, {cats, items, ok}) {
  const wrap = el("div");
  const list = el("div", "lab-sort");
  const fb = el("div", "lab-fb");
  let left = items.length;
  items.forEach((it) => {
    const row = el("div", "lab-sortrow");
    const txt = el("span", "txt"); txt.innerHTML = it.text; row.append(txt);
    cats.forEach((c) => {
      const b = el("button", "lab-btn"); b.textContent = c;
      b.onclick = () => {
        if (row.classList.contains("done") || b.classList.contains("wrong")) return;
        if (c === it.cat) {
          b.classList.add("right"); row.classList.add("done"); left--;
          if (left === 0) { feedback(fb, "ok", "✓ " + ok); unlock(gate); }
          else feedback(fb, "ok", "✓ " + it.why);
        } else { b.classList.add("wrong"); feedback(fb, "no", "✗ " + it.hint); }
      };
      row.append(b);
    });
    list.append(row);
  });
  wrap.append(list, fb);
  return wrap;
}

// Click items in the right order. items: [{label, hint}] in display order;
// order: the labels in the right order. A wrong click shows that item's hint.
export function clickOrder(gate, {items, order, ok, explain, start = "Order:"}) {
  const wrap = el("div");
  const read = el("div", "lab-readout", start + " <b>…</b>");
  const list = el("div", "lab-sort");
  const fb = el("div", "lab-fb");
  const taken = [];
  let wrong = 0, done = false;
  const btns = {};
  const show = () => { read.innerHTML = start + " <b>" + (taken.length ? taken.join(" → ") : "…") + "</b>"; };
  const finish = () => {
    done = true;
    order.slice(taken.length).forEach((l) => { taken.push(l); btns[l].classList.add("right"); btns[l].disabled = true; });
    show(); read.classList.add("hit"); unlock(gate);
  };
  items.forEach((it) => {
    const b = el("button", "lab-btn"); b.innerHTML = it.label;
    btns[it.label] = b;
    b.onclick = () => {
      if (done || b.disabled) return;
      if (it.label === order[taken.length]) {
        taken.push(it.label); b.classList.add("right"); b.disabled = true; show();
        if (taken.length === order.length) { finish(); feedback(fb, "ok", "✓ " + ok); }
        else feedback(fb, "ok", "✓ " + (it.why || "Yes. What comes next?"));
      } else {
        wrong++; feedback(fb, "no", "✗ " + (it.hint || "Not next. Think again."));
        if (wrong >= 2 && explain) showMe(fb, explain, finish);
      }
    };
    list.append(b);
  });
  list.style.display = "flex"; list.style.flexWrap = "wrap";
  show();
  wrap.append(read, list, fb);
  return wrap;
}

// ---------------------------------------------------------------- tables
// A static table. columns: ["id", …]; rows: [[1, "Ana", null], …] (null shows as NA).
// opts.mark: [[row, col, "right"|"sel"|"wrong"]]; opts.dim: columns shown faded.
export function dataTable(columns, rows, opts = {}) {
  const wrap = el("div", "lab-tablewrap");
  const t = el("table", "lab-table compact");
  const th = el("tr");
  columns.forEach((c) => th.append(el("th", "", c)));
  const thead = el("thead");
  thead.append(th);
  t.append(thead);
  const tb = el("tbody");
  rows.forEach((r) => {
    const tr = el("tr");
    r.forEach((v) => {
      const td = el("td", v === null || v === undefined ? "na" : "", v === null || v === undefined ? "NA" : String(v));
      tr.append(td);
    });
    tb.append(tr);
  });
  t.append(tb);
  (opts.mark || []).forEach(([r, c, cls]) => tb.rows[r].cells[c].classList.add(cls));
  wrap.append(t);
  return wrap;
}

// Pick rows (by="rows") or columns (by="cols") of a table, then press Check.
// correct: indices that should be picked. hint(picked: Set) -> message for a wrong set.
export function pickSet(gate, {columns, rows, by = "rows", correct, hint, ok, explain, check = "Check"}) {
  const wrap = el("div");
  const tw = dataTable(columns, rows);
  const t = tw.querySelector("table");
  const fb = el("div", "lab-fb");
  const btn = el("button", "lab-check", check);
  const picked = new Set();
  const want = new Set(correct);
  let wrong = 0, done = false;
  const cellsOf = (k) => by === "rows" ? [...t.tBodies[0].rows[k].cells]
    : [t.tHead.rows[0].cells[k], ...[...t.tBodies[0].rows].map((r) => r.cells[k])];
  const paint = () => {
    const n = by === "rows" ? rows.length : columns.length;
    for (let k = 0; k < n; k++) cellsOf(k).forEach((c) => c.classList.toggle("sel", picked.has(k)));
  };
  const n = by === "rows" ? rows.length : columns.length;
  for (let k = 0; k < n; k++) {
    const handle = (c) => {
      c.classList.add("pick");
      c.onclick = () => {
        if (done) return;
        picked.has(k) ? picked.delete(k) : picked.add(k);
        paint();
      };
    };
    by === "rows" ? [...t.tBodies[0].rows[k].cells].forEach(handle) : handle(t.tHead.rows[0].cells[k]);
    if (by === "cols") [...t.tBodies[0].rows].forEach((r) => handle(r.cells[k]));
  }
  const finish = () => {
    done = true; btn.disabled = true;
    picked.clear(); want.forEach((k) => picked.add(k)); paint();
    for (let k = 0; k < n; k++) cellsOf(k).forEach((c) => {
      c.classList.remove("sel", "pick");
      if (want.has(k)) c.classList.add("right");
    });
    unlock(gate);
  };
  btn.onclick = () => {
    if (done) return;
    const same = picked.size === want.size && [...picked].every((k) => want.has(k));
    if (same) { finish(); return feedback(fb, "ok", "✓ " + ok); }
    wrong++;
    feedback(fb, "no", "✗ " + hint(picked));
    if (wrong >= 2 && explain) showMe(fb, explain, finish);
  };
  wrap.append(tw, btn, fb);
  return wrap;
}
