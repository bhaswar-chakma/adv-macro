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

// 1.6 §5.2: 21 stories that fit Σ_u = (4, 2; 2, 4) exactly, phi = −1 … 1.5, each marked keep = passes the ticked sign restrictions.
export function signStories(thetaNeg, phiPos, phiMax1) {
  return Array.from({length: 21}, (_, i) => storyFit(-1 + i / 8)).map(s => ({...s,
    keep: (!thetaNeg || s.theta <= 1e-9) && (!phiPos || s.phi >= -1e-9) && (!phiMax1 || s.phi <= 1 + 1e-9)}));
}

// 1.6 §5.6: normal prior N(m0, v0) and an estimate b with variance v1 → normal posterior. Precisions (1/variance) add up;
// the mean is the precision-weighted average. w: weight on the prior.
export function normalPost(m0, v0, b, v1) {
  const p0 = 1 / v0, p1 = 1 / v1;
  return {m: (p0 * m0 + p1 * b) / (p0 + p1), v: 1 / (p0 + p1), w: p0 / (p0 + p1)};
}

// 1.7 §2: slide 31 (Christiano, Eichenbaum and Evans 1999), read off the slide's figure at each quarter 0..15, to about ±0.02.
// est: solid line, lo / hi: dashed lines. rate in points, the others in %.
export const slide31 = {
  rate: {name: "federal funds rate", unit: " points",
    est: [0.66, 0.65, 0.21, 0.09, 0.08, 0.03, 0, -0.06, -0.12, -0.09, -0.07, -0.07, -0.06, -0.04, -0.04, -0.03],
    lo: [0.48, 0.33, -0.02, -0.17, -0.17, -0.21, -0.24, -0.3, -0.31, -0.28, -0.26, -0.24, -0.21, -0.19, -0.17, -0.16],
    hi: [0.69, 0.68, 0.32, 0.24, 0.24, 0.22, 0.2, 0.13, 0.08, 0.1, 0.11, 0.11, 0.11, 0.11, 0.12, 0.12]},
  gdp: {name: "GDP", unit: "%",
    est: [0, -0.05, -0.24, -0.32, -0.35, -0.37, -0.36, -0.33, -0.29, -0.25, -0.21, -0.18, -0.15, -0.12, -0.1, -0.09],
    lo: [0, -0.14, -0.34, -0.38, -0.41, -0.42, -0.42, -0.38, -0.35, -0.32, -0.29, -0.26, -0.24, -0.22, -0.2, -0.19],
    hi: [0, 0.03, -0.08, -0.14, -0.14, -0.14, -0.13, -0.09, -0.05, -0.02, 0.02, 0.06, 0.09, 0.1, 0.11, 0.11]},
  prices: {name: "GDP deflator", unit: "%",
    est: [0, 0.02, 0.02, 0.03, 0.03, 0.01, -0.03, -0.06, -0.1, -0.14, -0.19, -0.23, -0.28, -0.32, -0.36, -0.4],
    lo: [0, -0.03, -0.05, -0.06, -0.09, -0.11, -0.15, -0.21, -0.25, -0.29, -0.32, -0.36, -0.4, -0.44, -0.49, -0.52],
    hi: [0, 0.06, 0.09, 0.11, 0.13, 0.13, 0.12, 0.11, 0.09, 0.08, 0.07, 0.07, 0.07, 0.07, 0.06, 0.05]},
  m2: {name: "M2", unit: "%",
    est: [-0.24, -0.46, -0.57, -0.59, -0.61, -0.61, -0.6, -0.59, -0.57, -0.56, -0.56, -0.58, -0.59, -0.61, -0.64, -0.67],
    lo: [-0.26, -0.48, -0.62, -0.68, -0.7, -0.7, -0.69, -0.69, -0.69, -0.69, -0.69, -0.7, -0.72, -0.74, -0.8, -0.83],
    hi: [-0.11, -0.22, -0.24, -0.19, -0.13, -0.08, -0.04, -0.02, 0.01, 0.04, 0.05, 0.06, 0.07, 0.08, 0.08, 0.08]}
};

// 1.7 §2.4: how far an estimated impulse response wanders. reps samples of n quarters from y = a1 y₋₁ + a2 x₋₁ + u_y, x = b2 x₋₁ + u_x,
// each re-estimated by least squares; response of y to u_x = 1. lo, hi: 2.5th and 97.5th percentiles; last: the last quarter up to which
// the band stays below 0 without a break from quarter 1.
export function bandSim(seed, n, reps = 200, a1 = 0.5, a2 = -0.5, b2 = 0.8, H = 16) {
  const g = randn(rng(seed)), paths = [], burn = 50;
  for (let r = 0; r < reps; r++) {
    let y = 0, x = 0; const Z = [], Y = [], X = [];
    for (let t = 0; t < n + burn; t++) {
      const yN = a1 * y + a2 * x + g(), xN = b2 * x + g();
      if (t >= burn) { Z.push([y, x]); Y.push(yN); X.push(xN); }
      y = yN; x = xN;
    }
    const p = ols(Y, Z), q = ols(X, Z);
    paths.push(irf2([[p[1], p[2]], [q[1], q[2]]], [[1, 0], [0, 1]], 1, H).map(d => d.y));
  }
  const truth = irf2([[a1, a2], [0, b2]], [[1, 0], [0, 1]], 1, H).map(d => d.y);
  const rows = truth.map((v, h) => {
    const s = paths.map(p => p[h]).sort((a, b) => a - b), q = f => { const k = f * (s.length - 1), i = Math.floor(k); return s[i] + (k - i) * ((s[i + 1] ?? s[i]) - s[i]); };
    return {h, truth: v, lo: q(0.025), hi: q(0.975)};
  });
  let last = 0; while (last < H && rows[last + 1].hi < 0) last++;
  return {rows, paths, last};
}

