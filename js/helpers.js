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
  return { b, se, t: b.map((v, j) => v / se[j]), r2: 1 - (s2 * (n - k)) / tss, ssr: s2 * (n - k), n, k };
}

// Simulate a time series of length n with a step function: next(prev, t) -> new state
export function simulate(n, init, step) {
  const out = [init];
  for (let t = 1; t < n; t++) out.push(step(out[t - 1], t));
  return out;
}

// p-values for F and chi-squared tests (upper tail), via the regularized incomplete beta / gamma functions.
function gammaln(x) {
  const c = [76.18009172947146, -86.50532032941677, 24.01409824083091, -1.231739572450155, 0.1208650973866179e-2, -0.5395239384953e-5];
  let y = x, tmp = x + 5.5, ser = 1.000000000190015;
  tmp -= (x + 0.5) * Math.log(tmp);
  for (const ci of c) ser += ci / ++y;
  return -tmp + Math.log(2.5066282746310005 * ser / x);
}
function betacf(a, b, x) {
  const EPS = 3e-14, FPMIN = 1e-300;
  let qab = a + b, qap = a + 1, qam = a - 1, c = 1, d = 1 - qab * x / qap;
  if (Math.abs(d) < FPMIN) d = FPMIN;
  d = 1 / d; let h = d;
  for (let m = 1; m <= 300; m++) {
    const m2 = 2 * m;
    let aa = m * (b - m) * x / ((qam + m2) * (a + m2));
    d = 1 + aa * d; if (Math.abs(d) < FPMIN) d = FPMIN; c = 1 + aa / c; if (Math.abs(c) < FPMIN) c = FPMIN;
    d = 1 / d; h *= d * c;
    aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2));
    d = 1 + aa * d; if (Math.abs(d) < FPMIN) d = FPMIN; c = 1 + aa / c; if (Math.abs(c) < FPMIN) c = FPMIN;
    d = 1 / d; const del = d * c; h *= del;
    if (Math.abs(del - 1) < EPS) break;
  }
  return h;
}
function ibeta(a, b, x) { // regularized I_x(a, b)
  if (x <= 0) return 0; if (x >= 1) return 1;
  const bt = Math.exp(gammaln(a + b) - gammaln(a) - gammaln(b) + a * Math.log(x) + b * Math.log(1 - x));
  return x < (a + 1) / (a + b + 2) ? bt * betacf(a, b, x) / a : 1 - bt * betacf(b, a, 1 - x) / b;
}
// P(F > f) for F with (d1, d2) degrees of freedom
export function fpval(f, d1, d2) { return f <= 0 ? 1 : ibeta(d2 / 2, d1 / 2, d2 / (d2 + d1 * f)); }
// P(t > |t|) two-sided, t with df degrees of freedom
export function tpval(t, df) { return ibeta(df / 2, 0.5, df / (df + t * t)); }
// P(chi2 > x) with k degrees of freedom
export function chi2pval(x, k) {
  if (x <= 0) return 1;
  const a = k / 2, z = x / 2, gl = gammaln(a);
  if (z < a + 1) { // series for the lower tail
    let sum = 1 / a, del = sum, ap = a;
    for (let n = 0; n < 500; n++) { del *= z / ++ap; sum += del; if (Math.abs(del) < Math.abs(sum) * 3e-14) break; }
    return 1 - sum * Math.exp(-z + a * Math.log(z) - gl);
  }
  let b = z + 1 - a, c = 1e300, d = 1 / b, h = d; // continued fraction for the upper tail
  for (let i = 1; i < 500; i++) {
    const an = -i * (i - a); b += 2; d = an * d + b; if (Math.abs(d) < 1e-300) d = 1e-300;
    c = b + an / c; if (Math.abs(c) < 1e-300) c = 1e-300; d = 1 / d; const del = d * c; h *= del;
    if (Math.abs(del - 1) < 3e-14) break;
  }
  return Math.exp(-z + a * Math.log(z) - gl) * h;
}

