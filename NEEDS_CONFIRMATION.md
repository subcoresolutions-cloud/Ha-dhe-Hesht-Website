# Ha dhe Hesht – details that still need the owner's confirmation

Last updated 15 Oct 2026. Nothing below blocks the site; each item stays hidden or labelled "confirmed on WhatsApp" until it is answered.
Where to change each one is in brackets.

## Confirmed by the owner (15 Oct 2026)
| Detail | Value | Where |
|---|---|---|
| Name spelling | **Ha dhe Hesht** (no accent) | whole site |
| WhatsApp / phone | 069 381 2566 (+355 69 381 2566) is on WhatsApp | `js/data.js` → `whatsappNumber` |
| Opening hours | 12:00–22:00 every day (owner, 27 Nov 2026; Wolt currently shows 10:00–22:00) | `js/data.js` → `hours_sq/en` |
| Minimum order | 400 ALL, applied to **delivery** orders only (see question 1) | `js/data.js` → `order.delivery.minOrder` |

## Still open
1. **Does the 400 ALL minimum apply to delivery only, or to pickup too?** The site enforces it for delivery only.
2. **Delivery fee and delivery area.** Not shown and not charged. Set `feeVerified`, `fee`, `verified` and `area_sq/en` in `js/data.js` once known.
3. **Payment methods.** Not shown (`payment_sq/en`).
4. **Exact street address.** Only landmarks and the Plus Code FF9P+W6 Vlorë (from Wolt) are used. The "Merr udhëzimet" button searches that Plus Code. No embedded map until the owner confirms (`mapEmbedUrl`).
5. **Menu items flagged in the research** (still orderable, shown as confirmed-needed in `tools/check-menu.js`):
   - Capricciosa (750): Wolt lists olives, SE MENY lists onions. The site lists neither.
   - Mexican Pizza (650): only on the SE MENY listing, not on Wolt.
   - Sandwich "Ha & Hesht 2" (450): one ingredient is written "capa" on the listing and its meaning is unclear.
6. **Prices on Wolt vs in the restaurant.** Prices come from public delivery listings and can differ from in-house prices. Confirm they are the prices to charge.
7. **Sizes, extras, allergens, portion sizes, discounts.** None were found, so none are shown (`sizes`, `extras` in `data/menu.js`).
8. **Beer details.** Wolt shows "5% vol / 18+" for all seven beers; only the 18+ rule is used. Volume and bottle size are not shown.
9. **Real food photos.** None verified, so labelled illustrations are used. Add `"image":"assets/menu/<item>.jpg"` per item only for photos the pizzeria owns.
10. **Logo.** `assets/logo.jpg` is 150×150 px (identical size to the supplied file). A larger PNG or SVG would look sharper on big screens.
11. **Albanian ingredient texts** were translated from the English listing text and should be read by a native speaker.
12. **Public URL.** Canonical and share-image URLs need to know whether the site stays on github.io or moves to a custom domain.
13. **Customer ratings** found in research (Wolt 8.2, Google 4.6, SE MENY 4.5) are intentionally not shown.

## Owner update of 27 Nov 2026
Done: hours 12:00–22:00; beer list Elbar Can 180, Heineken 250, Moretti 250, Korça 200, Amstel 250 (Kaon and Bavaria removed); Wolt + Foodini buttons (Foodini page verified: https://foodini.al/res/pizzeria_ha_dhe_hesht); "You can also order from us through Wolt and Foodini!" in the description; photos for Heineken and Korça (from the restaurant's own Foodini listing).
Waiting on the owner:
- **New menu photographs** and the **pita sandwich photo** (the "Menuja dhe foto" folder was empty). Until then the current 60-item menu stays.
- **Mix Djathë, Mix Proshutë, Antipasti**: not on Wolt or Foodini, so they come with the new menu photos.
- **Soft drinks at 180 ALL**: 14 already are. Water (Spring, Glina) and Dhallë are 100, Dragon and Golden Eagle 200, Red Bull 300. Should these also become 180?
- **Beer photos**: Foodini's Elbar photo is a bottle (menu says can) and its Moretti photo is Moretti La Bianca; Amstel has no photo. These keep the illustration until correct photos are supplied.
- **Foodini extras**: Foodini also lists crepes, toasts and smoothies that are not on the website. Add them?

## Update of 27 Nov 2026 (evening)
Done: Krepa section (22 crepes, names, prices and ingredients exactly as on Foodini); delivery fee 300 ALL per order (owner); real photos for Elbar Can and Amstel (bottle) from Foodini's Big Market Piazza listing.
Waiting: the pita sandwich photo and the AI pizza image (nothing received yet); Moretti photo (Foodini's is Moretti La Bianca).

## New menu (owner photos, 27 Nov 2026)
The whole food menu now comes from the owner's menu photos: 34 pizzas, 24 sandwiches, 13 sweet and 9 savoury crepes, 8 platters/salads/cheeses, 6 smoothies, 8 fruit juices. Soft drinks and beer are unchanged. Source list: data/menu-source.json (checked by tools/check-menu.js).
Unreadable on the photo (glare), left out until confirmed:
- Pizza Putaneska: first ingredient before "mocarela".
- Pizza 4 Djathrat: last ingredient after "grana".
- Pizza Speciale: the word printed "saleca" (speca?).
- Crepe Dubai: first word before "pistakio".
Not on the menu photos: Antipasti. "Krijo krepin tënd" has no price, so it is not orderable.
Fanta Orange photo is very small (266 px); a larger one would look sharper.
Drink photos added 28 Nov: Ivi Limon, Lemon Soda, Orange Soda, Pepsi, Red Bull, Spring, Tonic, Moretti. Not used: "ivi kajsi.jpg" shows Ivi Portokall (orange), not Kajsi. Still without photo: Ivi Kajsi, Lipton Lemon, Dragon. The Pepsi photo is regular Pepsi while the menu item is Pepsi Max.

## Photos added 29 Nov 2026
- Soft drinks: the pizzeria's own product photos from its Wolt page (saved by the owner), for all 19 drinks Wolt lists. Lipton Lemon: photo sent by the owner (29 Nov 2026). Every menu item now has a picture.
- Mix & sallata (8 items): the owner's platter photo.
- Smoothies: free photos from Unsplash (Unsplash License), picked by flavour colour: unsplash.com/photos/kxW731QLajM, KlVIYmGVRQ8, pPhN8HFzkDE, 3OV0ft7mG_o, JfWhrxbmF-U, O39Vx5yPaD4. They show a typical smoothie of that flavour, not the pizzeria's own.
- Fruit juices (8 items): one standard photo for all of them, Unsplash (Unsplash License): unsplash.com/photos/i8JfQDc4Ha8.

## Google Maps & reviews (29 Nov 2026)
- Google Business profile used: "Bar Pizzeri Ha dhe Hesht" (place ChIJZwLfhjYzRRMRlbZfJTFnk1s), same phone 069 381 2566, at the plus code FF9P+W6.
- Site buttons: Get directions (Google Maps route), Open in Google Maps, Rate us on Google (opens the Google review form). Map embedded in the Contact section.
- The Google profile still shows hours 8:00-23:00 (varies by day); the website shows the owner's 12:00-22:00. Update the hours in Google Business Profile so both match.
