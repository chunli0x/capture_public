# Capture Wiki

Public documentation for the Capture app, served at [wiki.capture.fun](https://wiki.capture.fun/).

- `content/*.md` — the wiki pages (Markdown source).
- `build.py` — renders `content/` into a branded static site (`python3 build.py` → `out/*.html`).

Content is scrubbed for public release: no model identity, no training details, no backend
implementation, no confidential or internal systems. Test tokens on Solana devnet.

Deploy: the rendered `out/*.html` is served from prod `/srv/capture-infra/sites/wiki/` behind
Caddy at `wiki.capture.fun` (Cloudflare-proxied).
