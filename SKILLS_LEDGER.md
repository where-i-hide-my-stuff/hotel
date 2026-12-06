# SKILLS_LEDGER (image-set step only)

| Phase | Name | Type | Used/Skipped | Evidence | What it changed |
|---|---|---|---|---|---|
| Step 0 | environment check | shell | used | Node v22.23.5, Python 3.13.18, git 2.43.0, Chrome + Playwright present, outside web blocked in shell | set what is "verified" |
| Images | self-made SVG generator | code | used | tools/gen.py, images/*.svg | 18 illustrations |
| Images | board.png render | Playwright + Chrome | used | board.png, 0 console errors | visual check, grid fix |
| Images | design skills (impeccable, ui-ux-pro-max, brand) | skill | skipped | not loaded in this step | none; palette here is a draft, real palette research comes in Phase 3 |
| Phase 1 | WebSearch (3 queries) | tool | used | URLs listed in research.md | benchmarks, font and palette sources |
| Phase 2 | information architecture (manual) | role | used | IA.md | sitemap, schema, first-screen skeleton |
| Phase 3 | tools/contrast.py | script | used | 21 checks, all pass (output in comparison.html) | fixed palette B accent (4.21 -> pass) |
| Phase 3 | tools/compare.py + Chrome screenshots | script | used | comparison.html, cmp-1440.png, cmp-375.png; no horizontal scroll at 375; only console error was blocked Google Fonts in sandbox | fixed overlapping booking bar in direction A |
| Phase 1-3 | impeccable, ui-ux-pro-max, brand, design, design-system | skills | skipped | not loaded; roles done manually this round | none (to load before Phase 4) |
| Phase 4 | impeccable | skill | used | SKILL.md and reference/craft-floor.md read; launcher "context" failed (permission denied); rules applied: no eyebrow, no gradient text, drawn icons, real focus and selection styling | removed eyebrow-style label from direction B idea; icons from lucide, not glyphs |
| Phase 4 | design-system, ui-styling | skill | skipped | not loaded | tokens built by hand in tokens.json |
| Phase 4 | ui-pack:tailwind, ui-pack:shadcn | skill | skipped | not in this session's skill list | shadcn-style components written by hand |
| Phase 4 | vitest | tool | used | 43 contrast tests pass | fails build if a theme drops below AA |
| Phase 4 | Chrome + Playwright checks | tool | used | keyboard theme menu works, theme persists, blocked storage no errors, reduced motion sun transition 0s, no horizontal scroll at 375 and 720 px, RTL mirrored arc | fixed arc width and contrast table columns |
