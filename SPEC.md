# SPEC.md (draft for approval): SOLSTICE hotel booking site

Status: DRAFT. No code is written until you approve this file.
Items marked (default) are what I chose because you said "you choose".

## 1. Business and purpose
- Real hotel business. Working name: SOLSTICE (placeholder until the real name is given). Location: not given yet.
- Main action: start a booking.
- Visitors: equal mix of phone and desktop. Layouts are checked at 1440, 1024, 768 and 375 px.
- Real business means the strict honesty rules apply to every page.

## 2. Scope
- New design. Pages: Home, destinations list, destination detail, hotel detail, room selection, booking checkout, confirmation, 404, and a /design-system page.
- Out of scope: backend, database, accounts, real payments, real emails, API keys.

## 3. Content
- Real content comes from you. Until then, all text, prices and rooms are labeled DEMO CONTENT.
- Images: the 18 self-made SVGs are placeholders. Replace with your real photos when you have them. A logo is made in Phase 3 as a self-made SVG in the chosen direction.
- No invented reviews, ratings, awards, discounts, scarcity, countdowns or credentials.

## 4. Booking flow (mock)
- Steps: dates and guests, room, guest details (name, phone or email, short note), review, confirmation. Totals update as choices change. Validation and visible progress on every step.
- The final step does not charge or book. It prepares a message for WhatsApp, email or a phone call. Opening WhatsApp or the email app is not a confirmed booking, and the confirmation says so.
- No card fields and no sensitive data are collected.
- Contact config: one file holds the WhatsApp number, email and phone. They are not supplied yet, so the buttons are disabled with a demo notice. No random number is ever substituted.

## 5. Languages
- English first (LTR). Arabic RTL structure is built from day one: typed LanguageProvider, typed ar and en dictionaries, logical Tailwind utilities, routes ready for hreflang. Arabic text is added when you want it. (default)

## 6. Look and feel (default)
- Mood: sunny and playful. Base color feel: cream, sand and ocean blue. Three researched palettes with hex codes, roles, measured contrast and sources, shown in Phase 3. You pick.
- Three genuinely different directions, persuasion-led, with a side-by-side comparison page. This is pause point 2.
- Theme and colour button (required, on every page): light, dark and high contrast, plus the chosen palette. Default for a first visit: always light. Choice saved in localStorage with try/catch, applied before paint.

## 7. Motion (default)
- Amount: balanced. CSS first. One engine only. gsap-core only if CSS cannot do a job.
- Rules: text never moves while being read, 150 to 600 ms for UI feedback, transform and opacity only, reduced motion keeps the site complete.

## 8. Tech (default)
- React, TypeScript strict, Vite, React Router, Tailwind CSS, shadcn/ui, Lucide icons, zod-validated demo data, prerendering of public routes.
- No Swiper, Motion, Lenis or Three.js unless you approve it later.
- Deploy: push to main of repository solstice-travel-concept, connected once by you to Cloudflare Pages (build npm run build, output dist).

## 9. Acceptance checks
- Typecheck, lint, tests and build pass with real output.
- Contrast measured by script in every theme. Keyboard-only use, visible focus, 44 px targets, 200 percent zoom, reduced motion.
- LCP 2.5 s or less, CLS 0.1 or less, interaction 200 ms or less. If I cannot measure, I write "not verified".
- Worst-case data test (long names, 200 items, missing images, empty filters, blocked storage).

## 10. Open items I need from you (none block approval)
1. The real business name and location.
2. WhatsApp number, email and phone.
3. Real photos, room names, prices and policies, when you have them.
4. Whether to add Arabic now or later.

## 11. PROPOSED AMENDMENT (needs your approval): small backend, Option 1
- Replaces the "out of scope: backend, database" line in section 2.
- What it does: stores a stay REQUEST (dates, room, name, contact, note) and refuses a request whose dates overlap an already held room. Overlap is blocked in PostgreSQL itself (range type with an exclusion constraint), not only in code.
- What it does not do: it never confirms a stay. A request is "pending" until the hotel marks it. No payments, no card data, no accounts for guests.
- Needs: a PostgreSQL host and an API host. Cloudflare Pages alone cannot run it. Free-tier hosts have limits I must check before you choose one.
- Risk: guest names and contacts are personal data. Needs a retention rule, access only for the hotel, and a staff login.
- Fallback: if you prefer, I keep the site frontend-only (Option 3) and this section is dropped.