// Note/Lab 1.3: simulated economy for the Granger test (simulated data).
//   y_t = 0.7 y_{t-1} + beta m_{t-1} + s_t;  i_t = A s_{t+1} + 0.5 y_t + 0.5 u_t (A = 0.8 if anticip);  m_t = i_t + 0.7 w_t
// Granger F-test with p = 4 lags on n = 200 quarters: unrestricted adds 4 lags of m to 4 lags of y (and of i if withRate).
export function grangerSim(seed, beta, anticip, withRate, n = 200) {
  const p = 4, N = n + p + 2, z = randn(rng(seed));
  const s = Array.from({length: N + 1}, z), w = Array.from({length: N + 1}, z), u = Array.from({length: N + 1}, z);
  const y = [0], m = [0], i = [0];
  for (let t = 1; t < N; t++) {
    y[t] = 0.7 * y[t - 1] + beta * m[t - 1] + s[t];
    i[t] = (anticip ? 0.8 * s[t + 1] : 0) + 0.5 * y[t] + 0.5 * u[t];
    m[t] = i[t] + 0.7 * w[t];
  }
  const L = (v, t) => [1, 2, 3, 4].map(k => v[t - k]);
  const Y = [], XU = [], XR = [];
  for (let t = N - n; t < N; t++) {
    const base = withRate ? [...L(y, t), ...L(i, t)] : L(y, t);
    Y.push(y[t]); XR.push(base); XU.push([...base, ...L(m, t)]);
  }
  const U = olsFull(Y, XU), R = olsFull(Y, XR);
  const F = ((R.ssr - U.ssr) / p) / (U.ssr / (n - U.k));
  return {y: y.slice(N - 80), m: m.slice(N - 80), S0: R.ssr, S1: U.ssr, K: U.k, n, J: p, F, pv: fpval(F, p, n - U.k)};
}

// Note/Lab 1.1: centred moving average over k periods (k odd). Ends without a full window are null.
export function movingAvg(xs, k) {
  const h = (k - 1) / 2;
  return xs.map((_, t) => {
    if (t - h < 0 || t + h >= xs.length) return null;
    let s = 0; for (let j = t - h; j <= t + h; j++) s += xs[j];
    return s / k;
  });
}

// Note/Lab 1.1: simulated quarterly money growth μ and inflation π (annual rates, %), built on π = μ + ΔlnV − g.
//   μ_t = 6 + s_t + v_t, with s_t a persistent swing in money growth that policy allows (sd = sdS, AR(1) ρ = 0.97)
//   and v_t = 3(η_t − η_{t−1}) a temporary money-demand blip (the money stock jumps, then returns) that velocity absorbs:
//   ΔlnV_t = −v_t + e_t (e sd 2); g_t = 3 + w_t (w sd 3).
export function moneySim(seed, sdS, n = 224) {
  const z = randn(rng(seed)), rho = 0.97, burn = 100;
  let s = 0, etaPrev = 0; const mu = [], pi = [];
  for (let t = 0; t < n + burn; t++) {
    s = rho * s + sdS * Math.sqrt(1 - rho * rho) * z();
    const eta = z(), v = 3 * (eta - etaPrev); etaPrev = eta;
    const e = 2 * z(), w = 3 * z();
    const m = 6 + s + v, dV = -v + e, g = 3 + w;
    if (t >= burn) { mu.push(m); pi.push(m + dV - g); }
  }
  return {mu, pi};
}

// Note/lab 1.1 §9: the same economy as moneySim(seed, 2), but only a share phi of the persistent money-growth swings s is
// excess money that reaches prices; the rest, (1 − phi)·s, is a shift in money demand that the central bank supplies and
// velocity absorbs. phi = 1 reproduces moneySim(seed, 2) exactly; phi = 0 is a bank that keeps inflation stable.
export function policySim(seed, phi, n = 224) {
  const z = randn(rng(seed)), rho = 0.97, burn = 100, sdS = 2;
  let s = 0, etaPrev = 0; const mu = [], pi = [];
  for (let t = 0; t < n + burn; t++) {
    s = rho * s + sdS * Math.sqrt(1 - rho * rho) * z();
    const eta = z(), v = 3 * (eta - etaPrev); etaPrev = eta;
    const e = 2 * z(), w = 3 * z();
    const m = 6 + s + v, dV = -v - (1 - phi) * s + e, g = 3 + w;
    if (t >= burn) { mu.push(m); pi.push(m + dV - g); }
  }
  return {mu, pi};
}

// Note/lab 1.2: simulated AD–AS economy hit by demand shocks d (sd sdD) and supply shocks s (sd sdS).
// AS: π = π̄ + λx + s; AD: x = −b(π − π̄) + d, with λ = 0.5, b = 1. Solved: x = (d − b s)/(1 + bλ), π − π̄ = (λd + s)/(1 + bλ).
export function shockSim(seed, sdD, sdS, n = 69, lam = 0.5, b = 1, pibar = 4) {
  const z = randn(rng(seed)), k = 1 + b * lam, out = [];
  for (let t = 0; t < n; t++) {
    const d = sdD * z(), s = sdS * z();
    out.push({x: (d - b * s) / k, pi: pibar + (lam * d + s) / k});
  }
  return out;
}

