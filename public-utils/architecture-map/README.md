# architecture-map

Boxes and wires for explaining a system. Drag to move, scroll to zoom, point at a box to see only what it touches. One file, no dependencies.

Open `example.html` to see it.

```html
<div id="map" style="height: 100vh"></div>
<script src="architecture-map.js"></script>
<script>
ArchitectureMap.create(document.getElementById("map"), {
  title: "Bookshop",
  layers: { app: { label: "App", color: "#4f7cff" }, data: { label: "Data", color: "#20b07a" } },
  tabs: {
    "Whole shop": {
      nodes: [
        { id: "site", col: 0, row: 0, layer: "app", title: "Website", detail: "browse and buy" },
        { id: "db", col: 1, row: 0, layer: "data", title: "Database" },
      ],
      edges: [{ from: "site", to: "db", label: "search" }],
    },
  },
});
</script>
```

- **You place the boxes** with `col` and `row` (fractions are fine), so the map keeps the shape you gave it.
- **Each tab is one part of the system.** Add `overview` to get a last tab with every part side by side and dashed links between them.
- **Options:** `theme: "light"`, and `hash: true` to keep the open tab in the address.
- **Keys**, once the map is selected: `+`, `-`, `0` to fit, and the arrows.
- `create` returns `{ open(tab), fit(), zoom(factor), destroy() }`.

`ArchitectureMap.check(config)` lists mistakes: wires to a box that does not exist, boxes that overlap, and text too long for its box.
