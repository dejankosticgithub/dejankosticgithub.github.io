// re-run only the 3D projection from the stored int8 embeddings
import fs from 'fs';
import { UMAP } from 'umap-js';
const [, , DIR, NN, MD, SP] = process.argv;
const M = JSON.parse(fs.readFileSync(`${DIR}/map-core.json`, 'utf8'));
const q = new Int8Array(fs.readFileSync(`${DIR}/publications-map.emb`).buffer.slice(0));
const N = M.pid.length, d = M.dim;
const E = []; for (let i = 0; i < N; i++) { const v = Array.from(q.subarray(i * d, i * d + d), (x) => x / M.scale); const n = Math.hypot(...v); E.push(v.map((x) => x / n)); }
let seed = 42; const rand = () => ((seed = (seed * 1664525 + 1013904223) % 4294967296) / 4294967296);
const umap = new UMAP({ nComponents: 3, nNeighbors: +NN, minDist: +MD, spread: +SP, random: rand,
  distanceFn: (a, b) => { let s = 0; for (let k = 0; k < a.length; k++) s += a[k] * b[k]; return 1 - s; } });
const Y = umap.fit(E);
const c = [0, 1, 2].map((k) => Y.reduce((s, y) => s + y[k], 0) / N);
// radial rank remap: keep each point's direction, spread radii evenly through the ball (cube-root of rank)
const r = Y.map((y) => Math.hypot(y[0] - c[0], y[1] - c[1], y[2] - c[2]));
const rank = r.map((v, i) => [v, i]).sort((a, b) => a[0] - b[0]);
const rr = new Float64Array(N); rank.forEach(([, i], k) => { rr[i] = Math.pow((k + 0.5) / N, 1 / 2.2); });
M.xyz = Y.map((y, i) => y.map((v, k) => +(((v - c[k]) / (r[i] || 1)) * rr[i]).toFixed(3)));
fs.writeFileSync(`${DIR}/map-core.json`, JSON.stringify(M));
console.error('reprojected', N);
