/**
 * Branched condensed formulas drawn the way textbooks print them: the main chain on one line, each branch hanging
 * below (or above) its carbon on a short bond.  CH3CH(OH)CH3  →  CH3–CH–CH3 with OH under the middle carbon.
 * Returns KaTeX source (an array of \ce cells), or null for anything that isn't a plain branched formula.
 */
const TERMINAL = /^(COOH|COO-|CHO|CONH2|COCl|CN|COOCH3|COOC2H5|NO2|SO3H)/;
const GROUP = /^(HOOC|HOCH2|HO|H2N|H3C|NC|C6H5|C2H5|CH3|CO(?![OH])|C(?:H\d?)?|N(?:H\d?)?|ONa|OK|O(?:H)?|S(?:H)?|Na|K|MgBr|MgX|Cl|Br|I|F|R'?|Ar)/;

/** The text of a balanced (...) at the start of s, and what follows it. */
function paren(s) {
  if (s[0] !== "(") return null;
  let depth = 0;
  for (let i = 0; i < s.length; i++) {
    if (s[i] === "(") depth++;
    else if (s[i] === ")" && --depth === 0) return [s.slice(1, i), s.slice(i + 1)];
  }
  return null;
}

function parse(formula) {
  let s = formula.replace(/[-–]/g, "");
  const chain = [];
  let lead = null;
  // (CH3)2CH… / (CH3)3C…: copies of a group on the first carbon.
  const p = paren(s);
  if (p) {
    const n = p[1].match(/^\d/);
    if (!n || /\(|CO/.test(p[0])) return null; // (CH3CO)2O and the like stay as written, as textbooks do
    lead = { group: p[0], n: Number(n[0]) };
    s = p[1].slice(1);
  }
  while (s) {
    const t = s.match(TERMINAL) ?? s.match(GROUP);
    if (!t) return null;
    // C6H5 and C2H5 are whole groups; a bare "C" followed by digits (C2H5) is caught above.
    const unit = { text: t[1], up: [], down: [] };
    s = s.slice(t[1].length);
    // Branches straight after this atom: CH(OH), C(CH3)2, CH(CH3)(Br).
    for (let b = paren(s); b; b = paren(s)) {
      const [inner, rest] = b;
      if (/^(CH2|CHOH|CH2CH2)$/.test(inner)) return null; // a repeat unit, (CH2)4, not a branch
      const count = rest.match(/^(\d)/);
      s = count ? rest.slice(1) : rest;
      for (let k = 0; k < (count ? Number(count[1]) : 1); k++) (unit.down.length <= unit.up.length ? unit.down : unit.up).push(inner);
    }
    chain.push(unit);
  }
  if (!chain.length) return null;
  // A last carbon with three groups, C(CH3)3: one continues the chain, the others go above and below.
  const last = chain[chain.length - 1];
  if (last.down.length + last.up.length === 3) chain.push({ text: last.down.pop(), up: [], down: [] });
  if (lead) {
    const first = chain[0];
    const rest = Array.from({ length: lead.n - 1 }, () => lead.group);
    for (const g of rest) (first.down.length <= first.up.length ? first.down : first.up).push(g);
    chain.unshift({ text: lead.group, up: [], down: [] });
  }
  // CH2OH, CH2Br, CHO-like ends: a plain last atom joins the unbranched carbon before it, the usual way to write it.
  const end = chain[chain.length - 1], before = chain[chain.length - 2];
  if (before && !before.up.length && !before.down.length && !end.up.length && !end.down.length && /^C/.test(before.text) && /^(OH|Br|Cl|I|F|NH2|ONa|CN)$/.test(end.text)) {
    before.text += end.text;
    chain.pop();
  }
  if (!chain.some((u) => u.up.length || u.down.length)) return null;
  if (chain.some((u) => u.up.length > 1 || u.down.length > 1)) return null;
  return chain;
}

const ce = (t) => (t ? `\\ce{${t}}` : "");
// Bonds are drawn lines sized to reach the atoms on each side (a typed "-" or "|" left gaps).
const HBOND = "\\rule[0.27em]{0.9em}{0.06em}";
const VBOND = "\\rule[-0.1em]{0.06em}{0.8em}";
// Branches hang centred on their atom without widening its column, so the chain bonds still reach it.
const clap = (t) => (t ? `\\mathclap{${t}}` : "");

export function condensed(formula) {
  const f = formula.trim();
  // Only neutral, plain formulas: no charges, states, reaction signs, spaces or mhchem extras.
  if (!/^[A-Za-z0-9()'\-–]+$/.test(f) || !/C/.test(f) || !/\(/.test(f) || /[+^]|[-–]$|^[-–]|\)-?$/.test(f) && /[+^]|[-–]$|^[-–]/.test(f)) return null;
  const chain = parse(f);
  if (!chain) return null;
  const cols = chain.flatMap((u, i) => (i ? ["bond", u] : [u]));
  const row = (pick) => cols.map((c) => (c === "bond" ? "" : pick(c))).join(" & ");
  const rows = [];
  if (chain.some((u) => u.up.length)) rows.push(row((u) => clap(ce(u.up[0] ?? ""))), row((u) => (u.up.length ? VBOND : "")));
  rows.push(cols.map((c) => (c === "bond" ? HBOND : ce(c.text))).join(" & "));
  if (chain.some((u) => u.down.length)) rows.push(row((u) => (u.down.length ? VBOND : "")), row((u) => clap(ce(u.down[0] ?? ""))));
  // Column gaps are closed up after rendering (see formula.js): KaTeX has no @{} or \arraycolsep.
  // A branch on the first or last atom hangs past the array's edge: leave room for it so nothing is cut off.
  // Rough width in em: capitals and letters ~0.72em, subscript digits ~0.45em; the atom itself is about 0.7em.
  const em = (t) => [...t].reduce((n, ch) => n + (/\d/.test(ch) ? 0.45 : 0.72), 0);
  const hang = (u) => {
    const w = Math.max(0, ...[...u.up, ...u.down].map(em));
    return w ? `\\hspace{${Math.max(0, w / 2 - em(u.text) / 2 + 0.15).toFixed(2)}em}` : "";
  };
  return `{${hang(chain[0])}\\begin{array}{${cols.map(() => "c").join("")}}${rows.join(" \\\\[-3pt] ")}\\end{array}${hang(chain[chain.length - 1])}}`;
}

/** Inside LaTeX: every \ce{...} piece's branched formulas become drawn structures; the rest is left as it was. */
export function drawCondensed(latex) {
  if (!latex.includes("\\ce{") || !latex.includes("(")) return latex;
  return latex.replace(/\\ce\{((?:[^{}]|\{[^{}]*\})*)\}/g, (whole, body) => {
    // Draw the branched formula tokens as $…$ maths inside the same \ce, so arrows and + around them still work.
    let drawn = false;
    const out = body.split(/(\s+)/).map((part) => {
      const d = /\S/.test(part) ? condensed(part) : null;
      if (!d) return part;
      drawn = true;
      return `$${d}$`;
    }).join("");
    return drawn ? `\\ce{${out}}` : whole;
  });
}