// 1.7 §3: money market in deviations from normal: demand m = ed − b·i, supply m = es + i → i = (ed − es)/(b + 1), m = (ed + b·es)/(b + 1).
// n quarters of independent normal shocks (sdD, sdS). slope: least squares of i on m; rule: (Vd − b·Vs)/(Vd + b²·Vs). Note: b = 2, lab: b = 3.
export function moneyMarket(seed, sdD, sdS = 3, n = 120, k = 2) {
  const g = randn(rng(seed));
  const rows = Array.from({length: n}, () => { const a = g(), b = g(), ed = sdD * a, es = sdS * b; return {ed, es, i: (ed - es) / (k + 1), m: (ed + k * es) / (k + 1), demand: Math.abs(ed) > Math.abs(es)}; });
  const mm = mean(rows.map(r => r.m)), mi = mean(rows.map(r => r.i));
  let a = 0, b = 0; for (const r of rows) { a += (r.m - mm) * (r.i - mi); b += (r.m - mm) ** 2; }
  return {rows, slope: a / b, rule: (sdD ** 2 - k * sdS ** 2) / (sdD ** 2 + k * k * sdS ** 2), icpt: mi - a / b * mm};
}

// 1.7 §3.6: the nominal rate after money growth rises for good from 5 to 8 (illustrative). r: real rate, low while prices are sticky;
// pe: expected inflation, 2 → 5 in N equal yearly steps; i = r + pe.
export function ratePath(N, T = 10) {
  const r = [2, 0.5, 0.5, 1, 1.5];
  return Array.from({length: T + 1}, (_, t) => { const rt = r[t] ?? 2, pe = Math.min(5, 2 + 3 * t / N); return {t, r: rt, pe, i: rt + pe}; });
}

// 1.7 §4: price puzzle. The bank sees news z about coming inflation and sets i = k·z + e; next quarter's prices p = z − b·i.
// n quarters, sd of z and e. slope: least squares of p on i alone; rule: k·Vz/(k²·Vz + Ve) − b.
export function pricePuzzle(seed, k, sdZ = 2, sdE = 1, b = 0.5, n = 120) {
  const g = randn(rng(seed));
  const rows = Array.from({length: n}, () => { const z = sdZ * g(), i = k * z + sdE * g(); return {z, i, p: z - b * i, hot: z > 0}; });
  const mi = mean(rows.map(r => r.i)), mp = mean(rows.map(r => r.p));
  let a = 0, c = 0; for (const r of rows) { a += (r.i - mi) * (r.p - mp); c += (r.i - mi) ** 2; }
  return {rows, slope: a / c, rule: k * sdZ ** 2 / (k * k * sdZ ** 2 + sdE ** 2) - b, icpt: mp - a / c * mi};
}

// 1.7 §4: same economy with k = 1, but the VAR holds an index c = z + w (var Vw) in place of z. Coefficient on the rate in p on (i, c):
// Vz·Vw/(Vz·Ve + Vw·(Vz + Ve)) − b, which is −b for a perfect index and Vz/(Vz + Ve) − b for a useless one.
export function noisyIndex(sdW, vz = 4, ve = 1, b = 0.5) {
  const vw = sdW ** 2;
  return vz * vw / (vz * ve + vw * (vz + ve)) - b;
}

// 1.7 §5.2: two unrelated series that wander (independent random walks, n quarters). levels, changes: their correlations.
export function wanderPair(seed, n = 80) {
  const g = randn(rng(seed * 7919 + 13)); let y = 0, m = 0; const rows = [{t: 0, y, m}];
  for (let t = 1; t <= n; t++) { y += g(); m += g(); rows.push({t, y, m}); }
  const d = k => rows.slice(1).map((r, i) => r[k] - rows[i][k]);
  return {rows, levels: corr(rows.map(r => r.y), rows.map(r => r.m)), changes: corr(d("y"), d("m"))};
}

// 1.7 §5.3: a policy shock raises the rate by 1 from its month on; output is b lower from the month after. Data are averages over
// periods of n months; the shock is equally likely in every month. rows: one per shock month; slope: average output on average rate.
export function periodTheta(n, b = -0.6) {
  const rows = Array.from({length: n}, (_, j) => ({month: j + 1, rate: (n - j) / n, out: b * (n - j - 1) / n}));
  return {rows, slope: rows.reduce((s, r) => s + r.rate * r.out, 0) / rows.reduce((s, r) => s + r.rate ** 2, 0)};
}

// 1.7 §6: output y = z − b·x, rate x = c·z + e. Variance of output from the news z (vz) and from policy shocks e (sd sdE); share of the shocks, %.
export function ruleShare(c, sdE, vz = 2.5, b = 0.5) {
  const news = (1 - b * c) ** 2 * vz, shock = b * b * sdE ** 2;
  return {news, shock, total: news + shock, share: news + shock > 1e-9 ? 100 * shock / (news + shock) : NaN};
}

// 1.8 §2.2: a two-equation model of the old kind, C = c0 + mpc·Y, I = a − b·i, Y = C + I. Solution Y = (c0 + a − b·i)/(1 − mpc).
export function smallModel(i, c0 = 20, mpc = 0.6, a = 30, b = 2) {
  const I = a - b * i, Y = (c0 + I) / (1 - mpc);
  return {i, I, Y, C: c0 + mpc * Y};
}

// 1.8 §2.4: the bank removes the share k of last year's excess inflation, π_t = (1 − k)·π_{t−1}. The old formula expects φ·π_{t−1}; people who
// know the rule expect (1 − k)·π_{t−1}. gap: output gap the old model forecasts, from the Phillips curve π = πᵉ + λx.
export function ruleChange(k, phi = 0.8, pi0 = 5, lam = 2 / 3, T = 4) {
  const rows = [{t: 0, pi: pi0, formula: null, gap: 0}];
  for (let t = 1; t <= T; t++) { const last = rows[t - 1].pi, pi = (1 - k) * last, formula = phi * last; rows.push({t, pi, formula, gap: (pi - formula) / lam}); }
  return rows;
}

