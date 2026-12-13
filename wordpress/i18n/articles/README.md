# EN article translations

One file per article: `<id>.json` with `id, sk_slug, slug, title, excerpt, seo_title, seo_desc, focuskw, seg[]`.

`seg` has exactly the same order and count as the browser extractor `__seg(content)` returns for the SK article
(leaf `p,h1-h6,li,td,th,figcaption,dt,dd` innerHTML with letters, then `@alt:` entries for `img[alt]`).
A segment equal to `@same` means: keep the SK segment unchanged (used for source link lists).
