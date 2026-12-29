# content/ — generated export, do not edit

This tree is <strong>generated from the live modules</strong> in `js/modules/mod*.js`,
which are the single source of truth for the site.

- Regenerate with: `python3 scripts/regenerate_content.py`
- Never edit these files by hand and never build the site from them.
- The regeneration script deletes generated files for chapters that no
  longer exist in the live modules, so pruned content (removed chapters,
  organisms or questions) cannot be resurrected by a rebuild.
- `youtube_videos.json` / `youtube_videos_raw.json` are reference data
  and are not regenerated.

## Videos: single source of truth (v10, 2026-12-29)

- The <strong>only</strong> published video list is `youtubeVideos[]` inside
  `js/modules/mod01.js` … `mod19.js` — <strong>84 videos, 84 unique IDs</strong>.
  `js/app.js` (`renderYoutubeVideos`) renders exactly that list.
- `youtube_videos.json` (97 entries) and `youtube_videos_raw.json`
  (56 entries) in this folder are <strong>legacy reference data only</strong>. They are
  not regenerated, not read by the site, and must never be used to rebuild
  or extend the published list.
- 13 IDs exist in the legacy 97-entry file but are <strong>not</strong> published
  (`6lAqU1KzVZY`, `DQlfN1RVSrI`, `Gq7pFSzEGy8`, `KLwL1E1Ndlk`,
  `MZD_jU8op6c`, `RYuJGuKri8c`, `Z-zsG58ECW8`, `lDY8iUPQ4y4`,
  `mbHSd9sGdQU`, `s7kKCmLTA3s`, `tQb156jiHfc`, `vHvMbuG-0YU`,
  `wBD5_ivFfVw`). <strong>Decision: do not auto-restore them.</strong> Several cover
  organisms outside the current chapter scope (e.g. Campylobacter,
  Helicobacter, Bordetella, Legionella, Burkholderia). Any restoration
  needs an explicit owner/coordinator decision after checking chapter fit
  and embeddability, and then a Persian `titleFa`/`descFa` plus an
  independent English `descEn`.
- Every published video carries `titleFa` (real Persian title), `descFa`
  (Persian summary) and `descEn` (independent English summary — never a
  repeat of `titleEn`).