// 1.8 §3: E π_{t+1} = i_t − r_t (flexible prices), rule i_t = β·π_t, r_t = g·r_{t−1}. Solution π_t = M·r_t with M = 1/(β − g).
// Everything in points from normal. rows: r, inflation, rate, for a real-rate shock r0 in year 0.
export function twoRules(beta, r0 = 1, g = 0.5, T = 5) {
  const M = 1 / (beta - g);
  return Array.from({length: T + 1}, (_, t) => { const r = r0 * g ** t; return {t, r, pi: M * r, i: beta * M * r}; });
}

// 1.8 §3.9: no shock at all, inflation starts at `start` only because people expect it; then E π_{t+1} = β·π_t.
export function selfPath(beta, start = 1, T = 6) {
  return Array.from({length: T + 1}, (_, t) => ({t, pi: start * beta ** t}));
}

// 1.8 §4: the model y_t = h·y_{t−1} − b·i_{t−1} after a rate surprise, against a measured (VAR) response. y0 = 0; rate[t] is the rate in quarter t.
export function matchIrf(h, vr = [0, -0.5, -0.65, -0.65, -0.55], rate = [1, 0.8, 0.64, 0.512], b = 0.5) {
  const y = [0]; rate.forEach((i, t) => y.push(h * y[t] - b * i));
  const rows = vr.map((v, t) => ({t, model: y[t], vr: v, gap: y[t] - v}));
  return {rows, sse: rows.reduce((s, r) => s + r.gap ** 2, 0)};
}

// 1.8 §4.5: beliefs about h on a small grid. Likelihood e^(−SSE/(2σ²)) from the gaps, posterior = prior × likelihood / sum.
export function postGrid(sses, prior, sd) {
  const like = sses.map(s => Math.exp(-s / (2 * sd * sd))), prod = like.map((l, k) => l * prior[k]), sum = prod.reduce((a, b) => a + b, 0);
  return {like, prod, sum, post: prod.map(p => p / sum)};
}

// 1.8 §4.6: the same posterior by draws: draw h from the prior, keep the draw with probability = likelihood.
export function drawPost(seed, n, sses, prior, sd) {
  const u = rng(seed), {like, post} = postGrid(sses, prior, sd), drawn = prior.map(() => 0), kept = prior.map(() => 0);
  for (let k = 0; k < n; k++) { let x = u(), j = 0; while (j < prior.length - 1 && x >= prior[j]) { x -= prior[j]; j++; } drawn[j]++; if (u() < like[j]) kept[j]++; }
  const total = kept.reduce((a, b) => a + b, 0);
  return {drawn, kept, total, share: kept.map(k => total ? k / total : 0), post};
}

// 1.9 §2.5: simulated meetings. A share `known` of the variance of the bank's changes is foreseen by markets, the rest is a surprise; the bond yield
// moves by b times the surprise plus other news. The three random parts are made exactly uncorrelated, so slope on actual = b·(1 − known).
export function meetingSim(known, seed = 9, n = 60, b = 0.4, sd = 20, noise = 2) {
  const draw = randn(rng(seed)), dot = (a, c) => a.reduce((s, v, i) => s + v * c[i], 0), Z = [];
  for (let k = 0; k < 3; k++) {
    let z = Array.from({length: n}, draw); const m = z.reduce((s, v) => s + v, 0) / n; z = z.map(v => v - m);
    for (const q of Z) { const c = dot(z, q) / n; z = z.map((v, i) => v - c * q[i]); }
    const s = Math.sqrt(dot(z, z) / n); Z.push(z.map(v => v / s));
  }
  const rows = Z[0].map((_, i) => { const e = sd * Math.sqrt(known) * Z[0][i], s = sd * Math.sqrt(1 - known) * Z[1][i]; return {expected: e, surprise: s, actual: e + s, y: b * s + noise * Z[2][i]}; });
  const slope = k => { const d = rows.reduce((s, r) => s + r[k] ** 2, 0); return d > 1e-6 ? rows.reduce((s, r) => s + r[k] * r.y, 0) / d : NaN; };
  return {rows, onActual: slope("actual"), onSurprise: slope("surprise")};
}

// 1.9 §2.6: change of the yield of an n-year bond (average of expected short rates) when this year's rate is `now` higher than expected and
// the rates expected for years 2, 3, … change by `later`. Basis points.
export function pathYields(now, later, N = 5) {
  return Array.from({length: N}, (_, k) => ({n: k + 1, dy: (now + k * later) / (k + 1)}));
}

// 1.9 §3: event studies. `n` meetings with rate surprises x (sd 0.1 points); other news moves shares by sd 1% each day.
// Window of T days: Δa = al·x + the news of T days. Returns one entry per T = 1..Tmax: least-squares slope, se, band, and the points.
export function windowSim(seed = 5, al = -5, n = 100, Tmax = 25) {
  const g = randn(rng(seed));
  let x = Array.from({length: n}, () => g()); const m = mean(x); x = x.map(v => v - m);
  const s = Math.sqrt(x.reduce((q, v) => q + v * v, 0) / n); x = x.map(v => 0.1 * v / s);
  const news = x.map(() => Array.from({length: Tmax}, () => g())), sxx = x.reduce((q, v) => q + v * v, 0);
  return Array.from({length: Tmax}, (_, k) => {
    const T = k + 1, a = x.map((v, i) => al * v + news[i].slice(0, T).reduce((q, w) => q + w, 0)), ma = mean(a);
    const slope = x.reduce((q, v, i) => q + v * (a[i] - ma), 0) / sxx;
    const se = Math.sqrt(x.reduce((q, v, i) => q + (a[i] - ma - slope * v) ** 2, 0) / (n - 2) / sxx);
    return {T, slope, se, lo: slope - 1.96 * se, hi: slope + 1.96 * se, icpt: ma, rows: x.map((v, i) => ({x: v, a: a[i]}))};
  });
}

