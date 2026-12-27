# chem-display

Turns text with formulas in it into a page. No framework needed.

- **Branched formulas are drawn.** `\ce{CH3CH(OH)CH3}` becomes a chain with OH hanging from the middle carbon, as a textbook prints it.
- **Molecules and reactions** are drawn from SMILES: `{{smiles:c1ccccc1>Br2, FeBr3>Brc1ccccc1|Bromination of benzene}}`.
- **Long formulas get their own scroll bar**, and only when they are really too wide.
- **Numbers keep their units** on the same line, and tables can hold formulas that contain a `|`.
- **Text is escaped**, so it is safe to show what a user or a model wrote.

## Try it

```bash
npx serve .
```

Then open `demo.html`.

## Use it

```bash
npm install katex smiles-drawer
```

Copy this folder into your project, then:

```js
import "katex/dist/katex.min.css";
import "./chem-display/style.css";
import { renderText, drawStructures, watchWide } from "./chem-display/index.js";

box.innerHTML = renderText("Propan-2-ol is $\\ce{CH3CH(OH)CH3}$.");
drawStructures(box, { theme: "light" }); // or "dark"
const stop = watchWide(box);             // call stop() when the box goes away
```

| Write | Get |
|:--|:--|
| `$...$`, `$$...$$` | LaTeX, inline or on its own line. `\ce{...}` works in both |
| `{{smiles:SMILES\|name}}` | A molecule |
| `{{smiles:A.B>reagents>C\|name}}` | A reaction |
| `**bold**`, `*italic*`, `` `code` ``, `#`, `-`, `1.`, `\| a \| b \|` | Simple Markdown |

`renderInline` does one line, `renderFormula` one formula, and `condensed("CH3CH(OH)CH3")` gives the LaTeX of the drawing, or `null` when a formula has no branches or is too complex to draw. Rings are not drawn from `\ce`; use SMILES.

Built on [KaTeX](https://katex.org) and [SmilesDrawer](https://github.com/reymond-group/smilesDrawer).