// Topic 1.3 §2.2: a smooth money cycle m (AR(2), seeded) and output y that follows money with a lag.
// Every 16-quarter episode draws its lag from lag − spread … lag + spread (spread 0 = a fixed lag); y = m(t − lag) + noise.
// Returns {m, y} with the first 12 warm-up quarters dropped.
export function leadLagSim(seed, lag, spread, n = 160, noise = 0.4) {
  const u = rng(seed), z = randn(u), N = n + 12 + 16;
  const m = [0, 0];
  for (let t = 2; t < N; t++) m.push(1.5 * m[t - 1] - 0.75 * m[t - 2] + z());
  const ep = [], e = [];
  for (let t = 0; t < N; t++) e.push(z());
  for (let k = 0; k * 16 < N; k++) ep.push(lag - spread + Math.floor(u() * (2 * spread + 1)));
  const y = [];
  for (let t = 0; t < N; t++) { const L = Math.max(0, ep[Math.floor(t / 16)]); y.push(t - L >= 0 ? m[t - L] + noise * e[t] : 0); }
  return {m: m.slice(28), y: y.slice(28)};
}

// Correlation of y_t with m_{t−k} (k > 0: money k quarters earlier; k < 0: money |k| quarters later), over the overlapping quarters.
export function lagCorr(y, m, k) {
  const ys = [], ms = [];
  for (let t = 0; t < y.length; t++) if (t - k >= 0 && t - k < m.length) { ys.push(y[t]); ms.push(m[t - k]); }
  return corr(ys, ms);
}

// Reverse causality (note 1.3 §3.5): simulated quarters split money m = b + d into outside money b (central bank) and inside money d
// (bank deposits). world "money": the central bank's cycle c drives b; deposits move with the base; output follows money lag quarters later.
// world "output": output y = c is driven by something else; banks lend lag quarters ahead (d_t = y_{t+lag}); b is unrelated policy noise.
export function reverseSim(seed, world, lag, n = 160, noise = 0.4) {
  const u = rng(seed), z = randn(u), N = n + 40;
  const c = [0, 0];
  for (let t = 2; t < N; t++) c.push(1.5 * c[t - 1] - 0.75 * c[t - 2] + z());
  const e1 = [], e2 = [], e3 = [];
  for (let t = 0; t < N; t++) { e1.push(z()); e2.push(z()); e3.push(z()); }
  let y, b, d;
  if (world === "money") {
    b = c.slice(); d = c.map((v, t) => v + noise * e1[t]);
    const m = b.map((v, t) => v + d[t]);
    y = c.map((_, t) => (t - lag >= 0 ? 0.5 * m[t - lag] : 0) + noise * e2[t]);
  } else {
    y = c.slice(); d = c.map((_, t) => (t + lag < N ? c[t + lag] : 0) + noise * e1[t]); b = e3.map(v => 2 * noise * v);
  }
  const m = b.map((v, t) => v + d[t]), s = 20, e = 20 + n;
  return {y: y.slice(s, e), m: m.slice(s, e), d: d.slice(s, e), b: b.slice(s, e)};
}

// Note/Lab 1.3 §4: the Granger regression in three simulated worlds (simulated data), with one lag of each.
//   "drives":    m_t = 0.7 m_{t−1} + z;  y_t = 0.6 y_{t−1} + 0.5 m_{t−1} + z
//   "follows":   y_t = 1.5 y_{t−1} − 0.75 y_{t−2} + z (a cycle);  m_t = y_t + 0.7 z (rate target: money follows output)
//   "unrelated": y as in "follows";  m_t = 0.7 m_{t−1} + z
// Returns money alone (aS slope, rho1), restricted (bR, sseR: y on y_{t−1}) and unrestricted (bU, aU, sseU: y on y_{t−1}, m_{t−1}).
export function grangerFit(seed, world, n = 160) {
  const z = randn(rng(seed)), N = n + 41;
  const y = [0, 0], m = [0, 0];
  for (let t = 2; t < N; t++) {
    if (world === "drives") {
      m.push(0.7 * m[t - 1] + z());
      y.push(0.6 * y[t - 1] + 0.5 * m[t - 1] + z());
    } else {
      y.push(1.5 * y[t - 1] - 0.75 * y[t - 2] + z());
      m.push(world === "follows" ? y[t] + 0.7 * z() : 0.7 * m[t - 1] + z());
    }
  }
  const Y = [], Y1 = [], M1 = [];
  for (let t = N - n; t < N; t++) { Y.push(y[t]); Y1.push(y[t - 1]); M1.push(m[t - 1]); }
  const R = olsFull(Y, Y1.map(v => [v])), U = olsFull(Y, Y1.map((v, i) => [v, M1[i]])), S = olsFull(Y, M1.map(v => [v]));
  return {bR: R.b[1], sseR: R.ssr, bU: U.b[1], aU: U.b[2], sseU: U.ssr, aS: S.b[1], rho1: corr(Y, M1)};
}