// 1.9 §3: the bank answers share prices inside the window: a = al·x + u, x = e + k·a. The simulated e and u are exactly uncorrelated with
// variances sdE², sdU², so the least-squares slope equals the rule (al·Ve + k·Vu)/(Ve + k²·Vu).
export function reactionSim(k, seed = 4, al = -5, sdE = 0.4, sdU = 2, n = 100) {
  const g = randn(rng(seed)), dot = (p, q) => p.reduce((s, v, i) => s + v * q[i], 0), unit = z => { const s = Math.sqrt(dot(z, z) / n); return z.map(v => v / s); };
  const center = z => { const m = mean(z); return z.map(v => v - m); };
  const A = unit(center(Array.from({length: n}, () => g()))); let B = center(Array.from({length: n}, () => g())); const c = dot(A, B) / n; B = unit(B.map((v, i) => v - c * A[i]));
  const rows = A.map((v, i) => { const e = sdE * v, u = sdU * B[i]; return {e, u, x: (e + k * u) / (1 - al * k), a: (u + al * e) / (1 - al * k)}; });
  return {rows, slope: dot(rows.map(r => r.x), rows.map(r => r.a)) / rows.reduce((s, r) => s + r.x ** 2, 0), rule: (al * sdE ** 2 + k * sdU ** 2) / (sdE ** 2 + k * k * sdU ** 2)};
}

// 1.9 §4: an announcement dummy. `n` days of changes in expected inflation (basis points), other news with sd `s`; on the first k days there is an
// announcement worth `beta`. One entry per k = kmin..kmax: difference of the two means (= least-squares slope), its standard error and 95% band.
export function dummySim(seed = 14, beta = 3, s = 4, n = 1305, kmin = 2, kmax = 60) {
  const g = randn(rng(seed)); let z = Array.from({length: n}, () => g()); const m = mean(z); z = z.map(v => v - m);
  const sd = Math.sqrt(z.reduce((q, v) => q + v * v, 0) / n); z = z.map(v => s * v / sd);
  return Array.from({length: kmax - kmin + 1}, (_, i) => {
    const k = kmin + i, on = z.slice(0, k).map(v => v + beta), off = z.slice(k), quiet = mean(off), ann = mean(on), slope = ann - quiet;
    const sse = on.reduce((q, v) => q + (v - ann) ** 2, 0) + off.reduce((q, v) => q + (v - quiet) ** 2, 0), se = Math.sqrt(sse / (n - 2) * (1 / k + 1 / (n - k)));
    return {k, quiet, ann, slope, se, lo: slope - 1.96 * se, hi: slope + 1.96 * se, on, off};
  });
}

// 1.10 §2: money growth moves for good. Two rules of topic 1.2: output line x = x₋₁ + target − π (money growth = π + g + Δx, velocity constant; target = μ − g) and the
// Phillips curve π = πᵉ + λx with πᵉ = c·target + (1 − c)·π₋₁ (c: how far people believe an announcement). Years 0..n, starting at rest at inflation p0.
export function storyPath(target, c = 0, n = 10, lam = 2 / 3, p0 = 2) {
  const rows = [{t: 0, pe: p0, pi: p0, x: 0}];
  for (let t = 1; t <= n; t++) {
    const q = rows[t - 1], pe = c * target + (1 - c) * q.pi, pi = (pe + lam * (q.x + target)) / (1 + lam);
    rows.push({t, pe, pi, x: q.x + target - pi});
  }
  return rows;
}

// 1.10 §3.3: start the sample in `year`, data end in 2022, break in 1999. The effect of money is `before` until 1998 and `now` from 1999 on; every year carries the same
// weight, so the estimate from the mixed sample misses `now` by (old years / all years)·(before − now). Error and money have the same spread: se = 1/√n.
export function startYear(year, before = 1, now = 0.4) {
  const n = 2023 - year, old = Math.max(0, 1999 - year), bias = old / n * (before - now), se = 1 / Math.sqrt(n);
  return {year, n, old, est: now + bias, bias, se, miss: Math.sqrt(bias * bias + se * se)};
}
// 1.10 §3.6: chance that a Chow test (K coefficients per regime, 5% level) finds a break of size d in one slope, nA and nB years; error and money have the same spread.
// Noncentral F: Poisson mixture of beta tails, noncentrality d²·(nA−1)(nB−1)/(nA+nB−2). Holds for money with exactly this spread in each period; with normally distributed money 60,000 simulated samples give 0.59 (not 0.62) at d = 1.2 and 0.93 (not 0.98) at d = 2, and the same 0.18 at 0.6 (9 and 24 years).
export function chowPower(d, nA, nB, K = 3) {
  const df = nA + nB - 2 * K, f = fcrit(K, df), h = d * d * (nA - 1) * (nB - 1) / (nA + nB - 2) / 2, x = df / (df + K * f);
  let w = Math.exp(-h), p = 0; for (let j = 0; j < 200; j++) { p += w * ibeta(df / 2, K / 2 + j, x); w *= h / (j + 1); }
  return p;
}

