/** The two parts that need a real page: drawing molecules, and scroll bars for formulas that are really too wide. */

/** Draw every {{smiles:...}} left by renderInline/renderText inside `root`. A SMILES that cannot be drawn stays as text. */
export async function drawStructures(root = document, { theme = "light" } = {}) {
  const todo = [...root.querySelectorAll(".cd-molecule[data-smiles]:not([data-drawn])")];
  if (!todo.length) return;
  todo.forEach((el) => (el.dataset.drawn = "1"));
  const { default: SmilesDrawer } = await import("smiles-drawer");
  for (const el of todo) {
    const small = el.classList.contains("cd-small");
    const svg = document.createElementNS("http://www.w3.org/2000/svg", "svg");
    svg.setAttribute("role", "img");
    svg.setAttribute("aria-label", el.dataset.smiles);
    const text = el.innerHTML;
    el.replaceChildren(svg);
    const undo = () => { el.innerHTML = text; };
    try {
      new SmilesDrawer.SmiDrawer({ width: small ? 170 : 240, height: small ? 130 : 170, bondThickness: 1.1, padding: 6 })
        .draw(el.dataset.smiles, svg, theme, null, undo);
    } catch { undo(); }
  }
}

const WIDE = ".katex, .katex-display, .cd-wide, .cd-table";

/** Width of the block a formula sits in (inline wrappers report 0). */
function lineWidth(el) {
  for (let p = el.parentElement; p; p = p.parentElement) if (p.clientWidth > 0) return p.clientWidth;
  return Infinity;
}

/**
 * Give a scroll bar only to formulas that are wider than their box, and keep it right as the page changes.
 * KaTeX often reports a pixel or two of overflow on formulas that fit; those get no bar. Returns a stop function.
 */
export function watchWide(root = document.body) {
  let timer;
  const mark = () => {
    for (const el of root.querySelectorAll(WIDE)) {
      const inline = el.classList.contains("katex");
      if (inline && el.closest(".katex-display, .cd-structure")) continue; // measured once, as a whole
      const fills = !inline || el.getBoundingClientRect().width >= lineWidth(el) - 2;
      el.classList.toggle("cd-scroll", fills && el.scrollWidth - el.clientWidth > 2);
    }
  };
  const soon = () => { clearTimeout(timer); timer = setTimeout(mark, 120); };
  const seen = new MutationObserver(soon);
  seen.observe(root, { childList: true, subtree: true });
  addEventListener("resize", soon);
  document.fonts?.ready.then(soon);
  mark();
  return () => { seen.disconnect(); removeEventListener("resize", soon); clearTimeout(timer); };
}
