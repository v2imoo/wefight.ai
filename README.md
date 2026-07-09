# WeFight.AI — website

Static site. Every page is fully self-contained (CSS and JavaScript are inlined into each
HTML file), so pages render correctly no matter how they are served — opened directly,
from GitHub Pages, or from Cloudflare Pages. Nothing depends on an external stylesheet
loading first, which is what was causing the earlier "broken / no background" render.

## Pages
- `index.html` — Home
- `ai.html` — AI (Alpha)
- `physical-ai.html` — Physical AI (Phi)
- `robotics.html` — Robotics (Rho)
- `robotics-defense.html` — Robots for Defense
- `robotics-healthcare.html` — Robots for Healthcare
- `defense.html` — Defense
- `healthcare.html` — Healthcare
- `research.html` — The Open Lab
- `join.html` — Join & partner
- `contact.html` — Contact
- `404.html` — themed not-found page

## Discovery / SEO files
- `sitemap.xml`, `robots.txt` (welcomes GPTBot, ClaudeBot, Google-Extended, PerplexityBot, Bingbot, CCBot, etc.)
- `llms.txt` — plain-text summary for AI answer engines
- Every page carries JSON-LD (Organization + WebPage + a unique FAQPage), an `ai-summary` meta tag, canonical, OpenGraph and Twitter cards.

## Hosting: GitHub + Cloudflare Pages

### 1. Put the files in a GitHub repo
Copy the entire contents of this folder into the repository **root** (not inside a subfolder),
then push:

```bash
git init
git add .
git commit -m "WeFight.AI site"
git branch -M main
git remote add origin https://github.com/<you>/<repo>.git
git push -u origin main
```

`.nojekyll` is included so GitHub/Cloudflare serve the files as-is.

### 2. Connect Cloudflare Pages
1. Cloudflare dashboard → **Workers & Pages** → **Create** → **Pages** → **Connect to Git**.
2. Pick the repo and the `main` branch.
3. Build settings:
   - **Framework preset:** None
   - **Build command:** *(leave empty)*
   - **Build output directory:** `/`  (the repo root — the HTML files live there)
4. **Save and Deploy.**

`_headers` and `_redirects` are picked up automatically by Cloudflare Pages.

### 3. Custom domain
In the Pages project → **Custom domains** → add `wefight.ai` (and `www.wefight.ai`).
Cloudflare sets the DNS for you if the domain is on your Cloudflare account.

## Editing later
The pages are generated from the Python files (`scaffold.py`, `illustrations.py`,
`build1.py`, `build2.py`) plus `assets/style.css` and `assets/app.js`. To change the
site, edit those and re-run:

```bash
python3 build1.py && python3 build2.py
```

This regenerates all HTML with the CSS/JS freshly inlined. The `assets/` folder is kept
in the repo for reference and editing; the live pages do not depend on it.

## Theme (locked)
- Background: pure black (#000000) everywhere, no exceptions.
- Two accent colors only: neon red (#ff1f3d) and neon white (#f4f6ff). Dimmed text uses
  neutral greys derived from these; no other hues appear anywhere, including illustrations,
  icons, and social icons.
- Type: Space Grotesk (display), Inter (body), JetBrains Mono (labels), with a fixed,
  proportional scale.