// 1.10 §4: the dots of slide 45, [GDP growth, inflation (GDP deflator)] in %, Portugal 1954–2022, read off the vector graph on the slide and rounded to 0.1. 67 of the 69 years are
// visible; the other two lie above the slide's top edge (about 24.5%). The slide's line for all years: 0.0617x + 7.046, R² 0.0007.
export const portugalDots = [[-8.3,2.0],[-4.1,-0.4],[-3.3,19.3],[-3.1,1.1],[-1.7,-0.3],[-1.7,6.0],[-1.3,24.2],[-0.9,3.4],[-0.9,2.2],[0.1,18.5],[0.3,1.7],[0.8,4.2],[0.8,3.3],[0.8,0.7],[0.9,21.3],[1.3,19.1],[1.5,1.9],[1.6,3.2],[1.7,18.0],[1.7,10.3],[1.7,0.6],[1.8,2.0],[1.8,6.4],[1.8,2.4],[1.9,3.7],[2.0,1.7],[2.3,4.6],[2.4,5.4],[2.5,17.3],[2.5,2.9],[2.7,1.7],[2.8,1.7],[2.9,1.8],[2.9,11.3],[2.9,4.1],[3.1,18.2],[3.4,19.5],[3.5,2.4],[3.5,2.5],[3.5,1.5],[3.5,4.3],[3.8,1.9],[3.8,3.4],[3.9,2.8],[3.9,3.4],[4.4,3.9],[4.4,0.1],[4.8,1.6],[4.8,3.8],[5.0,6.5],[5.3,0.6],[5.4,20.5],[5.4,3.1],[5.5,0.7],[5.5,1.4],[5.6,11.8],[5.7,11.5],[6.2,13.0],[6.3,9.1],[6.4,12.3],[6.7,4.4],[6.8,10.6],[6.8,22.0],[7.3,5.4],[9.5,6.3],[9.7,7.5],[10.2,1.5]];
// 1.10 §4.6: two periods of three years with slope 1 in each (inflation = expected + growth − the period's average growth). Expected inflation is D points higher in period B,
// average growth G points lower. Overall averages stay at growth 3 and inflation 10. slope = (36 − 1.5GD)/(36 + 1.5G²).
export function twoPeriods(D = 12, G = 2) {
  const rows = ["A", "B"].flatMap((p, j) => [-3, 0, 3].map(u => ({p, g: 3 + (j ? -G : G) / 2 + u, pe: 10 + (j ? D : -D) / 2, pi: 10 + (j ? D : -D) / 2 + u})));
  const sxy = rows.reduce((s, r) => s + (r.g - 3) * (r.pi - 10), 0), sxx = rows.reduce((s, r) => s + (r.g - 3) ** 2, 0), syy = rows.reduce((s, r) => s + (r.pi - 10) ** 2, 0);
  return {rows, slope: sxy / sxx, r2: sxy * sxy / sxx / syy};
}

// 2.1 §2: a café that sets its price. Demand q = D − a·p, marginal cost mc. keep: the old printed price; best: the profit-maximising price for this demand.
export function cafe(D, price = 4, a = 20, mc = 2) {
  const at = p => ({p, q: D - a * p, profit: (p - mc) * (D - a * p)}), keep = at(price), best = at(D / (2 * a) + mc / 2);
  return {keep, best, loss: best.profit - keep.profit};
}
// 2.1 §2.9: money rises by m log points for good in quarter 1; a price that may change goes straight to the new level. Average life of a price: N quarters.
// Taylor: one firm in N changes each quarter, in turn. Calvo: each firm changes with probability 1/N, by luck. p: price level, x = m − p: output gap.
export function staggered(N, m = 10, T = 12) {
  return Array.from({length: T + 1}, (_, t) => {
    const pT = m * Math.min(t, N) / N, pC = m * (1 - (1 - 1 / N) ** t);
    return {t, taylor: pT, calvo: pC, xTaylor: t ? m - pT : 0, xCalvo: t ? m - pC : 0};
  });
}

// 2.1 §3: the cheapest way to a basket C = (average of c^((θ−1)/θ))^(θ/(θ−1)) at the given prices (every good has the same weight).
// P: price of one unit of basket, c: amounts bought. Total bill = (number of goods) × P × C.
export function ces(prices, C, theta = 2) {
  const P = (prices.reduce((s, p) => s + p ** (1 - theta), 0) / prices.length) ** (1 / (1 - theta));
  return {P, c: prices.map(p => (p / P) ** -theta * C)};
}
// Two goods, θ = 2: the amount of good 2 that keeps the basket at C when c1 units of good 1 are bought.
export const otherGood = (c1, C) => Math.max(0, 2 * Math.sqrt(C) - Math.sqrt(c1)) ** 2;

// 2.1 §4: the best price of a firm with demand q = (p/P)^(−θ)·C and constant marginal cost mc (in euros): p* = θ/(θ − 1)·mc.
export function bestPrice(theta, mc, C = 40, P = 4) {
  const at = p => { const q = (p / P) ** -theta * C; return {p, q, profit: (p - mc) * q}; }, markup = theta / (theta - 1);
  return {markup, at, best: at(markup * mc)};
}

// 2.2 §2: life of a price under Calvo. w = chance to keep the price. alive: chance that a price set now is still in force in quarter n (n = 1 is the quarter
// it is set); ends: chance that n is its last quarter. mean 1/(1 − w); half: the first quarter after which at least half of all new prices are gone.
export function priceLife(w, N = 20) {
  const rows = Array.from({length: N}, (_, i) => ({n: i + 1, alive: w ** i, ends: w ** i * (1 - w)}));
  let half = 1; while (1 - w ** half < 0.5 - 1e-12) half++;
  return {rows, mean: 1 / (1 - w), half};
}
// 2.2 §2: a town of n cafés. Every price is old in quarter 0; from quarter 1 each café draws a lot each quarter and changes with chance 1 − w.
// first[i]: the quarter of café i's first new price (Infinity if none within T).
export function calvoTown(w, n = 100, T = 12, seed = 1) {
  const u = rng(seed), first = Array(n).fill(Infinity);
  for (let t = 1; t <= T; t++) for (let i = 0; i < n; i++) if (u() >= w && first[i] === Infinity) first[i] = t;
  return {first, old: Array.from({length: T + 1}, (_, t) => first.filter(f => f > t).length)};
}
// 2.2 §3: the price of a Calvo winner. mc(i): marginal cost i quarters from now; w: chance to keep the price; b: discount factor; mu: markup.
// rows: wish = mu × mc(i), weight = (1 − wb)(wb)^i; the rest after N quarters sits on the last wish. p: the weighted average of the wishes.
export function resetPrice(w, b, mc, mu = 2, N = 400) {
  const a = w * b, rows = Array.from({length: N}, (_, i) => ({i, wish: mu * mc(i), weight: (1 - a) * a ** i}));
  return {rows, p: rows.reduce((s, r) => s + r.weight * r.wish, 0) + a ** N * mu * mc(N)};
}