// Note/Lab 1.3 §5: testing (simulated data). Densities and critical values for the t and F distributions.
export function tpdf(x, df) {
  return Math.exp(gammaln((df + 1) / 2) - gammaln(df / 2) - 0.5 * Math.log(df * Math.PI) - (df + 1) / 2 * Math.log(1 + x * x / df));
}
export function fpdf(x, d1, d2) {
  if (x <= 0) return 0;
  return Math.exp(gammaln((d1 + d2) / 2) - gammaln(d1 / 2) - gammaln(d2 / 2) + (d1 / 2) * Math.log(d1 / d2)
    + (d1 / 2 - 1) * Math.log(x) - ((d1 + d2) / 2) * Math.log(1 + d1 * x / d2));
}
// Critical values by bisection: P(|t| > c) = alpha, P(F > c) = alpha
export function tcrit(df, alpha = 0.05) { let lo = 0, hi = 100; for (let i = 0; i < 80; i++) { const c = (lo + hi) / 2; tpval(c, df) > alpha ? lo = c : hi = c; } return (lo + hi) / 2; }
export function fcrit(d1, d2, alpha = 0.05) { let lo = 0, hi = 1000; for (let i = 0; i < 80; i++) { const c = (lo + hi) / 2; fpval(c, d1, d2) > alpha ? lo = c : hi = c; } return (lo + hi) / 2; }

// Repeated samples of a simulated economy (not real data):
//   m_t = 0.7 m_{t-1} + w_t,  y_t = 0.6 y_{t-1} + a m_{t-1} + e_t   (w, e standard normal)
// For each of `reps` samples of n quarters: regress y_t on a constant, p lags of y and p lags of m (unrestricted) and on a
// constant and p lags of y (restricted). Returns per sample: aHat (first money lag), se, t (of aHat), F (all p money lags).
export function testSim(seed, a, n, p, reps = 300) {
  const z = randn(rng(seed)), out = [];
  const K = 1 + 2 * p, df = n - K;
  for (let r = 0; r < reps; r++) {
    const N = n + p + 40, y = [0], m = [0];
    for (let t = 1; t < N; t++) { m.push(0.7 * m[t - 1] + z()); y.push(0.6 * y[t - 1] + a * m[t - 1] + z()); }
    const Y = [], XU = [], XR = [];
    for (let t = N - n; t < N; t++) {
      const ly = [], lm = [];
      for (let i = 1; i <= p; i++) { ly.push(y[t - i]); lm.push(m[t - i]); }
      Y.push(y[t]); XR.push([1, ...ly]); XU.push([1, ...ly, ...lm]);
    }
    const fit = (X) => {
      const k = X[0].length, A = Array.from({length: k}, () => Array(k).fill(0)), c = Array(k).fill(0);
      for (let i = 0; i < Y.length; i++) for (let u = 0; u < k; u++) { c[u] += X[i][u] * Y[i]; for (let v = 0; v < k; v++) A[u][v] += X[i][u] * X[i][v]; }
      const b = solve(A, c);
      let sse = 0; for (let i = 0; i < Y.length; i++) { let f = 0; for (let u = 0; u < k; u++) f += X[i][u] * b[u]; sse += (Y[i] - f) ** 2; }
      return {A, b, sse};
    };
    const U = fit(XU), R = fit(XR);
    const j = 1 + p, e = Array(K).fill(0); e[j] = 1;
    const se = Math.sqrt(U.sse / df * solve(U.A, e)[j]);
    out.push({aHat: U.b[j], se, t: U.b[j] / se, F: ((R.sse - U.sse) / p) / (U.sse / df), sseR: R.sse, sseU: U.sse});
  }
  return {samples: out, df, K, tc: tcrit(df), fc: fcrit(p, df)};
}

