// usage (from tools/publications/map): npm install && node embed.mjs passages.json .
// Embeds passages with all-MiniLM-L6-v2 (q8, same weights the browser loads), projects to 3D with UMAP,
// and precomputes nearest passages for the sample questions.
import fs from 'fs';
import { pipeline } from '@huggingface/transformers';
import { UMAP } from 'umap-js';

const [, , IN, OUT] = process.argv;
const P = JSON.parse(fs.readFileSync(IN, 'utf8'));
const MODEL = 'Xenova/all-MiniLM-L6-v2';
const extract = await pipeline('feature-extraction', MODEL, { dtype: 'q8' });
const DIM = 384;

async function embed(texts) {
  const out = await extract(texts, { pooling: 'mean', normalize: true });
  return out.tolist();
}
const E = [];
const B = 32;
for (let i = 0; i < P.length; i += B) {
  const batch = P.slice(i, i + B).map((p) => p.text);
  E.push(...(await embed(batch)));
  if ((i / B) % 20 === 0) console.error(`embedded ${i + batch.length}/${P.length}`);
}

// --- UMAP to 3D (cosine on normalized vectors) ---
let seed = 42;
const rand = () => ((seed = (seed * 1664525 + 1013904223) % 4294967296) / 4294967296);
const umap = new UMAP({ nComponents: 3, nNeighbors: 15, minDist: 0.12, spread: 1.0, random: rand,
  distanceFn: (a, b) => { let d = 0; for (let k = 0; k < a.length; k++) d += a[k] * b[k]; return 1 - d; } });
console.error('umap…');
const Y = umap.fit(E);
// center & scale to unit radius (99th percentile)
const c = [0, 1, 2].map((k) => Y.reduce((s, y) => s + y[k], 0) / Y.length);
const r = Y.map((y) => Math.hypot(y[0] - c[0], y[1] - c[1], y[2] - c[2])).sort((a, b) => a - b);
const R = r[Math.floor(r.length * 0.99)];
const XYZ = Y.map((y) => y.map((v, k) => +((v - c[k]) / R).toFixed(3)));

// --- int8 embeddings for in-browser live questions ---
let mx = 0; for (const e of E) for (const v of e) mx = Math.max(mx, Math.abs(v));
const scale = 127 / mx;
const q = new Int8Array(E.length * DIM);
E.forEach((e, i) => e.forEach((v, k) => { q[i * DIM + k] = Math.round(v * scale); }));
fs.writeFileSync(`${OUT}/publications-map.emb`, Buffer.from(q.buffer));

// --- sample questions ---
const QUESTIONS = [
  'LLMs that configure networks or write verified code',
  'Packet processing at 100+ Gbps on commodity servers',
  'Offloading to SmartNICs and RDMA',
  'Efficient LLM inference on GPUs',
  'Finding bugs in SDN controller programs',
  'Preventing failures in deployed distributed systems',
  'Cutting the energy use of networks and datacenters',
  'Peer-to-peer data dissemination with overlays',
];
const QE = await embed(QUESTIONS);
const questions = QUESTIONS.map((text, j) => {
  const s = E.map((e, i) => [i, e.reduce((acc, v, k) => acc + v * QE[j][k], 0)]).sort((a, b) => b[1] - a[1]);
  return { q: text, hits: s.slice(0, 60).map(([i, v]) => [i, +v.toFixed(3)]) };
});

const snip = (t, n = 300) => { t = t.replace(/\s+/g, ' ').trim(); return t.length <= n ? t : t.slice(0, n).replace(/\s+\S*$/, '') + '…'; };
fs.writeFileSync(`${OUT}/map-core.json`, JSON.stringify({ model: MODEL, dim: DIM, scale, xyz: XYZ, questions,
  pid: P.map((p) => p.pid), snip: P.map((p) => snip(p.text)) }));
console.error('done', E.length, 'passages');
