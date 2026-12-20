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
