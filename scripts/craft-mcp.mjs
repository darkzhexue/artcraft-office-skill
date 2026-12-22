#!/usr/bin/env node
// craft-mcp.mjs — call any ArtCraft Craft app's MCP tools from the shell.
//
// The ArtCraft Craft apps each expose an MCP server (`<app>-cli mcp`) with
// 16..330 tools. ZCode can only have a handful registered at once, so this is
// the escape hatch: spawn the server on demand and drive one tool call, a batch,
// or an interactive pipe.
//
// For the four office apps (WordCraft/DeckCraft/GridCraft/PdfCraft):
//   WordCraft needs: --arg --headless --arg --automation-read-root=DIR --arg --automation-write-root=DIR
//   DeckCraft/PdfCraft accept the two root args; GridCraft plain `mcp` is headless (no --headless flag).
//
//   node craft-mcp.mjs <app> tools                     list every tool
//   node craft-mcp.mjs <app> call <tool> '<json>'      call one tool
//   node craft-mcp.mjs <app> run <file.jsonl>          batch: one call per line
//
// Each line of a batch file is {"tool": "...", "args": {...}}  (or {"method": ...,
// "params": ...} as the raw MCP form). Image results are written next to the
// batch file as <tool>-<n>.png unless the line sets {"out": "path.png"}.
//
// Flags:
//   --arg k=v        extra args for the mcp subcommand (repeatable), e.g.
//                    --arg --headless   --arg --automation-read-root=C:/in   --arg --automation-write-root=C:/out
//   --timeout ms     per-call timeout (default 120000)
//   --raw            print the whole JSON-RPC result, not just the text block
//   --quiet          only print errors
//
// Apps: fig deck film grid light pdf photo vector word
import { spawn } from 'node:child_process';
import { readFileSync, writeFileSync, existsSync } from 'node:fs';
import { resolve, join, dirname } from 'node:path';

const APPS = {
  fig: ['FigCraft', 'figcraft'],
  deck: ['DeckCraft', 'deckcraft'],
  film: ['FilmCraft', 'filmcraft'],
  grid: ['GridCraft', 'gridcraft'],
  light: ['LightCraft', 'lightcraft'],
  pdf: ['PdfCraft', 'pdfcraft'],
  photo: ['PhotoCraft', 'photocraft'],
  vector: ['VectorCraft', 'vectorcraft'],
  word: ['WordCraft', 'wordcraft'],
};

const argv = process.argv.slice(2);
const flags = { extra: [] };
const pos = [];
for (let i = 0; i < argv.length; i++) {
  const a = argv[i];
  if (a === '--arg') { flags.extra.push(argv[++i]); }
  else if (a === '--timeout') { flags.timeout = Number(argv[++i]); }
  else if (a === '--raw') { flags.raw = true; }
  else if (a === '--quiet') { flags.quiet = true; }
  else pos.push(a);
}
const [app, sub, ...rest] = pos;

const usage = () => {
  console.error(readFileSync(new URL(import.meta.url), 'utf8')
    .split('\n').slice(2, 24).map(l => l.replace(/^\/\/ ?/, '')).join('\n'));
  process.exit(2);
};
if (!app || !APPS[app]) { console.error(`unknown app: ${app ?? '(none)'}\napps: ${Object.keys(APPS).join(' ')}`); usage(); }

const [dir, exe] = APPS[app];
const candidates = [
  process.env.CRAFT_BIN,
  process.env.LOCALAPPDATA && `${process.env.LOCALAPPDATA}/Programs/ArtCraft/${dir}/${exe}-cli.exe`,
  `C:/Program Files/${dir}/${exe}-cli.exe`,
  `C:/Program Files/ArtCraft/${dir}/${exe}-cli.exe`,
].filter(Boolean);
const BIN = candidates.find(p => existsSync(p));
if (!BIN) { console.error(`not installed; tried:\n  ${candidates.join('\n  ')}`); process.exit(2); }

