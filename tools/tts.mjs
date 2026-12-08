// Erzeugt natürliche Audiodateien (Azure Neural TTS) für alle Sätze und Wörter in lessons.json.
// Läuft als GitHub Action. Braucht die Secrets AZURE_SPEECH_KEY und AZURE_SPEECH_REGION.
// Bereits mit Azure erzeugte Dateien werden übersprungen; Piper-Dateien werden durch Azure ersetzt.
import fs from "node:fs";
import crypto from "node:crypto";

const KEY = process.env.AZURE_SPEECH_KEY, REGION = process.env.AZURE_SPEECH_REGION;
if (!KEY || !REGION) { console.log("Kein AZURE_SPEECH_KEY/AZURE_SPEECH_REGION gesetzt, nichts zu tun."); process.exit(0); }

const D = JSON.parse(fs.readFileSync("lessons.json", "utf8"));
const V = D.voices, def = V.default;
const normWord = w => w.replace(/[!?.,…]/g, "").trim();
const lineText = l => l.t.map(p => p[0]).join(" ");

const items = new Map(); // "voice|text" -> {voice, text}
const add = (voice, text) => { text = text.trim(); if (text) items.set(voice + "|" + text, {voice, text}); };
for (const l of D.lessons) {
  for (const ln of l.lines) {
    add(V.speakers[ln.who] || def, lineText(ln));
    for (const p of ln.t) add(def, normWord(p[0]));
  }
  for (const c of l.chunks) add(def, c[0]);
  for (const w of l.words || []) add(def, w[0]);
  for (const q of l.qa || []) { add(V.speakers[q.who] || def, q.q); add(V.speakers.Semyon || def, q.a); }
}
for (const g of D.sounds || []) for (const w of g.words) add(def, w[0]);
if (fs.existsSync("texts.json")) for (const x of JSON.parse(fs.readFileSync("texts.json", "utf8")).texts) { for (const l of x.lines || []) add(def, l[0]); if (x.kind === "medr") add(def, x.model); }
if (fs.existsSync("drills.json")) {
  const R = JSON.parse(fs.readFileSync("drills.json", "utf8")), me = V.speakers.Semyon || def;
  for (const it of R.cases.items) add(def, it.full);
  for (const it of R.aspect.items) { add(def, it.full); add(def, it.ipf); add(def, it.pf); }
  for (const L of Object.values(R.phrases || {})) for (const x of L) add(def, x[0]);
  for (const g of R.sounds) for (const pr of g.pairs) for (const w of pr.slice(0, 2)) { add(def, w); add(me, w); }
}
if (fs.existsSync("vocab.json")) for (const pk of JSON.parse(fs.readFileSync("vocab.json", "utf8")).packs) for (const w of pk.words) { add(def, w[0]); add(def, w[3]); const m = /pf\.: ([^;]+)/.exec(w[5] || ""); if (m) add(def, m[1].trim()); }

const idxPath = "audio/index.json";
fs.mkdirSync("audio", {recursive: true});
const index = fs.existsSync(idxPath) ? JSON.parse(fs.readFileSync(idxPath, "utf8")) : {};
const esc = s => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
const sleep = ms => new Promise(r => setTimeout(r, ms));
let made = 0, chars = 0;

for (const [key, {voice, text}] of items) {
  const file = crypto.createHash("sha1").update(key).digest("hex").slice(0, 14) + ".mp3";
  if (index[key] === file && fs.existsSync("audio/" + file)) continue;
  const ssml = `<speak version="1.0" xml:lang="pl-PL"><voice name="${voice}">${esc(text)}</voice></speak>`;
  for (let attempt = 0; ; attempt++) {
    const r = await fetch(`https://${REGION}.tts.speech.microsoft.com/cognitiveservices/v1`, {
      method: "POST",
      headers: {"Ocp-Apim-Subscription-Key": KEY, "Content-Type": "application/ssml+xml", "X-Microsoft-OutputFormat": "audio-24khz-48kbitrate-mono-mp3", "User-Agent": "polski-app"},
      body: ssml
    });
    if (r.ok) { fs.writeFileSync("audio/" + file, Buffer.from(await r.arrayBuffer())); break; }
    if ((r.status === 429 || r.status >= 500) && attempt < 6) { await sleep(3000 * (attempt + 1)); continue; }
    console.error("Fehler", r.status, await r.text(), "bei", key);
    fs.writeFileSync(idxPath, JSON.stringify(index, null, 0));
    process.exit(1);
  }
  index[key] = file; made++; chars += text.length;
  await sleep(400);
}
// Einträge entfernen, die es in lessons.json nicht mehr gibt
for (const k of Object.keys(index)) if (!items.has(k)) delete index[k];
fs.writeFileSync(idxPath, JSON.stringify(index, null, 0));
console.log(`Neu erzeugt: ${made} Dateien, ${chars} Zeichen. Gesamt: ${Object.keys(index).length}.`);
