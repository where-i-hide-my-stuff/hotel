# DECISIONS.md
- Direction A, Sunlit Arc: recommended option, owner said "you choose".
- Hotel name Amber Cove Hotel: owner's pick. A destination card is also named "Amber Cove" in the demo images; rename that card in Phase 6 to avoid confusion. Name availability not checked.
- Contact: owner supplied a Lebanese number and an email in chat. They go in one config file in Phase 6 and are kept out of these notes.
- Push goes directly to main of where-i-hide-my-stuff/hotel; owner approved the first push.
- Dependencies: none yet.

## Phase 4 (design system)
- Dependencies (each with a reason): react, react-dom, react-router-dom (routing), zod (demo data validation, used from Phase 6), lucide-react (icons), clsx and tailwind-merge (class composition), @fontsource-variable/cairo and @fontsource/almarai (self-hosted fonts, no external font request), tailwindcss with @tailwindcss/vite (styling), vite and @vitejs/plugin-react (build), vitest and jsdom (tests), eslint with typescript-eslint and react-hooks plugin (lint).
- shadcn/ui: components are hand-written in the shadcn style (small, copy-in, class-based) rather than installed through its CLI, because the CLI is interactive and needs registry access. No Radix dependency; the theme menu is a small accessible menu written here.
- Tokens: src/styles/tokens.json is the single source. scripts/gen-tokens.mjs writes tokens.css. Tests read the same JSON and fail the build if a theme drops below AA.
- Themes: light (default), dark, high contrast. Three of the allowed six.
- Arabic: dictionary and RTL layout exist and are previewed on /design-system. Header language switch is off (SITE.arabicEnabled=false) until Arabic copy is approved. Arabic strings so far are unproofread.
- Skills: ui-pack:tailwind, ui-pack:shadcn and react-pack:* are not in this session's skill list, so they were not used. impeccable was loaded; its context launcher was not executable, so project context was read directly.