// New Keynesian Phillips curve solved backwards. w: chance to keep the price, b: discount factor, cost: real marginal cost (% from normal) in quarters 0, 1, …; normal afterwards.
export function nkpcPath(w, b, cost) {
  const k = (1 - w) * (1 - w * b) / w, pi = [...cost, 0];
  for (let i = cost.length - 1; i >= 0; i--) pi[i] = b * pi[i + 1] + k * cost[i];
  let p = 0;
  return {k, rows: cost.map((c, i) => { p += pi[i]; return {i, cost: c, pi: pi[i], p, reset: p + w / (1 - w) * pi[i]}; })};
}

// 2.3 §2: utility with constant relative risk aversion s (σ). u: C^(1−σ)/(1−σ), or ln C for σ = 1; mu: marginal utility C^(−σ).
export const crra = {u: (c, s) => Math.abs(s - 1) < 1e-9 ? Math.log(c) : c ** (1 - s) / (1 - s), mu: (c, s) => c ** -s,
  // the certain amount that is as good as a 50:50 chance of a or b
  sure: (a, b, s) => Math.abs(s - 1) < 1e-9 ? Math.sqrt(a * b) : ((a ** (1 - s) + b ** (1 - s)) / 2) ** (1 / (1 - s))};
// 2.3 §3: two periods, incomes y1 and y2, real interest rate r, discount factor b, curvature s. Best plan: c2/c1 = (b(1 + r))^(1/s) on the lifetime budget.
export function twoPeriodPlan(y1, y2, r, b, s) {
  const ratio = (b * (1 + r)) ** (1 / s), wealth = y1 + y2 / (1 + r), c1 = wealth / (1 + ratio / (1 + r));
  return {ratio, wealth, c1, c2: ratio * c1, save: y1 - c1};
}
// 2.3 §4: a retired household with savings w, U = ln C, discount factor b, real rate r. Best plan: C = (1 - b)w for ever, so V(w) is known when b(1 + r) = 1.
// Spend c today, follow the best plan from tomorrow on. General b, r: V(w) = ln((1-b)w)/(1-b) + b ln(b(1+r))/(1-b)^2.
export function lastingWealth(w, c, b, r) {
  const V = x => Math.log((1 - b) * x) / (1 - b) + b * Math.log(b * (1 + r)) / (1 - b) ** 2, next = (1 + r) * (w - c);
  return {c, next, now: Math.log(c), later: b * V(next), sum: Math.log(c) + b * V(next), best: V(w)};
}
// 2.3 §4: what one euro is worth in goods, bonds, cash and less work. C, m = M/P in baskets, N share of time, i the rate on new bonds.
// P = 10 today and tomorrow, real wage w, other = baskets that come in without work, l1 = value of a basket tomorrow.
export function fourDoors(C, m, N, i, {P = 10, w = 16, other = 8, b = 0.8, g = 0.04, chi = 3.2, l1 = 0.1} = {}) {
  const bond = b * (1 + i) * l1 / P, lam = bond * P;
  return {goods: 1 / (C * P), bond, cash: g / (m * P) + b * l1 / P, work: chi * N / (w * P), bonds: w * N + other - C - m,
    best: {C: 1 / lam, m: g / (lam - b * l1), N: lam * w / chi}};
}
// 2.3 §5: consumption today from the Euler equation, given expected consumption tomorrow cN, bond rate i, expected inflation pe, patience b, curvature s.
export function eulerToday(cN, i, pe, b, s) {
  const r = (1 + i) / (1 + pe) - 1, g = b * (1 + r);
  return {r, g, c: cN * g ** (-1 / s)};
}
// 2.3 §6: share of time worked at real wage w. given: consumption held still; nosave: consumption = wage income. Both N0 at w0; curvature s, effort e.
export function workHours(w, s, e, {w0 = 16, N0 = 0.5} = {}) {
  const v = w / w0;
  return {given: N0 * v ** (1 / e), nosave: N0 * v ** ((1 - s) / (e + s))};
}
// 2.3 §6: cost of holding money i/(1+i), and real money demand for consumption C with log utility (weight set so that she holds 2 baskets at i = 25%, C = 10).
export function moneyDemand(C, i, b) {
  const cost = i / (1 + i);
  return {cost, m: 2 * ((C / 10) * (0.2 / cost)) ** (1 / b)};
}
// 2.4 §2: cost of one more unit. W wage per hour, Z units made per hour, P price level, mu wanted markup. wants: best price, mu x MC.
export function unitCost(W, Z, P, mu = 2) {
  const mc = W / Z;
  return {hours: 1 / Z, mc, phi: mc / P, wants: mu * mc, has: P / mc};
}
// 2.4 §3: a town with flexible prices (slide 25). Z baskets for all of the time, markup mu, curvature s, effort e. The weight of effort is set so that
// N = 0.5 and C = 10 at Z = 20, mu = 2. asks(N): real wage the households ask for when they work N and consume Z*N.
export function flexTown(Z, mu, s, e) {
  const chi = 10 / (0.5 ** e * 10 ** s), N = (Z ** (1 - s) / (chi * mu)) ** (1 / (s + e));
  return {chi, wage: Z / mu, N, Y: Z * N, asks: n => chi * n ** e * (Z * n) ** s};
}
// 2.4 §4: the hat rules of slide 26, everything in percent from normal. hatBox: a product (sum = the rule, corner = what it drops). hatPower: a power a.
export function hatBox(x, y) {
  return {sum: x + y, corner: x * y / 100, exact: x + y + x * y / 100};
}
export function hatPower(x, a) {
  return {rule: a * x, exact: 100 * ((1 + x / 100) ** a - 1)};
}
// 2.4 §5: slides 27-30, everything in percent from normal. y output, z productivity. yf = (1+eta)/(sigma+eta) z, nf = yf - z, x = y - yf, phi = eta n + sigma y - z.
export function gapCost(y, z, s, e) {
  const yf = (1 + e) / (s + e) * z, n = y - z;
  return {yf, nf: yf - z, n, x: y - yf, phi: e * n + s * y - z, gamma: s + e};
}
// 2.4 §5.6: hysteresis, our own illustration. Gap x_t given (years 1-2: -4, then 0); every year yf falls by h times last year's gap.
export function scarPath(h, gaps = [-4, -4, 0, 0, 0, 0]) {
  let yf = 0; return gaps.map((x, i) => { if (i > 0) yf += h * gaps[i - 1]; return {year: i + 1, x, yf: yf + 0, y: yf + x}; });
}
// 2.5 §2: slope of the New Keynesian Phillips curve on the output gap (slide 31), in three factors: cost per gap, today's weight, how far a lead moves the average.
export function kappa(s, e, w, b) {
  const gamma = s + e, today = 1 - w * b, move = (1 - w) / w;
  return {gamma, today, move, kt: today * move, k: gamma * today * move};
}
// 2.5 §3: the IS curve in hats (slides 33-34), percent and points per quarter. yN expected output next quarter, i rate and pe expected inflation (points from normal), s = sigma.
export function isGap(yN, i, pe, s) {
  const real = i - pe;
  return {real, y: yN - real / s};
}
// 2.5 §3: the IS curve solved forward. The real rate is `size` points away from normal in quarters from … from + len − 1; gap 0 after quarter n − 1. Works backwards.
export function isPath(size, from, len, s, n = 9) {
  const r = Array.from({length: n}, (_, t) => (t >= from && t < from + len ? size : 0)), x = Array(n).fill(0);
  for (let t = n - 1, next = 0; t >= 0; t--) { x[t] = next - r[t] / s; next = x[t]; }
  return r.map((v, t) => ({t, r: v, x: x[t] + 0}));
}