// Note/Lab 1.3 §6: three simulated worlds (simulated data) for "Granger-causes is not causes".
//   A money drives output: m_t = 0.7m_{t-1} + w_t; y_t = 0.5y_{t-1} + 0.5m_{t-1} + e_t; r_t = 0.7r_{t-1} + s_t (unrelated)
//   B banks lend ahead:   y_t = 0.5y_{t-1} + e_t; m_t = 0.5y_t + e_{t+1} + w_t (banks see next quarter's shock); r_t as in A
//   C the rate drives both: r_t = 0.7r_{t-1} + s_t; y_t = 0.5y_{t-1} - 0.5r_{t-1} + e_t; m_t = -r_t + 0.5w_t (money demand)
// For each world and z (without / with r_{t-1}): share of `reps` histories of n quarters whose one-lag Granger F-test rejects at 5%.
export function cautionSim(seed, n = 80, reps = 200) {
  const z = randn(rng(seed)), worlds = ["A", "B", "C"], out = [];
  const fit = (Y, X) => {
    const k = X[0].length, A = Array.from({length: k}, () => Array(k).fill(0)), c = Array(k).fill(0);
    for (let i = 0; i < Y.length; i++) for (let u = 0; u < k; u++) { c[u] += X[i][u] * Y[i]; for (let v = 0; v < k; v++) A[u][v] += X[i][u] * X[i][v]; }
    const b = solve(A, c);
    let sse = 0; for (let i = 0; i < Y.length; i++) { let f = 0; for (let u = 0; u < k; u++) f += X[i][u] * b[u]; sse += (Y[i] - f) ** 2; }
    return {b, sse, k};
  };
  for (const w of worlds) for (const withRate of [false, true]) {
    let rej = 0, aSum = 0;
    const df = n - (withRate ? 4 : 3), fc = fcrit(1, df);
    for (let rep = 0; rep < reps; rep++) {
      const N = n + 41, e = Array.from({length: N + 1}, z), wv = Array.from({length: N + 1}, z), s = Array.from({length: N + 1}, z);
      const y = [0], m = [0], r = [0];
      for (let t = 1; t < N; t++) {
        r[t] = 0.7 * r[t - 1] + s[t];
        if (w === "A") { m[t] = 0.7 * m[t - 1] + wv[t]; y[t] = 0.5 * y[t - 1] + 0.5 * m[t - 1] + e[t]; }
        if (w === "B") { y[t] = 0.5 * y[t - 1] + e[t]; m[t] = 0.5 * y[t] + e[t + 1] + wv[t]; }
        if (w === "C") { y[t] = 0.5 * y[t - 1] - 0.5 * r[t - 1] + e[t]; m[t] = -r[t] + 0.5 * wv[t]; }
      }
      const Y = [], XR = [], XU = [];
      for (let t = N - n; t < N; t++) {
        const base = withRate ? [1, y[t - 1], r[t - 1]] : [1, y[t - 1]];
        Y.push(y[t]); XR.push(base); XU.push([...base, m[t - 1]]);
      }
      const U = fit(Y, XU), R = fit(Y, XR);
      const F = (R.sse - U.sse) / (U.sse / df);
      if (F > fc) rej++;
      aSum += U.b[U.k - 1];
    }
    out.push({world: w, withRate, share: rej / reps, aMean: aSum / reps, fc, df});
  }
  return out;
}

// Note/lab 1.4 §3: output under a feedback rule. Regression (Walsh eq. 1.3) y − y0 = a0 m + a1 m₋₁ + c1 z + c2 z₋₁ + u with
// a0 = 2, a1 = −1, c1 = 1, c2 = 2; rule m = p1 m₋₁ + p2 z₋₁ + v. Shocks z ~ N(0,1), u ~ N(0,0.25), v ~ N(0,0.0625), the same for every rule.
// The recipe p1 = 0.5, p2 = −1 gives y − y0 = z + u + 2v (theoretical variance 1.5). Returns {y, msd, n}. Simulated data.
export function ruleSim(seed, p1, p2, n = 400, a0 = 2, a1 = -1, c1 = 1, c2 = 2) {
  const g = randn(rng(seed)), burn = 50;
  let m = 0, zPrev = 0; const y = [];
  for (let t = 0; t < n + burn; t++) {
    const z = g(), u = 0.5 * g(), v = 0.25 * g();
    const mNew = p1 * m + p2 * zPrev + v;
    const yy = a0 * mNew + a1 * m + c1 * z + c2 * zPrev + u;
    if (t >= burn) y.push(yy);
    m = mNew; zPrev = z;
  }
  return {y, msd: y.reduce((s, x) => s + x * x, 0) / n, n};
}

