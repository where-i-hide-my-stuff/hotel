# research.md (Phase 1) - SOLSTICE hotel site

Sources opened via web search (search results only; I did not open full pages, so details are from the result excerpts):
- Hospitality Net, "How Hotels Can Win at eCommerce & Drive Direct Bookings": https://www.hospitalitynet.org/opinion/4127649/how-hotels-can-win-at-ecommerce-drive-direct-bookings
- Hospitality Net, "Do's and Don'ts of Converting Travel Browsers Into Bookers": https://www.hospitalitynet.org/opinion/4128295.html
- Baymard Institute, Travel Accommodations UX: https://baymard.com/industries/travel-accommodations-ux
- Designmodo, hotel website UX: https://designmodo.com/hotel-ux-design/
- Stripe, direct booking optimization (complete pricing shown early): https://stripe.com/resources/more/direct-booking-optimization-for-hotels
- Made Good Designs, Cairo, Tajawal and Almarai pairings: https://madegooddesigns.com/cairo-font-pairings/ , https://madegooddesigns.com/tajawal-font-pairings/ , https://madegooddesigns.com/almarai-font-pairings/
- Material Design blog, Readex Pro (Arabic legibility): https://material.io/blog/readex-pro-legibility-arabic-type-design
- Inspo AI, travel color palettes (date-picker contrast warning): https://www.inspoai.io/blogs/travel-color-palette
- Hospitality Net, color in 2026: https://www.hospitalitynet.org/opinion/4129751.html
Not verified: anything beyond those excerpts; no competitor sites were opened.

## What the research says (used in decisions)
1. A beautiful site without clear offers and prominent booking buttons does not drive bookings. Booking CTA must be visible and specific.
2. The booking flow should feel like a continuation of the site: same design, branding and domain.
3. Show complete pricing early in the flow.
4. Date-range selection needs strong contrast; weak pastel ranges cause errors.
5. Google Fonts offers Arabic families with matching Latin: Cairo (modern, compact), Tajawal (geometric, 7 weights), Almarai (very readable on screens), Amiri (classical headings), Readex Pro (legibility-focused). All free under the SIL Open Font License.

## Personas (invented for design; labeled PERSONA, not real people)
1. Nour, 29, plans a weekend trip on her phone, wants price and photos fast.
2. Karim, 41, books for family on desktop, compares rooms, needs clear policies and total cost.
3. Maya, 55, prefers to confirm by WhatsApp or phone, needs large text and simple steps.

## Journeys
Land on home, see the stay and a booking bar, pick dates and guests, compare rooms, review total, send request by WhatsApp, email or phone, see an honest "request prepared, not confirmed" screen.

## Unhappy paths
Invalid or past dates; zero rooms; guest count over capacity; contact details missing (button disabled with demo notice); storage blocked; slow connection; user returns from WhatsApp without sending.

## The 5 decisions that make or break the design
1. Booking bar visible from the first screen on phone and desktop.
2. Total price shown before the last step (DEMO prices until real ones arrive).
3. A request-based flow (WhatsApp, email, phone) that never claims a confirmed booking.
4. Date-picker contrast and 44 px targets.
5. RTL-ready structure so Arabic can be added without a rebuild.
