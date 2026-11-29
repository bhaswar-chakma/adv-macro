// Shared helpers for OJS widgets. Import with:  import {rng, randn, corr, ols, irf2} from "/js/helpers.js"

// Seeded random number generator (same "random" data every time the page loads)
export function rng(seed = 1) {
  let a = seed >>> 0;
  return function () {
    a |= 0; a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

// Standard normal draws from a uniform generator (Box–Muller)
export function randn(u) {
  return () => {
    const a = Math.max(u(), 1e-12), b = u();
    return Math.sqrt(-2 * Math.log(a)) * Math.cos(2 * Math.PI * b);
  };
}

export const mean = xs => xs.reduce((s, x) => s + x, 0) / xs.length;

export function corr(xs, ys) {
  const mx = mean(xs), my = mean(ys);
  let sxy = 0, sxx = 0, syy = 0;
  for (let i = 0; i < xs.length; i++) {
    const dx = xs[i] - mx, dy = ys[i] - my;
    sxy += dx * dy; sxx += dx * dx; syy += dy * dy;
  }
  return sxy / Math.sqrt(sxx * syy);
}

// OLS with intercept. X: array of rows (each row an array of regressors, no constant). Returns [const, b1, b2, ...]
export function ols(y, X) {
  const n = y.length, k = X[0].length + 1;
  const Z = X.map(r => [1, ...r]);
  const XtX = Array.from({ length: k }, () => Array(k).fill(0));
  const Xty = Array(k).fill(0);
  for (let i = 0; i < n; i++)
    for (let a = 0; a < k; a++) {
      Xty[a] += Z[i][a] * y[i];
      for (let b = 0; b < k; b++) XtX[a][b] += Z[i][a] * Z[i][b];
    }
  return solve(XtX, Xty);
}

// Gaussian elimination
export function solve(A, b) {
  const n = b.length, M = A.map((r, i) => [...r, b[i]]);
  for (let c = 0; c < n; c++) {
    let p = c;
    for (let r = c + 1; r < n; r++) if (Math.abs(M[r][c]) > Math.abs(M[p][c])) p = r;
    [M[c], M[p]] = [M[p], M[c]];
    for (let r = c + 1; r < n; r++) {
      const f = M[r][c] / M[c][c];
      for (let j = c; j <= n; j++) M[r][j] -= f * M[c][j];
    }
  }
  const x = Array(n).fill(0);
  for (let r = n - 1; r >= 0; r--) {
    let s = M[r][n];
    for (let j = r + 1; j < n; j++) s -= M[r][j] * x[j];
    x[r] = s / M[r][r];
  }
  return x;
}

// Impulse responses of a 2-variable VAR(1):  [y,x]_t = A [y,x]_{t-1} + B e_t
// A = [[a11,a12],[a21,a22]], B = [[b11,b12],[b21,b22]], shock = 0 (e_y) or 1 (e_x)
export function irf2(A, B, shock, H = 16) {
  let v = [B[0][shock], B[1][shock]];
  const out = [];
  for (let h = 0; h <= H; h++) {
    out.push({ h, y: v[0], x: v[1] });
    v = [A[0][0] * v[0] + A[0][1] * v[1], A[1][0] * v[0] + A[1][1] * v[1]];
  }
  return out;
}

// OLS with standard errors and t-stats. Returns {b, se, t, r2}
export function olsFull(y, X) {
  const n = y.length, Z = X.map(r => [1, ...r]), k = Z[0].length;
  const XtX = Array.from({ length: k }, () => Array(k).fill(0));
  for (const r of Z) for (let a = 0; a < k; a++) for (let c = 0; c < k; c++) XtX[a][c] += r[a] * r[c];
  const b = ols(y, X);
  const res = y.map((yi, i) => yi - Z[i].reduce((s, z, j) => s + z * b[j], 0));
  const s2 = res.reduce((s, e) => s + e * e, 0) / (n - k);
  const ybar = mean(y), tss = y.reduce((s, v) => s + (v - ybar) ** 2, 0);
  const se = b.map((_, j) => {
    const e = Array(k).fill(0); e[j] = 1;
    return Math.sqrt(s2 * solve(XtX, e)[j]);
  });
  return { b, se, t: b.map((v, j) => v / se[j]), r2: 1 - (s2 * (n - k)) / tss };
}

// Simulate a time series of length n with a step function: next(prev, t) -> new state
export function simulate(n, init, step) {
  const out = [init];
  for (let t = 1; t < n; t++) out.push(step(out[t - 1], t));
  return out;
}
