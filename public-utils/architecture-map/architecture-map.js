/**
 * Architecture map: boxes and wires on a canvas you can pan, zoom and hover. One file, no dependencies.
 *
 *   ArchitectureMap.create(element, { layers, tabs, overview })
 *   ArchitectureMap.check(config)   ->  a list of mistakes (missing ids, overlapping boxes, text that is too long)
 *
 * See example.html for a full config.
 */
(function (root) {
  const COL = 300, ROW = 118, W = 212, H = 62; // grid step and box size, in canvas units
  const esc = (t) => String(t).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const slug = (t) => t.toLowerCase().replace(/[^\p{L}\p{N}]+/gu, "-");
  let count = 0;

  const CSS = `
.amap{--am-bg:#0c0d10;--am-ink:#ececf0;--am-mut:#8b8e99;--am-line:#1f2128;--am-dot:#33363f;--am-card:#15171c;--am-wire:#3a3d48;--am-link:#4f7cff;
position:relative;display:flex;flex-direction:column;height:100%;min-height:320px;overflow:hidden;background:var(--am-bg);color:var(--am-ink);font:14px/1.4 system-ui,sans-serif}
.amap[data-theme=light]{--am-bg:#f7f7f8;--am-ink:#111216;--am-mut:#6b6e78;--am-line:#e3e4e8;--am-dot:#c4c6ce;--am-card:#fff;--am-wire:#b9bcc6}
.amap *{box-sizing:border-box}
.amap-top{flex:none;display:flex;align-items:center;gap:16px;padding:8px 14px;border-bottom:1px solid var(--am-line)}
.amap-top b{font-size:15px;font-weight:600;white-space:nowrap}
.amap-tabs{display:flex;gap:2px;overflow-x:auto;scrollbar-width:none}
.amap button{font:500 13px system-ui,sans-serif;color:var(--am-mut);background:none;border:0;border-radius:8px;cursor:pointer}
.amap-tabs button{flex:none;height:36px;padding:0 12px}
.amap button:hover,.amap button[aria-selected=true]{color:var(--am-ink)}
.amap button[aria-selected=true]{background:var(--am-line)}
.amap button:focus-visible,.amap svg:focus-visible{outline:2px solid var(--am-link);outline-offset:-2px}
.amap svg.amap-c{flex:1;min-height:0;width:100%;cursor:grab;touch-action:none;user-select:none}
.amap svg.drag{cursor:grabbing}
.amap .wire{fill:none;stroke:var(--am-wire);stroke-width:1.5}
.amap .wire.link{stroke:var(--am-link);stroke-dasharray:6 6;opacity:.7}
.amap .node rect{fill:var(--am-card);stroke:var(--am-line)}
.amap .wire,.amap .node,.amap .lbl{transition:opacity .2s}
.amap .dim .node,.amap .dim .wire,.amap .dim .lbl{opacity:.18}
.amap .dim .on{opacity:1}.amap .dim .wire.on{stroke:var(--am-ink)}
.amap-foot{position:absolute;left:14px;right:14px;bottom:12px;display:flex;justify-content:space-between;align-items:flex-end;pointer-events:none}
.amap-legend{display:flex;flex-wrap:wrap;gap:14px;font-size:12px;color:var(--am-mut)}
.amap-legend span{display:flex;align-items:center;gap:6px}.amap-legend i{width:8px;height:8px;border-radius:50%}
.amap-zoom{pointer-events:auto;display:flex;padding:3px;background:var(--am-card);border:1px solid var(--am-line);border-radius:10px}
.amap-zoom button{width:40px;height:40px;font-size:16px;color:var(--am-ink)}
@media(max-width:600px){.amap-legend{display:none}}
@media(prefers-reduced-motion:no-preference){.amap .wire.on{stroke-dasharray:5 5;animation:amap-run 1s linear infinite}@keyframes amap-run{to{stroke-dashoffset:-20}}}`;

  /** Every tab laid out side by side in rows, with dashed links between tabs. */
  function overview(tabs, { rows, links = [] }) {
    const all = { nodes: [], edges: [], frames: [], groups: [], links };
    let y = 0;
    for (const { title, tabs: names, shift = 0 } of rows) {
      y += 0.9;
      let x = shift, tall = 0;
      all.groups.push({ title, col: x, row: y });
      for (const name of names) {
        const { nodes, edges } = tabs[name];
        const cols = nodes.map((n) => n.col), rws = nodes.map((n) => n.row);
        const c0 = Math.min(...cols), r0 = Math.min(...rws), wide = Math.max(...cols) - c0, high = Math.max(...rws) - r0;
        for (const n of nodes) all.nodes.push({ ...n, id: `${name}:${n.id}`, col: n.col - c0 + x, row: n.row - r0 + y });
        for (const e of edges) all.edges.push({ ...e, from: `${name}:${e.from}`, to: `${name}:${e.to}` });
        all.frames.push({ title: name, c0: x, r0: y, c1: x + wide, r1: y + high });
        x += wide + 1.8;
        tall = Math.max(tall, high);
      }
      y += tall + 2.4;
    }
    return all;
  }

  function label(x, y, text, a, b) {
    const w = text.length * 6.4 + 14;
    return `<g class="lbl" data-a="${esc(a)}" data-b="${esc(b)}"><rect x="${x - w / 2}" y="${y - 10}" width="${w}" height="20" rx="10" fill="var(--am-bg)" stroke="var(--am-line)"/><text x="${x}" y="${y + 4}" text-anchor="middle" font-size="11" fill="var(--am-mut)">${esc(text)}</text></g>`;
  }

  /** The curve from box A to box B, and where its label goes. */
  function wire(A, B, link) {
    const bend = link ? 80 : 40;
    if (B.x > A.x + (link ? W : 0)) {
      const x1 = A.x + W, y1 = A.y + H / 2, x2 = B.x, y2 = B.y + H / 2, k = Math.max(bend, (x2 - x1) / 2);
      return [`M${x1},${y1} C${x1 + k},${y1} ${x2 - k},${y2} ${x2},${y2}`, (x1 + x2) / 2, (y1 + y2) / 2];
    }
    if (link && B.x + W < A.x) {
      const x1 = A.x, y1 = A.y + H / 2, x2 = B.x + W, y2 = B.y + H / 2, k = Math.max(bend, (x1 - x2) / 2);
      return [`M${x1},${y1} C${x1 - k},${y1} ${x2 + k},${y2} ${x2},${y2}`, (x1 + x2) / 2, (y1 + y2) / 2];
    }
    if (link || B.x === A.x) {
      const down = B.y > A.y, x1 = A.x + W / 2, x2 = B.x + W / 2, y1 = down ? A.y + H : A.y, y2 = down ? B.y : B.y + H;
      const k = link ? Math.max(bend, Math.abs(y2 - y1) / 2) * (down ? 1 : -1) : 0;
      return [`M${x1},${y1} C${x1},${y1 + k} ${x2},${y2 - k} ${x2},${y2}`, (x1 + x2) / 2, (y1 + y2) / 2];
    }
    const x1 = A.x + W / 2, x2 = B.x + W / 2, dip = Math.max(A.y, B.y) + H + 60; // backwards: under both boxes
    return [`M${x1},${A.y + H} C${x1},${dip} ${x2},${dip} ${x2},${B.y + H}`, (x1 + x2) / 2, dip - 14];
  }

  function create(host, config) {
    const layers = config.layers || {}, tabs = { ...config.tabs }, names = Object.keys(tabs), dots = `amap-dots-${++count}`;
    if (config.overview) {
      const name = config.overview.title || "Show all";
      tabs[name] = overview(config.tabs, config.overview);
      names.push(name);
    }
    if (!document.getElementById("amap-css")) document.head.insertAdjacentHTML("beforeend", `<style id="amap-css">${CSS}</style>`);
    host.classList.add("amap");
    if (config.theme) host.dataset.theme = config.theme;
    host.innerHTML = `<div class="amap-top">${config.title ? `<b>${esc(config.title)}</b>` : ""}<div class="amap-tabs" role="tablist">${names.map((n) => `<button role="tab">${esc(n)}</button>`).join("")}</div></div>
<svg class="amap-c" tabindex="0" role="img" aria-label="${esc(config.title || "Architecture map")}"></svg>
<div class="amap-foot"><div class="amap-legend">${Object.values(layers).map((l) => `<span><i style="background:${esc(l.color)}"></i>${esc(l.label)}</span>`).join("")}</div>
<div class="amap-zoom"><button aria-label="Zoom out">−</button><button aria-label="Fit">⤢</button><button aria-label="Zoom in">+</button></div></div>`;
    const s = host.querySelector("svg"), buttons = [...host.querySelectorAll("[role=tab]")];
    let v = { x: 0, y: 0, w: 1000, h: 600 }, box = v;

    const show = () => s.setAttribute("viewBox", `${v.x} ${v.y} ${v.w} ${v.h}`);
    const fit = () => {
      if (!s.clientWidth || !s.clientHeight) return;
      const foot = Math.min(0.3, 60 / s.clientHeight), r = s.clientWidth / s.clientHeight;
      let w = box.w, h = box.h / (1 - foot);
      if (w / h < r) w = h * r; else h = w / r;
      v = { x: box.x - (w - box.w) / 2, y: box.y - (h * (1 - foot) - box.h) / 2, w, h };
      show();
    };
    const clear = () => { s.classList.remove("dim"); s.querySelectorAll(".on").forEach((x) => x.classList.remove("on")); };

    function render(name) {
      const d = tabs[name], at = {};
      for (const n of d.nodes) at[n.id] = { x: n.col * COL, y: n.row * ROW };
      let frames = "", wires = "", labels = "", cards = "";
      for (const f of d.frames || []) {
        const x = f.c0 * COL - 36, y = f.r0 * ROW - 72, w = (f.c1 - f.c0) * COL + W + 72, h = (f.r1 - f.r0) * ROW + H + 108;
        frames += `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="18" fill="none" stroke="var(--am-mut)" stroke-opacity=".55" stroke-width="2"/><text x="${x + 36}" y="${y + 32}" font-size="20" font-weight="600" fill="var(--am-ink)">${esc(f.title)}</text>`;
      }
      for (const g of d.groups || []) frames += `<text x="${g.col * COL}" y="${g.row * ROW - 100}" font-size="30" font-weight="600" fill="var(--am-mut)">${esc(g.title)}</text>`;
      for (const [list, link] of [[d.edges, false], [d.links || [], true]]) for (const e of list) {
        if (!at[e.from] || !at[e.to]) continue; // check() names these
        const [path, x, y] = wire(at[e.from], at[e.to], link);
        wires += `<path class="wire${link ? " link" : ""}" data-a="${esc(e.from)}" data-b="${esc(e.to)}" d="${path}"/>`;
        if (e.label) labels += label(x, y, e.label, e.from, e.to);
      }
      for (const n of d.nodes) {
        const { x, y } = at[n.id];
        cards += `<g class="node" data-id="${esc(n.id)}" transform="translate(${x},${y})"><rect width="${W}" height="${H}" rx="12"/><circle cx="20" cy="${n.detail ? 23 : H / 2}" r="4" fill="${esc(layers[n.layer]?.color || "var(--am-mut)")}"/><text x="34" y="${n.detail ? 27 : H / 2 + 4.5}" font-size="14" font-weight="600" fill="var(--am-ink)">${esc(n.title)}</text>${n.detail ? `<text x="34" y="45" font-size="12" fill="var(--am-mut)">${esc(n.detail)}</text>` : ""}</g>`;
      }
      s.classList.remove("dim");
      s.innerHTML = `<defs><pattern id="${dots}" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="1.2" cy="1.2" r="1.2" fill="var(--am-dot)"/></pattern></defs><rect x="-20000" y="-20000" width="40000" height="40000" fill="url(#${dots})"/>${frames}${wires}${cards}${labels}`;
      const all = Object.values(at), extra = d.frames ? 60 : 0, x = Math.min(...all.map((p) => p.x)) - 60 - extra, y = Math.min(...all.map((p) => p.y)) - 60 - extra * 2;
      box = { x, y, w: Math.max(...all.map((p) => p.x)) + W + 60 + extra - x, h: Math.max(...all.map((p) => p.y)) + H + 90 - y };
      fit();
    }

    const point = (cx, cy) => ({ x: v.x + (cx / s.clientWidth) * v.w, y: v.y + (cy / s.clientHeight) * v.h });
    const zoom = (f, cx = s.clientWidth / 2, cy = s.clientHeight / 2) => {
      const w = Math.min(Math.max(v.w * f, 250), 20000), k = w / v.w, p = point(cx, cy);
      v = { x: p.x - (p.x - v.x) * k, y: p.y - (p.y - v.y) * k, w, h: v.h * k };
      show();
    };
    const pan = (dx, dy) => { v.x += (dx / s.clientWidth) * v.w; v.y += (dy / s.clientHeight) * v.h; show(); };

    s.addEventListener("pointerover", (e) => {
      const node = e.target.closest(".node");
      if (!node) return;
      clear();
      s.classList.add("dim");
      node.classList.add("on");
      const id = node.dataset.id, near = new Set();
      for (const w of s.querySelectorAll("[data-a]")) if (w.dataset.a === id || w.dataset.b === id) { w.classList.add("on"); near.add(w.dataset.a).add(w.dataset.b); }
      for (const n of s.querySelectorAll(".node")) if (near.has(n.dataset.id)) n.classList.add("on");
    });
    s.addEventListener("pointerout", (e) => { if (e.target.closest(".node") && !e.relatedTarget?.closest?.(".node")) clear(); });
    // A mouse wheel zooms; a trackpad's two-finger swipe (small or sideways steps) pans; a pinch arrives with ctrlKey.
    s.addEventListener("wheel", (e) => {
      e.preventDefault();
      if (e.ctrlKey || (Math.abs(e.deltaY) >= 50 && !e.deltaX)) zoom(Math.exp(e.deltaY * (e.ctrlKey ? 0.01 : 0.0015)), e.offsetX, e.offsetY);
      else pan(e.deltaX, e.deltaY);
    }, { passive: false });
    const down = new Map();
    let gap = null;
    s.addEventListener("pointerdown", (e) => { s.setPointerCapture(e.pointerId); down.set(e.pointerId, { x: e.clientX, y: e.clientY }); s.classList.add("drag"); });
    s.addEventListener("pointermove", (e) => {
      const was = down.get(e.pointerId);
      if (!was) return;
      down.set(e.pointerId, { x: e.clientX, y: e.clientY });
      if (down.size === 1) pan(was.x - e.clientX, was.y - e.clientY);
      else if (down.size === 2) {
        const [a, b] = [...down.values()], now = Math.hypot(a.x - b.x, a.y - b.y), r = s.getBoundingClientRect();
        if (gap && now) zoom(gap / now, (a.x + b.x) / 2 - r.left, (a.y + b.y) / 2 - r.top);
        gap = now;
      }
    });
    const up = (e) => { down.delete(e.pointerId); gap = null; if (!down.size) s.classList.remove("drag"); };
    s.addEventListener("pointerup", up);
    s.addEventListener("pointercancel", up);
    s.addEventListener("keydown", (e) => {
      const act = { "+": () => zoom(0.8), "=": () => zoom(0.8), "-": () => zoom(1.25), 0: fit, ArrowLeft: () => pan(-80, 0), ArrowRight: () => pan(80, 0), ArrowUp: () => pan(0, -80), ArrowDown: () => pan(0, 80) }[e.key];
      if (act && !e.ctrlKey && !e.metaKey) { e.preventDefault(); act(); }
    });
    const [out, all, into] = host.querySelectorAll(".amap-zoom button");
    out.onclick = () => zoom(1.25); all.onclick = fit; into.onclick = () => zoom(0.8);

    const open = (name) => {
      if (!tabs[name]) return;
      buttons.forEach((b, i) => b.setAttribute("aria-selected", names[i] === name));
      render(name);
      if (config.hash) try { history.replaceState(null, "", `#${slug(name)}`); } catch {}
    };
    buttons.forEach((b, i) => (b.onclick = () => open(names[i])));
    const seen = new ResizeObserver(fit);
    seen.observe(s);
    open((config.hash && names.find((n) => `#${slug(n)}` === decodeURIComponent(location.hash))) || names[0]);
    return { open, fit, zoom, destroy() { seen.disconnect(); host.innerHTML = ""; host.classList.remove("amap"); } };
  }

  /** Mistakes that are easy to make in a big config. Run it in a test, or in the console while you edit. */
  function check(config) {
    const bad = [], ids = new Set();
    for (const [tab, { nodes, edges }] of Object.entries(config.tabs)) {
      nodes.forEach((n, i) => {
        if (ids.has(`${tab}:${n.id}`)) bad.push(`${tab}: "${n.id}" is used twice`);
        ids.add(`${tab}:${n.id}`);
        if (!config.layers?.[n.layer]) bad.push(`${tab}: "${n.id}" has an unknown layer "${n.layer}"`);
        if (n.title.length * 7.6 > W - 40) bad.push(`${tab}: the title of "${n.id}" is too long for its box`);
        if ((n.detail || "").length * 6.1 > W - 40) bad.push(`${tab}: the detail of "${n.id}" is too long for its box`);
        for (const m of nodes.slice(i + 1)) if (Math.abs(n.col - m.col) * COL < W && Math.abs(n.row - m.row) * ROW < H) bad.push(`${tab}: "${n.id}" and "${m.id}" overlap`);
      });
      for (const e of edges) for (const id of [e.from, e.to]) if (!ids.has(`${tab}:${id}`)) bad.push(`${tab}: a wire points at "${id}", which does not exist`);
    }
    for (const r of config.overview?.rows || []) for (const t of r.tabs) if (!config.tabs[t]) bad.push(`overview: no tab called "${t}"`);
    for (const l of config.overview?.links || []) for (const id of [l.from, l.to]) if (!ids.has(id)) bad.push(`overview: a link points at "${id}", which does not exist`);
    return bad;
  }

  root.ArchitectureMap = { create, check };
})(globalThis);
