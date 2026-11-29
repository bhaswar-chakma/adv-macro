// Extra lab pieces for adv-macro (on top of lab.js).
//   import {sliderGate, recap} from "../../../js/labkit.js"
import {unlock, feedback} from "../lab.js";

const el = (tag, cls, html) => { const e = document.createElement(tag); if (cls) e.className = cls; if (html !== undefined) e.innerHTML = html; return e; };
const fmt = (v, d) => (Math.abs(v) < 0.5 * 10 ** -d ? 0 : v).toFixed(d).replace("-", "−");

// A slider task: move the slider until test(v) holds. The figure (plot(v) → node) and readout(v) redraw live.
// opts: {label, min, max, step, value, digits, readout, plot, test, ok, hint}
export function sliderGate(gate, o) {
  const d = o.digits ?? (String(o.step).split(".")[1] || "").length;
  const wrap = el("div", "lab-slider");
  const row = el("label", "lab-sliderrow");
  const lab = el("span", "lab-sliderlab", o.label);
  const input = el("input"); input.type = "range"; input.min = o.min; input.max = o.max; input.step = o.step; input.value = o.value;
  const val = el("b", "lab-sliderval");
  row.append(lab, input, val);
  const fig = el("div", "lab-sliderfig");
  const read = el("div", "lab-readout");
  const fb = el("div", "lab-fb");
  let done = false;
  const upd = () => {
    const v = +input.value;
    val.textContent = fmt(v, d);
    if (o.plot) fig.replaceChildren(o.plot(v));
    read.innerHTML = o.readout ? o.readout(v) : "";
    if (!done && o.test(v)) {
      done = true; read.classList.add("hit");
      feedback(fb, "ok", "✓ " + o.ok); unlock(gate);
    } else if (!done && o.hint) feedback(fb, "info", o.hint(v));
  };
  input.addEventListener("input", upd);
  input.addEventListener("change", upd);
  wrap.append(row, fig, read, fb);
  upd();
  return wrap;
}

// Recap list for the last screen of a lesson.
export function recap(items) {
  const d = el("div", "lab-recap");
  const ul = el("ul");
  items.forEach((t) => ul.append(el("li", "", t)));
  d.append(ul);
  return d;
}