// Note/lab 1.4 §4: Sargent's observational equivalence. World L (Walsh eq. 1.5): y = d0 v + d1 z + d2 z₋₁ + u, with the rule
// m = p1 m₋₁ + p2 z₋₁ + v. World K (eq. 1.3) with the mapped coefficients a0 = d0, a1 = −d0 p1, c1 = d1, c2 = d2 − d0 p2.
// Same shocks → identical y in both worlds. Returns both series, the map and OLS estimates of y on m, m₋₁, z, z₋₁.
export function equivSim(seed, d0, p1, p2, d1 = 1, d2 = 0, n = 200) {
  const g = randn(rng(seed)), burn = 50;
  const a = {a0: d0, a1: -d0 * p1, c1: d1, c2: d2 - d0 * p2};
  let m = 0, zPrev = 0; const yL = [], yK = [], X = [];
  for (let t = 0; t < n + burn; t++) {
    const z = g(), u = 0.5 * g(), v = 0.5 * g();
    const mNew = p1 * m + p2 * zPrev + v;
    const l = d0 * v + d1 * z + d2 * zPrev + u;
    const k = a.a0 * mNew + a.a1 * m + a.c1 * z + a.c2 * zPrev + u;
    if (t >= burn) { yL.push(l); yK.push(k); X.push([mNew, m, z, zPrev]); }
    m = mNew; zPrev = z;
  }
  const fit = olsFull(yL, X);
  const gap = Math.max(...yL.map((y, i) => Math.abs(y - yK[i])));
  return {yL, yK, map: a, est: fit.b.slice(1), t: fit.t.slice(1), gap, n};
}

// 1.4 §5.4 Phillips curve in two policy regimes: π = πᵉ + λx + εˢ, πᵉ = piA in regime A, piB in regime B (n quarters each).
// Returns the points, the pooled fixed-core fit [π̄, λ], each regime's own fit, the Chow F (K = 2) with 5% critical value and p,
// and λ from the expectations-explicit regression of π − πᵉ on x through the origin.
export function pcRegimeSim(seed, piA, piB, lam, n = 40) {
  const g = randn(rng(seed)), pts = [];
  for (const [r, pe] of [["A", piA], ["B", piB]])
    for (let t = 0; t < n; t++) { const x = 1.5 * g(), e = 0.5 * g(); pts.push({regime: r, x, pe, pi: pe + lam * x + e}); }
  const fit = (P) => olsFull(P.map(d => d.pi), P.map(d => [d.x]));
  const all = fit(pts), A = fit(pts.filter(d => d.regime === "A")), B = fit(pts.filter(d => d.regime === "B"));
  const K = 2, N = pts.length, sseU = A.ssr + B.ssr;
  const F = ((all.ssr - sseU) / K) / (sseU / (N - 2 * K));
  const sxy = pts.reduce((s, d) => s + d.x * (d.pi - d.pe), 0), sxx = pts.reduce((s, d) => s + d.x * d.x, 0);
  return {pts, pooled: all.b, fitA: A.b, fitB: B.b, sseR: all.ssr, sseU, F, crit: fcrit(K, N - 2 * K), p: fpval(F, K, N - 2 * K), lamExp: sxy / sxx};
}

// 1.4 §6.1: US unemployment u and inflation pi (GDP deflator), % a year. Real data, read off the plotted points of
// Mankiw (2013), ch. 14, fig. 14-3, p. 410 (digitised from the PDF page; accurate to about 0.1).
export const usPhillips = [
  [1960, 5.6, 1.4], [1961, 6.7, 1.1], [1962, 5.6, 1.4], [1963, 5.6, 1.1], [1964, 5.2, 1.6], [1965, 4.5, 1.8], [1966, 3.8, 2.9],
  [1967, 3.8, 3.1], [1968, 3.6, 4.3], [1969, 3.5, 5.0], [1970, 5.0, 5.3], [1971, 5.9, 5.0], [1972, 5.6, 4.3], [1973, 4.9, 5.6],
  [1974, 5.6, 9.1], [1975, 8.5, 9.5], [1976, 7.7, 5.8], [1977, 7.0, 6.4], [1978, 6.1, 7.0], [1979, 5.8, 8.3], [1980, 7.2, 9.2],
  [1981, 7.6, 9.4], [1982, 9.7, 6.1], [1983, 9.6, 4.0], [1984, 7.5, 3.8], [1985, 7.2, 3.0]].map(([year, u, pi]) => ({year, u, pi}));

