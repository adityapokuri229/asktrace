/** Text with maths, reactions and molecules -> HTML. No framework. Needs KaTeX (with mhchem) as a peer. */
import katex from "katex";
import "katex/contrib/mhchem";
import { drawCondensed } from "./condensed.js";

const escape = (t) => String(t).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

// Drawing maths is slow and the same formulas come back often: draw each one once.
const drawn = new Map();

/** One LaTeX formula as HTML. \ce{...} works, and branched condensed formulas inside it are drawn as structures. */
export function renderFormula(latex, display = false) {
  const key = `${display ? "D" : "I"}${latex}`;
  let html = drawn.get(key);
  if (html === undefined) {
    const source = drawCondensed(latex);
    html = katex.renderToString(source, { displayMode: display, throwOnError: false, strict: "ignore" });
    // KaTeX cannot set array spacing, so the gap between atoms and bonds is closed here.
    if (source !== latex) html = html.replace(/class="arraycolsep" style="width:[^"]*"/g, 'class="arraycolsep" style="width:0.02em"');
    if (drawn.size > 5000) drawn.clear();
    drawn.set(key, html);
  }
  return html;
}

const UNITS = "V|mV|K|°C|g|kg|mg|mol|M|mM|L|mL|atm|bar|Pa|kPa|J|kJ|eV|S|A|C|F|Ω|s|min|h|cm|mm|m|nm|pm|%";
// "1.1 V" never wraps between the number and its unit, nor "≥ 5" between the sign and its number.
const TIED = new RegExp(`(\\d) (?=(?:${UNITS})(?![\\w]))|([<>=≤≥±−–]) (?=\\d)`, "g");
const GLUE = new RegExp(`^(?:\\s(?:${UNITS})(?![\\w])[).,;:]*|[)\\].,;:!?'"’”]+)`);
const PIECES = /(\{\{smiles:[^}]+\}\}|\$\$[\s\S]+?\$\$|\$[^$]+\$|\*\*(?:[^*]|\*[^*\s][^*]*?\*)+?\*\*(?!\*)|`[^`\n]+`|\*[^*\s][^*]*?[^*\s]\*|\*[^*\s]\*)/g;
const TALL = /\\(?:frac|dfrac|sqrt|int|sum|prod|lim|binom)\b/;

/** How many characters a formula shows, ignoring LaTeX commands. */
const shown = (latex) => latex.replace(/\\(?:left|right|[bB]igg?|displaystyle|textstyle|mathrm|text|operatorname)\b/g, "")
  .replace(/\\[a-zA-Z]+/g, "x").replace(/[{}^_$\s\\]/g, "").length;

function structure(body) {
  const [smiles, name = ""] = body.split("|").map((x) => x.trim());
  const label = escape(name || smiles);
  const molecule = (s, small) => `<span class="cd-molecule${small ? " cd-small" : ""}" data-smiles="${escape(s.trim())}"><code>${escape(s.trim())}</code></span>`;
  const caption = name ? `<span class="cd-name">${escape(name)}</span>` : "";
  const parts = smiles.split(">");
  if (parts.length !== 3) return `<span class="cd-structure" role="figure" aria-label="${label}">${molecule(smiles)}${caption}</span>`;
  const side = (s) => s.split(".").filter(Boolean).map((m) => molecule(m, true)).join('<span class="cd-plus">+</span>');
  const over = parts[1].trim() ? renderFormula(`\\ce{${parts[1].trim()}}`) : "";
  return `<span class="cd-structure cd-wide" role="figure" aria-label="${label}"><span class="cd-row">${side(parts[0])}<span class="cd-arrow">${over}<span aria-hidden="true">⟶</span></span>${side(parts[2])}</span>${caption}</span>`;
}

/**
 * One line of text: $maths$, $$display maths$$, {{smiles:SMILES|name}}, **bold**, *italic*, `code`. Everything else is
 * escaped, so text from users or a model is safe to insert. Call drawStructures() afterwards to draw the molecules.
 */
export function renderInline(text, { tall = false } = {}) {
  const clean = String(text).replace(/\\\(([\s\S]+?)\\\)/g, "$$$1$$").replace(/\\\[([\s\S]+?)\\\]/g, "$$$$$1$$$$");
  const pieces = clean.split(PIECES).filter(Boolean);
  let out = "";
  for (let i = 0; i < pieces.length; i++) {
    const p = pieces[i];
    if (p.startsWith("{{smiles:")) out += structure(p.slice(9, -2));
    else if (p.startsWith("$$") && p.endsWith("$$") && p.length > 4) out += `<span class="cd-display">${renderFormula(p.slice(2, -2), true)}</span>`;
    else if (p.startsWith("$") && p.endsWith("$") && p.length > 2) {
      let latex = p.slice(1, -1);
      // In a table cell, fractions and integrals are drawn full size instead of squeezed.
      if (tall && TALL.test(latex) && !/\\begin|\\ce\{/.test(latex)) latex = `\\displaystyle ${latex}`;
      // Punctuation or a unit right after a formula stays on its line.
      const next = pieces[i + 1];
      const glue = next && !/^(\$|\*|`|\{\{)/.test(next) ? next.match(GLUE)?.[0] ?? "" : "";
      if (glue) pieces[i + 1] = next.slice(glue.length);
      const reaction = /\\ce\{[^}]*(->|<=>|<-|=)/.test(latex);
      const math = renderFormula(latex) + escape(glue);
      // A long formula mid-sentence turns into a jumble on a phone, so it gets a line of its own.
      if (!reaction && shown(latex) > 30) out += `<span class="cd-line">${math}</span>`;
      else out += reaction || (glue && shown(latex) <= 24) ? `<span class="cd-keep">${math}</span>` : math;
    } else if (p.length > 4 && p.startsWith("**") && p.endsWith("**")) out += `<strong>${renderInline(p.slice(2, -2), { tall })}</strong>`;
    else if (p.length > 2 && p.startsWith("*") && p.endsWith("*")) out += `<em>${renderInline(p.slice(1, -1))}</em>`;
    else if (p.length > 2 && p.startsWith("`") && p.endsWith("`")) out += `<code>${escape(p.slice(1, -1))}</code>`;
    else out += escape(p.replace(TIED, (_, digit, sign) => `${digit ?? sign}\u00a0`));
  }
  return out;
}