// Topic 2.5 §4: the closed New Keynesian model for ONE quarter (after it everything is normal, so all expected values are 0).
// IS x = -(1/s) i + u; Phillips curve pi = k x + e; rule i = dp pi + dx x + v. Solved for x, then pi and i follow.
export function nkOne({u = 0, e = 0, v = 0}, {dp = 1.5, dx = 0, s = 1, k = 1 / 6} = {}) {
  const x = (u - (dp * e + v) / s) / (1 + (k * dp + dx) / s), pi = k * x + e;
  return {x, pi, i: dp * pi + dx * x + v};
}

// Topic 2.6 §2: the New Keynesian model without shocks when the bank never moves its rate (i-hat = 0). Solved for the next quarter:
// pi' = (pi - k x) / b,  x' = x - pi' / s.  pegPath follows the two equations from a start (x, pi).
export function pegPath(x, pi, {s = 1, k = 1 / 6, b = 1} = {}, T = 8) {
  const out = [];
  for (let t = 0; t <= T; t++) { out.push({t, x, pi}); pi = (pi - k * x) / b; x = x - pi / s; }
  return out;
}
// the two eigenvalues: roots of r^2 - (1 + k/(s b) + 1/b) r + 1/b = 0, smaller one first
export function pegRoots({s = 1, k = 1 / 6, b = 1} = {}) {
  const tr = 1 + k / (s * b) + 1 / b, d = Math.sqrt(Math.max(0, tr * tr - 4 / b));
  return [(tr - d) / 2, (tr + d) / 2];
}
// rumours that come at random: two thirds of last quarter's inflation is left, plus a new rumour of standard deviation sd; the gap is twice inflation
export function sunspot(seed, sd, n = 40) {
  const z = randn(rng(seed)), out = [];
  for (let t = 0, pi = 0; t < n; t++) { const e = sd * z(); pi = 2 / 3 * pi + e; out.push({t, e, pi, x: 2 * pi}); }
  return out;
}

// Topic 2.6 §3: the same model without shocks, but the bank follows i-hat = d pi + dx x. Solved for the next quarter:
// pi' = (pi - k x) / b,  x' = x + (d pi + dx x - pi') / s.
export function rulePath(x, pi, {d = 1.5, dx = 0, s = 1, k = 1 / 6, b = 1} = {}, T = 8) {
  const out = [];
  for (let t = 0; t <= T; t++) { out.push({t, x, pi, i: d * pi + dx * x}); const n = (pi - k * x) / b; x = x + (d * pi + dx * x - n) / s; pi = n; }
  return out;
}
// the two eigenvalues: roots of r^2 - sum r + prod = 0. wave: they are complex, and `size` holds their common size; otherwise the roots, smaller one first
export function ruleRoots({d = 1.5, dx = 0, s = 1, k = 1 / 6, b = 1} = {}) {
  const sum = 1 + dx / s + k / (s * b) + 1 / b, prod = (1 + (dx + k * d) / s) / b, disc = sum * sum - 4 * prod, wave = disc < -1e-12, q = Math.sqrt(Math.max(0, disc));
  return {sum, prod, wave, size: wave ? [Math.sqrt(prod), Math.sqrt(prod)] : [(sum - q) / 2, (sum + q) / 2]};
}

