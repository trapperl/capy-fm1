// SPDX-License-Identifier: GPL-3.0-only
// web/fm1ota.js and web/fm1pkg.js against a simulated FM-1 (no hardware, no browser), with the real packages at the top
// of the repository. The simulated device is tests/install_test.py's, as a WebMIDI access object; its loader reads the
// whole package and compares every byte. Run from the repo root:  node tests/web_test.mjs
import { readFileSync } from "node:fs";
import { DELAY, Updater, pack7, unpack7 } from "../web/fm1ota.js";
import { Package, logicalImage } from "../web/fm1pkg.js";

Object.assign(DELAY, { start: 5, reply: 0, loader: 5, reboot: 5, retry: 10, poll: 30, hs: 60, idleCheck: 200, idleWrite: 200,
  waitLoader: 600, waitReboot: 600 });
const CHECK = 0xE0000000, WRITE = 0xF0000000;
let failed = 0;
const ok = (cond, what) => { console.log(`${what.padEnd(72)} ${cond ? "ok" : "FAIL"}`); if (!cond) failed++; };
const frame = (u) => { let s = 0; for (const b of u.slice(6)) s += b; return Uint8Array.from([0xF0, ...pack7([...u, ~s & 0xFF]), 0xF7]); };

class FakeFM1 {
  constructor(image, { identity = "FM-1_015", name = "FM-1", outName, after = pk.capy.product, loader = "ota-FM-1_900",
    unplugAt = 0, stallAt = 0, badAddr = false, noLoader = false } = {}) {
    Object.assign(this, { image, after, loader, unplugAt, stallAt, badAddr, noLoader, outName });
    this.served = this.bad = this.upgrades = this.written = this.messages = 0;
    this.boot(identity, name);
  }
  boot(identity, name) {
    this.unplug();
    this.identity = identity; this.todo = []; this.waiting = null;
    const input = { name, state: "connected", open: async () => {}, onmidimessage: null };
    const output = { name: this.outName || name, state: "connected", open: async () => {}, send: (d) => {
      if (output.state === "disconnected") throw new Error("InvalidStateError");
      this.messages++;
      queueMicrotask(() => { if (output.state !== "disconnected") this.rx([...d]); });
    } };
    this.outName = undefined;                   // (only the first port is numbered)
    this.port = { input, output };
  }
  unplug() { if (this.port) this.port.input.state = this.port.output.state = "disconnected"; }
  get inputs() { return new Map(this.port.input.state === "connected" ? [["i", this.port.input]] : []); }
  get outputs() { return new Map(this.port.output.state === "connected" ? [["o", this.port.output]] : []); }
  tx(data) { this.port.input.onmidimessage?.({ data }); }
  rx(d) {
    if (d.length === 10 && d[2] === 0x32) {
      const id = [...new TextEncoder().encode(this.identity)];
      return this.tx(frame([0, 0x59, 0x11, 27, 0, 0, ...id, ...Array(27 - id.length).fill(0)]));
    }
    if (d.length === 6 && d[1] === 0x22) {
      this.upgrades++;
      if (this.identity.startsWith("ota-")) {
        for (let a = 0; a < this.image.length; a += 512) this.todo.push([a, Math.min(512, this.image.length - a)]);
        if (this.badAddr) this.todo = [[this.image.length, 512]];
        this.todo.push([WRITE, 8]);
      } else this.todo = [[0, 512], [512, 512], [0x1000, 512], [CHECK, 8]];
      return this.next();
    }
    if (!this.waiting) return;
    const [addr, n] = this.waiting, u = unpack7(d.slice(1, -1)), fin = addr >= CHECK;
    const want = fin ? [...new TextEncoder().encode("success"), 0] : this.image.subarray(addr, addr + n);
    let sum = 0;
    for (let i = 6; i < 14 + n; i++) sum += u[i];
    if (u.length !== 15 + n || (~sum & 0xFF) !== u[14 + n] || want.some((b, i) => u[14 + i] !== b)) this.bad++;
    else if (!fin && this.identity.startsWith("ota-")) this.written += n;
    this.waiting = null;
    this.served++;
    if (this.served === this.unplugAt) return this.unplug();
    if (this.served === this.stallAt) return;
    if (addr === CHECK) setTimeout(() => (this.noLoader ? this.unplug() : this.boot(this.loader, "Felucca Update")), 2);
    else if (addr === WRITE) setTimeout(() => this.boot(this.after, "Felucca"), 2);
    else this.next();
  }
  next() {
    const [a, n] = this.waiting = this.todo.shift();
    this.tx(frame([0, 0x59, 0x30, 8, 0, 0, 0, a & 255, a >>> 8 & 255, a >>> 16 & 255, a >>> 24, n & 255, n >> 8, 0]));
  }
}

