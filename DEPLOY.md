# Deploy to Cloudflare Pages (system-design.devninja.in)

This site is fully static. The Python script is only a build tool that runs locally (or in CI). What gets deployed is plain HTML, CSS, JS, and JSON. Cloudflare just serves those files.

## What gets deployed

After running `python3 scripts/build.py`, the deployable directory is the project root. It contains:

```
system-design-site/
├── index.html
├── topics/                    (47 HTML pages)
├── assets/
│   ├── style.css
│   ├── script.js
│   └── search-index.json
└── scripts/                   (NOT deployed — build-time only)
```

Cloudflare Pages will serve everything except `scripts/`, which it does not need.

---

## Option 1: Direct upload (simplest, no Git needed)

Good if you just want to ship it once or do not want to manage a repo.

1. Build the site locally.
   ```bash
   cd system-design-site
   python3 scripts/build.py
   ```

2. Go to the Cloudflare dashboard → Workers & Pages → Create → Pages → **Upload assets**.

3. Give it a project name (e.g. `system-design`).

4. Drag the `system-design-site` folder into the upload area. Cloudflare will deploy it within a few seconds.

5. You will get a `*.pages.dev` URL. Open it to verify everything works.

To re-deploy after edits, run the build again and re-upload. Cloudflare keeps history so rollback is one click.

---

## Option 2: Git-based deploys (recommended)

Better workflow. Every push to `main` triggers a build automatically.

### Step 1 — Push to GitHub

```bash
cd system-design-site
git init
git add .
git commit -m "initial commit"
git remote add origin git@github.com:devninja/system-design.git
git push -u origin main
```

### Step 2 — Connect to Cloudflare Pages

1. Cloudflare dashboard → Workers & Pages → Create → Pages → **Connect to Git**.
2. Authorize and select your repository.
3. Configure build settings:
   - **Framework preset:** None
   - **Build command:** `python3 scripts/build.py`
   - **Build output directory:** `/` (the project root, not a `dist/` subfolder)
   - **Root directory:** leave blank (project root)
   - **Environment variable:** `PYTHON_VERSION` = `3.11`

4. Click **Save and Deploy**. First build takes about 30 seconds.

5. Cloudflare gives you `system-design.pages.dev`. Test it.

### Step 3 — Custom domain (system-design.devninja.in)

1. In your Pages project → **Custom domains** → **Set up a custom domain**.
2. Enter `system-design.devninja.in`.
3. Cloudflare will detect that `devninja.in` is already on Cloudflare (assuming it is) and add the CNAME automatically. If it is not on Cloudflare, you will need to add a CNAME at your DNS provider:
   ```
   system-design   CNAME   system-design.pages.dev
   ```
4. SSL is automatic. Within a minute or two you should be able to hit `https://system-design.devninja.in`.

---

## Option 3: Wrangler CLI (for power users)

If you prefer terminal deploys.

```bash
npm install -g wrangler
wrangler login

# build first
python3 scripts/build.py

# deploy
wrangler pages deploy . --project-name=system-design
```

---

## Things to verify after first deploy

- Open `/` and confirm the homepage loads with the chapter grid.
- Click into a topic. Confirm the sidebar, article, TOC, and SVG diagrams all render.
- Test the search bar (top of homepage). Type "kafka" or "sharding" and confirm results appear.
- Toggle dark/light mode (sun icon top right). Confirm theme persists across reloads.
- Check on mobile. Sidebar should collapse, layout should stack.
- Verify HTTPS is active (padlock in the address bar).

---

## Performance notes

This site is already fast. A few cheap wins if you want to squeeze more:

- **Cloudflare Auto Minify** (Speed → Optimization). Turn on HTML, CSS, JS minification.
- **Brotli compression** is on by default. Confirm under Speed → Optimization → Content Compression.
- **Cache rules:** Cloudflare caches HTML for a few hours by default. For a content site like this, you can extend cache to days. Set a Page Rule on `system-design.devninja.in/*` with Cache Level: Cache Everything, Edge Cache TTL: 7 days.
- **Asset versioning:** If you change `style.css`, browsers will cache the old version. Either add a version query string (`style.css?v=2`) or use Cloudflare's "Purge Cache" after each deploy.

---

## Updating content

The whole point of the Python build is that adding a new topic is easy.

1. Add the slug to `scripts/chapters.py` in the right chapter's `topics` list.
2. Add the human title to `TOPIC_TITLES` in the same file.
3. Add an entry to the matching content file (e.g. `content_databases.py`) with `summary`, `keywords`, and `body`.
4. Run `python3 scripts/build.py`.
5. Commit and push (Option 2) or re-upload (Option 1).

The site rebuilds in under a second.

---

## Rolling back

Every deployment is kept in Cloudflare. If a deploy breaks something:

1. Pages project → Deployments tab.
2. Find the previous good deploy.
3. Click "Rollback to this deployment".

Done. No DNS change, no re-build, nothing else.

---

## Cost

Cloudflare Pages free tier covers:

- Unlimited bandwidth
- Unlimited requests
- 500 builds per month
- 100 custom domains
- Cloudflare's full edge network

For a static documentation site at this size, you will never exceed it. This costs you zero dollars.