// Topic 2.7: the closed New Keynesian model after ONE shock that fades: next quarter it is rho times as large, and people know it.
// Guess: everything is a fixed multiple of the shock, so E x' = rho x and E pi' = rho pi. v: policy, u: demand, e: cost shock (one at a time or together).
// IS s(1-rho)x = s u - v - (d - rho)pi;  Phillips curve (1 - b rho)pi = k x + e;  rule i = d pi + v;  real rate r = i - rho pi.
export function nkFade({v = 0, u = 0, e = 0}, {rho = 0.5, d = 1.5, s = 1, k = 1 / 6, b = 1} = {}, T = 12) {
  const D = s * (1 - rho) * (1 - b * rho) + k * (d - rho);
  const x0 = ((1 - b * rho) * (s * u - v) - (d - rho) * e) / D, p0 = (k * x0 + e) / (1 - b * rho), i0 = d * p0 + v, out = [];
  for (let t = 0; t <= T; t++) { const f = rho ** t; out.push({t, shock: f * (v || u || e), x: f * x0, pi: f * p0, i: f * i0, r: f * (i0 - rho * p0)}); }
  return out;
}
// 2.7 §4: the bank sets the path of money, not the rate. sigma = b = beta = 1, money demand m - p = x - h i, h = 1/(b i_ss).
// n = p + x is spending in euros: n = (m + h n')/(1 + h), rate i = n' - n. Prices: p' - (2 + k)p + p_(-1) = -k n, calm root s with (1 - s)^2 = k s.
// kind "once": m = -size for good; "fades": m = -size rho^t; "slower": m = -size (t + 1), growth lower for good.
export function moneyTown(kind, size, {h = 4, rho = 0.5, k = 1 / 6} = {}, T = 12) {
  const s = 1 + k / 2 - Math.sqrt(k + k * k / 4), q = kind === "fades" ? rho : 1, g = kind === "slower" ? size : 0, out = [];
  const m = t => kind === "slower" ? -size * (t + 1) : -size * q ** t;
  const n = t => kind === "slower" ? -size * (t + 1 + h) : -size * q ** t / (1 + h * (1 - q));
  const P = [0];   // P[0] is the price level before quarter 0
  for (let t = 0; t <= T + 1; t++) P.push(s * P[t] + k * s * (n(t) / (1 - s * q) - g * s / (1 - s) ** 2));
  for (let t = 0; t <= T; t++) { const p = P[t + 1], i = n(t + 1) - n(t); out.push({t, m: m(t), n: n(t), p, x: n(t) - p, pi: p - P[t], i, r: i - (P[t + 2] - p)}); }
  return out;
}

// Topic 3.1 §2: the cost of one more unit when wages are paid with a loan (slide 7). i in percent for the period of the loan; phi = R (W/P) / A = R * share.
export function loanCost(W, A, P, i, mu = 2) {
  const R = 1 + i / 100, mc = R * W / A;
  return {R, hour: R * W, wage: W / A, interest: mc - W / A, mc, phi: mc / P, share: W / A / P, wants: mu * mc, left: P - mc};
}
// 3.1 §3: a town with free prices whose firms borrow the wages (slides 8-11). R gross rate, g share of output for households, xi taste shock.
// chi is set so that N = 0.5, Y = 10 at A 20, Phi 2, R = g = xi = 1. asks(n): the real wage households ask for.
export function loanTown({A = 20, Phi = 2, s = 1, e = 1, R = 1, g = 1, xi = 1} = {}) {
  const chi = 10 / (0.5 ** e * 10 ** s), Y = (xi * g ** -s * A ** (1 + e) / (chi * Phi * R)) ** (1 / (s + e));
  return {chi, wage: A / (Phi * R), Y, N: Y / A, C: g * Y, asks: n => chi * n ** e * (g * A * n) ** s / xi};
}
// 3.1 §3: equation (1) of slide 11 in percent from normal: the four parts, their sum Y, work N and the real wage w.
export function freeOutput({A = 0, g = 0, xi = 0, R = 0, s = 1, e = 1} = {}) {
  const k = 1 / (s + e), pA = k * (1 + e) * A, pg = -k * s * g, px = k * xi, pR = -k * R, Y = pA + pg + px + pR;
  return {pA, pg, px, pR, Y, N: Y - A, w: A - R};
}
// 3.1 §4: the Phillips curve with a cost channel (slide 12). Gap x against free-price output at the NORMAL rate, R gross rate, pe expected inflation.
export function pcLoan({x = 0, R = 0, pe = 0, s = 1, e = 1, k = 1 / 12, b = 1} = {}) {
  const gap = k * (s + e) * x, loan = k * R;
  return {cost: (s + e) * x + R, gap, loan, pi: b * pe + gap + loan};
}
// 3.1 §4: slide 13. Shocks today, a share rho of them is left next quarter. Yf: free-price output at the normal rate, r: flexible-price real rate,
// Y: output people buy if the real rate stays normal and next quarter's gap is 0. So Y - Yf = r / s.
export function naturalLoan({A = 0, g = 0, xi = 0, rho = 0, s = 1, e = 1} = {}) {
  const Yf = ((1 + e) * A - s * g + xi) / (s + e), d = 1 - rho, r = d * xi - s * d * Yf - s * d * g;
  return {Yf, r, Y: Yf + r / s};
}
// 3.2 §2: a policy shock v that fades by rho, when a share a of the wage bill's interest enters costs (a = 0: Part 2, a = 1: slide 12).
// Guess E(tomorrow) = rho x today: s(1-rho)x = rho pi - R, (1-b rho)pi = k(s+e)x + a k R, R = d pi + v.
export function loanFade({v = 1} = {}, {rho = 0, d = 1.5, s = 1, e = 1, k = 1 / 12, b = 1, a = 1} = {}, T = 10) {
  const K = k * (s + e), g = K - a * k * s * (1 - rho), p0 = -g * v / (s * (1 - rho) * (1 - b * rho) - K * rho + d * g);
  const R0 = d * p0 + v, x0 = (rho * p0 - R0) / (s * (1 - rho)), out = [];
  for (let t = 0; t <= T; t++) { const f = rho ** t; out.push({t, x: f * x0, pi: f * p0, R: f * R0, real: f * (R0 - rho * p0)}); }
  return out;
}