/** Split a table row on |, but not on a | inside $maths$ (cell notation such as $\ce{Zn|Zn^2+}$) or written \|. */
export function splitCells(row) {
  const out = [];
  let cell = "", maths = false;
  for (let i = 0; i < row.length; i++) {
    const c = row[i];
    if (c === "\\" && row[i + 1] === "|" && !maths) { cell += "|"; i++; continue; }
    if (c === "$") maths = !maths;
    if (c === "|" && !maths) { out.push(cell.trim()); cell = ""; } else cell += c;
  }
  return [...out, cell.trim()];
}

/** Several lines: paragraphs, headings, bullet and numbered lists, and | tables |, each line drawn by renderInline. */
export function renderText(text) {
  const lines = String(text).replace(/\$\$[\s\S]+?\$\$/g, (m) => m.replace(/\n/g, " ")).split(/\n+/).map((l) => l.trim()).filter(Boolean);
  const out = [];
  let list = null, table = null;
  const flush = () => {
    if (list) out.push(`<${list.tag}>${list.items.map((x) => `<li>${renderInline(x)}</li>`).join("")}</${list.tag}>`);
    if (table) {
      const row = (cells, tag) => `<tr>${cells.map((c) => `<${tag}>${renderInline(c, { tall: true })}</${tag}>`).join("")}</tr>`;
      out.push(`<div class="cd-table"><table><thead>${row(table[0], "th")}</thead><tbody>${table.slice(1).map((r) => row(r, "td")).join("")}</tbody></table></div>`);
    }
    list = table = null;
  };
  for (const line of lines) {
    if (/^\|.*\|$/.test(line)) {
      if (list) flush();
      if (!/^\|[\s:|-]+\|$/.test(line)) (table ??= []).push(splitCells(line.slice(1, -1)));
      continue;
    }
    const item = line.match(/^([-•*]|\d+[.)])\s+(.*)$/);
    if (item) {
      const tag = /\d/.test(item[1]) ? "ol" : "ul";
      if (table || list?.tag !== tag) flush();
      (list ??= { tag, items: [] }).items.push(item[2]);
      continue;
    }
    flush();
    const head = line.match(/^#{1,4}\s+(.*)$/);
    out.push(head ? `<p><strong>${renderInline(head[1])}</strong></p>` : `<p>${renderInline(line)}</p>`);
  }
  flush();
  return `<div class="cd-text">${out.join("")}</div>`;
}
