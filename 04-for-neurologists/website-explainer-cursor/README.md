# Neurology → Vision Voice Infographic

A single-page HTML/CSS/JS experience that presents the **neurology–AI bridge** from `neurology-ai.json`: a scenario-led narrative for a neurologist, then the full infographic (architecture, circuits, used vs not used, build process, KL divergence, conversation timeline, IONM analogy, Rosetta Stone, clinical scenarios, closing).

## How to view

**Option 1 — Local server (recommended)**  
From this folder, run:

```bash
python3 -m http.server 8080
```

Then open: **http://localhost:8080**

**Option 2 — Open file**  
Open `index.html` in a browser. If the JSON does not load (e.g. due to `file://` restrictions), use Option 1.

## Contents

- **index.html** — Single file: structure, styles (complex shading, palette from JSON), and script that fetches `neurology-ai.json` and renders all sections.
- **neurology-ai.json** — Copy of the project’s infographic source data (same as repo root).

Design uses the JSON color palette (neurology blue, AI orange, bridge purple, safe green, alarm red), Cormorant Garamond for titles, DM Sans for body, JetBrains Mono for code/formulas, and layered shadows/gradients for depth.
