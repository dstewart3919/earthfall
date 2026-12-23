// Hands cutting jobs to the worker and calls back with the result. If the worker cannot start (some hosts forbid it),
// the same code runs here instead, a job a frame.
import { JOBS } from './cut.js';
import { Deform } from './deform.js';
import { Fire } from './fire.js';

let worker = null, up = false, n = 0; const waiting = new Map(), local = [];
const giveUp = () => { if (worker) { worker.terminate(); worker = null; } up = false; for (const w of waiting.values()) local.push(w); waiting.clear(); };
try { worker = new Worker(new URL('./cut.worker.js', import.meta.url), { type: 'module' });
  worker.onerror = giveUp; worker.onmessage = e => { if (e.data.ready) { up = true; Cutter.where = 'worker'; return; } const w = waiting.get(e.data.id); if (!w) return; waiting.delete(e.data.id); if (e.data.err) local.push(w); else if (w.epoch === Cutter.epoch) w.cb(e.data.res); }; } catch (e) { worker = null; }
export const Cutter = {
  where: 'page', epoch: 0,
  /** op: plan, build or split (cut.js) */
  run(op, arg, cb) { const w = { op, arg, cb, epoch: this.epoch }; if (worker && up) { const id = ++n; waiting.set(id, w); worker.postMessage({ id, op, arg }); } else local.push(w); },
  /** send the damage as it stands; the jobs after this use it */
  sync() { if (worker && up) worker.postMessage({ op: 'state', arg: { list: Deform.list.map(c => ({ ...c })), melted: Deform.melted, melt: Deform.melted ? Fire.shown.slice() : null } }); },
  cancel() { this.epoch++; waiting.clear(); local.length = 0; },
  /** without a worker: one job a frame */
  tick() { const w = local.shift(); if (w && w.epoch === this.epoch) w.cb(JOBS[w.op](w.arg)); }
};