/** One MCP session: spawn, initialize, then call tools until closed. */
async function session(mcpArgs, fn) {
  const p = spawn(BIN, ['mcp', ...mcpArgs], { stdio: ['pipe', 'pipe', 'pipe'] });
  let buf = '';
  const pending = new Map();
  let stderr = '';
  p.stderr.on('data', d => { stderr += d.toString(); });
  p.stdout.on('data', d => {
    buf += d.toString();
    let i;
    while ((i = buf.indexOf('\n')) >= 0) {
      const line = buf.slice(0, i).trim(); buf = buf.slice(i + 1);
      if (!line) continue;
      let m; try { m = JSON.parse(line); } catch { continue; }
      if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); }
    }
  });
  let id = 0;
  const rpc = (method, params, timeout = flags.timeout || 120000) => new Promise((res, rej) => {
    const rid = ++id;
    const t = setTimeout(() => { pending.delete(rid); rej(new Error(`timeout ${timeout}ms on ${method}`)); }, timeout);
    pending.set(rid, m => { clearTimeout(t); res(m); });
    p.stdin.write(JSON.stringify({ jsonrpc: '2.0', id: rid, method, params }) + '\n');
  });
  const fail = new Promise((_, rej) => {
    p.on('error', e => rej(new Error(`spawn failed: ${e.message}`)));
    p.on('close', c => { if (pending.size) rej(new Error(`server exited (code ${c})${stderr ? ': ' + stderr.trim() : ''}`)); });
  });
  await Promise.race([
    rpc('initialize', { protocolVersion: '2024-11-05', capabilities: {}, clientInfo: { name: 'craft-mcp', version: '1' } }, 60000),
    fail,
  ]);
  p.stdin.write(JSON.stringify({ jsonrpc: '2.0', method: 'notifications/initialized' }) + '\n');
  try { return await fn(rpc); }
  finally {
    // Closing stdin makes the server see EOF and exit on its own; on Windows a
    // bare kill() can leave the child holding files open (which then blocks the
    // directory from being deleted).
    try { p.stdin.end(); } catch {}
    const hard = setTimeout(() => { try { p.kill('SIGKILL'); } catch {} }, 1500);
    p.once('close', () => clearTimeout(hard));
    try { p.kill(); } catch {}
  }
}

const unwrap = r => {
  const c = r?.result?.content;
  if (!Array.isArray(c)) return { text: '', images: [], raw: r?.result ?? r };
  return {
    text: c.filter(x => x.type === 'text').map(x => x.text).join('\n'),
    images: c.filter(x => x.type === 'image'),
    raw: r.result,
  };
};

const callTool = async (rpc, name, args) => {
  const r = await rpc('tools/call', { name, arguments: args || {} });
  if (r.error) throw new Error(`${name}: ${JSON.stringify(r.error)}`);
  if (r.result?.isError) throw new Error(`${name}: ${unwrap(r).text}`);
  return unwrap(r);
};

const saveImages = (images, outBase) => {
  const wrote = [];
  images.forEach((img, i) => {
    const path = images.length === 1 ? outBase : outBase.replace(/\.png$/i, `-${i + 1}.png`);
    writeFileSync(resolve(path), Buffer.from(img.data, 'base64'));
    wrote.push(path);
  });
  return wrote;
};

try {
  if (sub === 'tools' || sub === 'list') {
    await session(flags.extra, async rpc => {
      const r = await rpc('tools/list', {});
      const tools = r.result?.tools || [];
      if (flags.raw) return console.log(JSON.stringify(tools, null, 2));
      for (const t of tools) console.log(`${t.name}\t${(t.description || '').split('\n')[0].slice(0, 110)}`);
      console.error(`\n${tools.length} tools`);
    });
  } else if (sub === 'call') {
    const [tool, jsonArg] = rest;
    if (!tool) usage();
    const args = jsonArg ? JSON.parse(jsonArg) : {};
    await session(flags.extra, async rpc => {
      const r = await callTool(rpc, tool, args);
      if (!flags.quiet) console.log(flags.raw ? JSON.stringify(r.raw, null, 2) : r.text);
      if (r.images.length) {
        const base = resolve(args.out || `${tool}.png`);
        const wrote = saveImages(r.images, base);
        console.error(`wrote ${wrote.join(', ')}`);
      }
    });
  } else if (sub === 'run' || sub === 'script') {
    const file = rest[0];
    if (!file) usage();
    const dir0 = dirname(resolve(file));
    const lines = readFileSync(file, 'utf8').split('\n').map(l => l.trim())
      .filter(l => l && !l.startsWith('#')).map(l => JSON.parse(l));
    await session(flags.extra, async rpc => {
      let n = 0;
      for (const step of lines) {
        n++;
        const tool = step.tool ?? step.method;
        const args = step.args ?? step.params ?? {};
        try {
          const r = await callTool(rpc, tool, args);
          if (!flags.quiet) console.log(`[${n}] ${tool} => ${r.text.split('\n')[0].slice(0, 200)}`);
          if (r.images.length) {
            const wrote = saveImages(r.images, resolve(step.out || join(dir0, `${tool}.png`)));
            console.error(`[${n}] wrote ${wrote.join(', ')}`);
          }
        } catch (e) {
          console.error(`[${n}] ${tool} FAILED: ${e.message}`);
          if (!step.keepGoing) process.exit(1);
        }
      }
    });
  } else usage();
} catch (e) {
  console.error('error: ' + e.message);
  process.exit(1);
}
