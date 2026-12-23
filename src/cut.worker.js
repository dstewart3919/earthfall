// Runs cut.js away from the page, so breaking the planet up never holds a frame back.
import { JOBS } from './cut.js';
import { Deform, meltAt } from './deform.js';
onmessage = e => { const { id, op, arg } = e.data;
  if (op === 'state') { Deform.clear(); arg.list.forEach(c => Deform.file(c)); Deform.melted = arg.melted; Deform.extra = arg.melt ? (x, y, z) => meltAt(arg.melt, x, y, z) : null; return; } // the damage as it stands
  try { postMessage({ id, res: JOBS[op](arg) }); } catch (err) { postMessage({ id, err: String(err) }); } };
postMessage({ ready: true });
