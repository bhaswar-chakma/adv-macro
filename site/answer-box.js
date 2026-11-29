// Shared answer-box helpers for every note. In a note's first {ojs} cell:
//   import {makeCheck, mc} from "../../answer-box.js"   (path relative to the note)
//   check = makeCheck(0.005, "Default hint.")
// Being a plain module, edits here reach all pages without re-running their code.

// Read a typed answer as a number. Accepts a decimal comma ("0,5"), the
// Unicode minus ("−0.5"), and thousands separators ("1,000,000", "1.000.000").
// Returns NaN for anything that is not a plain number.
export function parseAnswer(v) {
  let s = String(v).trim().replace(/[−‒–—]/g, "-").replace(/[\s ']/g, "");
  const commas = (s.match(/,/g) || []).length;
  const dots = (s.match(/\./g) || []).length;
  if (commas >= 2 && dots <= 1) s = s.replace(/,/g, "");                        // 1,000,000.5
  else if (dots >= 2 && commas <= 1) s = s.replace(/\./g, "").replace(",", "."); // 1.000.000,5
  else if (commas === 1 && dots === 1)
    s = s.lastIndexOf(",") > s.lastIndexOf(".")
      ? s.replace(".", "").replace(",", ".")                                    // 1.234,5
      : s.replace(",", "");                                                     // 1,234.5
  else if (commas === 1) s = s.replace(",", ".");                               // 0,5
  return /^[-+]?(\d+\.?\d*|\.\d+)(e[-+]?\d+)?$/i.test(s) ? Number(s) : NaN;
}

const box = (cls, text) => {
  const d = document.createElement("div");
  d.className = "fb " + cls;
  d.textContent = text;
  return d;
};
const nothing = () => document.createElement("span");

// check(v, target, tol, hint): feedback for a typed number.
export function makeCheck(defaultTol = 0.005, defaultHint = "") {
  return (v, target, tol = defaultTol, hint = defaultHint) => {
    if (v === "" || v === undefined || v === null) return nothing();
    const x = parseAnswer(v);
    if (Number.isNaN(x)) return box("fb-no", "Enter a number, e.g. 0.5 or −2.");
    return Math.abs(x - target) <= tol
      ? box("fb-ok", "✓ Correct.")
      : box("fb-no", "✗ Not quite. " + hint);
  };
}

// mc(v, right, ok, no): feedback for a multiple-choice answer.
export function mc(v, right, ok, no) {
  if (v === null || v === undefined) return nothing();
  return v === right ? box("fb-ok", "✓ " + ok) : box("fb-no", "✗ " + no);
}