async function run(dev, image, product = pk.capy.product) {
  const steps = [];
  try { return { id: await new Updater(dev).install(image, product, (k, a) => steps.push([k, a])), steps }; }
  catch (e) { return { code: e.code || String(e), detail: e.detail, steps }; }
}

const pk = {};
for (const name of ["capy", "dino", "robo"]) {
  const raw = new Uint8Array(readFileSync(new URL(`../${name}.fwsc`, import.meta.url)));
  const p = new Package(raw);
  pk[name] = { raw, image: logicalImage(raw), product: p.product };
  ok(/^FM-1_96\d$/.test(p.product), `${name}.fwsc: a sound package, ${p.product}`);
}
{
  const cut = pk.capy.raw.slice(); cut[300000] ^= 1;
  let e = null; try { new Package(cut); } catch (x) { e = x; }
  ok(e && /CRC/.test(e.message), "one flipped bit in the firmware: refused");
}
const { image, product } = pk.capy, n = image.length;
const good = (r, d) => r.id === product && d.bad === 0 && d.written === n;
const tests = [
  ["M-VAVE's firmware -> loader -> Capy, every byte served", { }, (r, d) => good(r, d) && d.upgrades === 2 && r.steps.some(([k, a]) => k === "write" && a === 100)],
  ["Capy -> Capy (an update; its port is called Felucca)", { identity: "FM-1_960", name: "Felucca" }, good],
  ["another community firmware (port Clipper)", { identity: "FM-1_901", name: "Clipper" }, good],
  ["the USB rescue (FM-1_000)", { identity: "FM-1_000", name: "Felucca" }, good],
  ["Windows' numbered ports (FM-1 1 / FM-1 2)", { name: "FM-1 1", outName: "FM-1 2" }, good],
  ["already in update mode: finishes the write", { identity: "ota-FM-1_900", name: "Felucca Update" }, (r, d) => good(r, d) && d.upgrades === 1],
  ["other gear is never sent anything", { name: "IAC Driver Bus 1" }, (r, d) => r.code === "notfound" && d.messages === 0],
  ["an SMK-37: refused, no update started", { identity: "SMK-37 Pro_016", name: "SMK-37 Pro" }, (r, d) => r.code === "model" && d.upgrades === 0],
  ["M-VAVE's own update loader: refused, no update started", { identity: "ota-FM-1_015", name: "FM-1 Update" }, (r, d) => r.code === "foreign" && d.upgrades === 0],
  ["unplugged while checking: nothing written", { unplugAt: 2 }, (r, d) => r.code === "unchanged" && d.written === 0],
  ["stops answering while checking: nothing written", { stallAt: 2 }, (r, d) => r.code === "unchanged" && d.written === 0],
  ["the loader never comes up", { noLoader: true }, (r) => r.code === "noloader"],
  ["unplugged while writing", { unplugAt: 100 }, (r) => r.code === "lost"],
  ["stops answering while writing", { stallAt: 100 }, (r) => r.code === "stopped"],
  ["a read past the package", { identity: "ota-FM-1_900", name: "Felucca Update", badAddr: true }, (r) => r.code === "badreq"],
  ["another version after the restart", { after: "FM-1_015" }, (r) => r.code === "mismatch" && r.detail === "FM-1_015"],
];
await Promise.all(tests.map(async ([what, opt, check]) => {
  const dev = new FakeFM1(image, opt), r = await run(dev, image);
  ok(check(r, dev), what + (check(r, dev) ? "" : ` (${r.id || r.code}, bad ${dev.bad}, written ${dev.written}/${n})`));
}));
{
  const dev = new FakeFM1(image, { unplugAt: 100 });
  const first = await run(dev, image);
  dev.unplugAt = 0; dev.written = 0;
  dev.boot("ota-FM-1_900", "Felucca Update");
  ok(first.code === "lost" && good(await run(dev, image), dev), "unplugged while writing, plugged in, Install again: finished");
}
console.log(failed ? `${failed} FAILED` : "web installer tests passed");
process.exit(failed ? 1 : 0);