// 1.4 §6.5: disinflation from piStart to piEnd in n equal yearly steps, delivered as announced. Expected inflation is
// c × announced + (1 − c) × last year's; gap x = (pi − pe)/lam. Returns the rows (t = 0..n), yearly gap, total loss, sacrifice ratio.
export function disinflation(c, n, piStart = 8, piEnd = 2, lam = 2 / 3) {
  const step = (piEnd - piStart) / n, rows = [{t: 0, pi: piStart, pe: piStart, x: 0}];
  for (let t = 1; t <= n; t++) {
    const last = rows[t - 1].pi, pi = piStart + step * t, pe = c * pi + (1 - c) * last;
    rows.push({t, pi, pe, x: (pi - pe) / lam});
  }
  const loss = -rows.reduce((s, d) => s + d.x, 0);
  return {rows, x: rows[1].x, loss, ratio: loss / (piStart - piEnd)};
}

// 1.5 §2.7 two-variable VAR(1), simulated: y = 0.5 y₋₁ − 0.5 x₋₁ + u_y, x = b1 y₋₁ + 0.8 x₋₁ + u_x, independent surprises N(0, 0.25).
// OLS equation by equation (with a constant). Returns the last quarters, the estimates and the Granger F both ways (J = 1, df n − 3).
export function varSim(seed, b1, n) {
  const g = randn(rng(seed)), burn = 50;
  let y = 0, x = 0; const Z = [], Y = [], X = [], rows = [];
  for (let t = 0; t < n + burn; t++) {
    const yN = 0.5 * y - 0.5 * x + 0.5 * g(), xN = b1 * y + 0.8 * x + 0.5 * g();
    if (t >= burn) { Z.push([y, x]); Y.push(yN); X.push(xN); rows.push({t: t - burn + 1, y: yN, x: xN}); }
    y = yN; x = xN;
  }
  const fy = olsFull(Y, Z), fx = olsFull(X, Z);
  return {rows, a: fy.b, b: fx.b, Fxy: fy.t[2] ** 2, Fyx: fx.t[1] ** 2, crit: fcrit(1, n - 3)};
}

// 1.5 §3.9: a two-variable VAR with two lags (true p = 2), and the output equation refitted with p = 1..6 lags.
// All fits use the same quarters (from t = 7 on), so they can be compared. AIC, BIC: Verbeek eqs 8.68-8.69 with K = 1 + 2p coefficients.
export function lagSim(seed, n, pmax = 6) {
  const g = randn(rng(seed)), y = [0, 0], x = [0, 0], burn = 50;
  for (let t = 2; t < n + burn + pmax; t++) {
    y.push(0.5 * y[t - 1] - 0.5 * x[t - 1] + 0.2 * y[t - 2] - 0.2 * x[t - 2] + 0.5 * g());
    x.push(0.8 * x[t - 1] + 0.1 * y[t - 2] + 0.5 * g());
  }
  const Y = y.slice(burn), X = x.slice(burn), T = n, out = [];
  for (let p = 1; p <= pmax; p++) {
    const ys = [], R = [];
    for (let t = pmax; t < n + pmax; t++) {
      ys.push(Y[t]);
      const r = [];
      for (let j = 1; j <= p; j++) r.push(Y[t - j], X[t - j]);
      R.push(r);
    }
    const b = ols(ys, R), sse = ys.reduce((s, v, i) => s + (v - b[0] - R[i].reduce((q, z, j) => q + z * b[j + 1], 0)) ** 2, 0), K = 1 + 2 * p;
    out.push({p, K, s2: sse / T, fit: Math.log(sse / T), aic: Math.log(sse / T) + 2 * K / T, bic: Math.log(sse / T) + K * Math.log(T) / T});
  }
  const best = k => out.reduce((a, o) => (o[k] < a[k] ? o : a)).p;
  return {rows: out, aic: best("aic"), bic: best("bic")};
}

