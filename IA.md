# IA.md (Phase 2) - SOLSTICE

## Sitemap (English now, /ar ready)
- / Home: hero + booking bar, rooms preview, destinations strip, amenities, contact block
- /destinations: list with filter by type
- /destinations/:slug: destination detail
- /hotel: hotel detail (gallery, amenities, policies)
- /rooms: room selection (comparison, DEMO prices)
- /book: 4-step booking (dates and guests, room, guest details, review) then /book/confirmation
- /design-system, 404
Navigation: logo, Destinations, Hotel, Rooms, Contact, theme and colour button, language switch (EN now, AR later), Book button. Mobile: menu with the same items.

## Content schema (zod)
Room{id,name,beds,maxGuests,pricePerNight(DEMO),image,alt,features[]}; Destination{slug,name,type,summary,image,alt}; Hotel{name,address?,policies[],amenities[]}; BookingRequest{checkIn,checkOut,guests,roomId,name,contact,note?}; ContactConfig{whatsapp?,email?,phone?}.

## Demo content plan
6 destinations, 3 rooms, 2 amenities, 3 experiences, all labeled DEMO CONTENT. Images: the 18 self-made SVGs.

## First-screen skeleton (chosen before copy)
Headline, one line of support, booking bar (dates, guests, Check rooms), one hero image. One main action only.