// 1.5 §4: impulse responses of y = a1 y₋₁ + a2 x₋₁, x = b1 y₋₁ + b2 x₋₁ to a surprise of 1 in quarter 0 (shock 0: in y, 1: in x).
// root: largest characteristic root in absolute value, from r² − (a1 + b2) r + (a1 b2 − a2 b1) = 0 (complex roots: √(a1 b2 − a2 b1)).
export function varIrf(a1, a2, b1, b2, shock = 1, H = 24) {
  const rows = irf2([[a1, a2], [b1, b2]], [[1, 0], [0, 1]], shock, H), tr = a1 + b2, det = a1 * b2 - a2 * b1, D = tr * tr - 4 * det;
  const root = D < -1e-12 ? Math.sqrt(det) : (Math.abs(tr) + Math.sqrt(Math.max(0, D))) / 2;
  return {rows, root, low: rows.reduce((a, r) => (r.y < a.y - 1e-9 ? r : a))};
}

// 1.5 §5.6: the eight quarters of §2.4 split into past surprises. y_t = start + output's own surprises + the rate's surprises, with
// weights a1^h (own) and the impulse response psi_h (rate). parts: one row per surprise quarter s = 1..t (own and rate contribution).
export function varDecomp(t) {
  const Y = [-2, 0, 0, 1, 1, 0, -1, -1, -2], X = [-2, -1, -2, -1, 1, 1, 2, 2, 2], W = varIrf(0.5, -0.5, 0, 0.8, 1, 8).rows.map(r => r.y);
  const parts = [];
  for (let s = 1; s <= t; s++) parts.push({s, own: 0.5 ** (t - s) * (Y[s] - 0.5 * Y[s - 1] + 0.5 * X[s - 1]), rate: W[t - s] * (X[s] - 0.8 * X[s - 1])});
  const sum = k => parts.reduce((a, p) => a + p[k], 0);
  return {y: Y[t], parts, own: sum("own"), rate: sum("rate"), start: 0.5 ** t * Y[0] + W[t] * X[0]};
}

// 1.6 §2.7: structural shocks e (independent, sd about 1) mixed into VAR surprises u_y = e_y + theta e_x, u_x = phi e_y + e_x (slide 21).
// The same e's are used for every phi and theta. rhoE, rhoU: correlations of the e's and of the u's.
export function mixSim(seed, phi, theta, n = 120) {
  const g = randn(rng(seed)), rows = [];
  for (let i = 0; i < n; i++) {
    const ey = g(), ex = g();
    rows.push({ey, ex, uy: ey + theta * ex, ux: phi * ey + ex});
  }
  const c = k => rows.map(r => r[k]);
  return {rows, rhoE: corr(c("ey"), c("ex")), rhoU: corr(c("uy"), c("ux"))};
}

// 1.6 §3.8: every story (phi, theta, V{e_y}, V{e_x}) that reproduces the surprises' variances vy, vx and covariance c exactly.
// Uncorrelated shocks require (c − phi vy) = theta (vx − phi c). back: the three numbers recomputed from the story. rows: output after e_x = 1.
export function storyFit(phi, vy = 4, c = 2, vx = 4, H = 12) {
  const theta = (c - phi * vy) / (vx - phi * c), d2 = (1 - theta * phi) ** 2;
  const vey = (vy - 2 * theta * c + theta ** 2 * vx) / d2, vex = (vx - 2 * phi * c + phi ** 2 * vy) / d2;
  const back = [vey + theta ** 2 * vex, phi * vey + theta * vex, phi ** 2 * vey + vex];
  return {phi, theta, vey, vex, back, rows: irf2([[0.5, -0.5], [0, 0.8]], [[1, theta], [phi, 1]], 1, H)};
}

// 1.6 §4.8: forecast error variance of output h = 1..H quarters ahead, split into output's own shocks and policy shocks
// (slide 21; Hansen §15.22). Each shock adds its variance times the squared response of output, one term per quarter.
export function fevd(phi, theta, vey, vex, H = 12, A = [[0.5, -0.5], [0, 0.8]]) {
  const B = [[1, theta], [phi, 1]], p = irf2(A, B, 0, H).map(r => r.y), q = irf2(A, B, 1, H).map(r => r.y), rows = [];
  let own = 0, pol = 0;
  for (let h = 1; h <= H; h++) {
    own += vey * p[h - 1] ** 2; pol += vex * q[h - 1] ** 2;
    rows.push({h, own, pol, total: own + pol, share: 100 * pol / (own + pol)});
  }
  return rows;
}
