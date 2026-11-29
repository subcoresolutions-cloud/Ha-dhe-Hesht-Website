/*
 * HA DHE HESHT — SITE SETTINGS  (business info, services, ordering rules)
 * The MENU is NOT here any more: edit data/menu.js (products, prices, sizes, extras, availability).
 * Source of initial data: public listings (Wolt, SE MENY, Instagram), checked 14 Oct 2026. Confirm everything before launch.
 */
window.HDH = {
  business: {
    name: "Ha dhe Hesht",
    tagline_sq: "Pica pa fjalë, shije me zë!",
    tagline_en: "Speechless pizza, flavor that speaks!",
    phoneDisplay: "069 381 2566",
    phoneInternational: "+355 69 381 2566",
    whatsappNumber: "355693812566",          // THE one place to change the order number (any format works; normalized for wa.me)
    city_sq: "Vlorë, Shqipëri",
    city_en: "Vlorë, Albania",
    landmarks_sq: "Pranë kryqëzimit të Omonias, ngjitur me Diambe Market, te këndi i shkollës private Internacional.",
    landmarks_en: "Near the Omonia intersection, next to Diambe Market, at the corner by the private International school.",
    plusCode: "FF9P+W6 Vlorë",
    // Google Business profile "Bar Pizzeri Ha dhe Hesht" (same phone; its coordinates match the plus code). Checked 29 Nov 2026.
    googlePlaceId: "ChIJZwLfhjYzRRMRlbZfJTFnk1s",
    geo: { lat: 40.4698534, lng: 19.4855084 },
    mapsUrl: "https://www.google.com/maps/search/?api=1&query=Bar%20Pizzeri%20Ha%20dhe%20Hesht%2C%20Vlor%C3%AB&query_place_id=ChIJZwLfhjYzRRMRlbZfJTFnk1s",
    directionsUrl: "https://www.google.com/maps/dir/?api=1&destination=Bar%20Pizzeri%20Ha%20dhe%20Hesht%2C%20Vlor%C3%AB&destination_place_id=ChIJZwLfhjYzRRMRlbZfJTFnk1s",
    reviewUrl: "https://search.google.com/local/writereview?placeid=ChIJZwLfhjYzRRMRlbZfJTFnk1s",
    instagramUrl: "https://www.instagram.com/hadhehesht/",
    instagramHandle: "@hadhehesht",
    woltUrl: "https://wolt.com/sq/alb/vlora/restaurant/pizzeria-ha-dhe-hesht",      // verified 27 Nov 2026
    foodiniUrl: "https://foodini.al/res/pizzeria_ha_dhe_hesht",                     // verified 27 Nov 2026 ("Pizzeria Ha dhe Hesht", Vlorë)
    // Opening hours: changed by the owner on 27 Nov 2026 to 12:00–22:00 (earlier 11:00–23:00).
    hours_sq: "Çdo ditë nga ora 12:00 deri në 22:00",
    hours_en: "Every day, 12:00–22:00",
    // Or a day-by-day list once confirmed, e.g. [{ days_sq:"E hënë – E diel", days_en:"Monday – Sunday", time:"11:00–23:00" }]. Overrides hours_sq/en when set.
    hoursList: null,
    // Optional contact details: leave null to hide them. Never add one that is not the business's own.
    email: null,
    // Optional exact street address (only once the owner confirms it).
    streetAddress_sq: null,
    streetAddress_en: null,
    // Embedded map: a Google Maps embed URL (https://www.google.com/maps/embed?pb=… or https://www.google.com/maps?…&output=embed). null = no map, just the buttons.
    mapEmbedUrl: "https://www.google.com/maps?q=Bar+Pizzeri+Ha+dhe+Hesht,+Vlor%C3%AB&ll=40.4698534,19.4855084&z=17&output=embed",
    // Payment methods: leave null until confirmed (nothing is shown).
    payment_sq: null,
    payment_en: null,
    // About-us text (editable). Only state things you can stand behind; add a real story/photos when you have them.
    about_sq: [
      "Ha dhe Hesht është pizzeri dhe bar në Vlorë, pranë kryqëzimit të Omonias. Në menu gjen pica, sanduiçe, krepa, mix e sallata, smoothie, lëngje frutash, pije freskuese dhe birra. Mund të na porosisni edhe në Wolt dhe Foodini!",
      "Emri e thotë vetë: kur pica është e mirë, fjalët teprojnë. Prandaj thënia jonë: “Pica pa fjalë, shije me zë!”. Disa nga artikujt e menusë mbajnë emrin e shtëpisë, si Pizza Ha & Hesht dhe Sanduiçi Ha & Hesht."
    ],
    about_en: [
      "Ha dhe Hesht is a pizzeria and bar in Vlorë, near the Omonia intersection. The menu has pizza, sandwiches, crepes, platters and salads, smoothies, fruit juices, soft drinks and beer. You can also order from us through Wolt and Foodini!",
      "The name says it all: when the pizza is good, words are too much. Hence our line: “Speechless pizza, flavor that speaks!”. A few menu items carry the house name, like the Ha & Hesht pizza and sandwich."
    ]
  },
  order: {
    currencyLabel: "ALL",                    // shown after amounts, e.g. 1.200 ALL
    orderPrefix: "HH",
    // Set "enabled" to false for a service the pizzeria does not offer.
    pickup:   { enabled: true },
    delivery: {
      enabled: true,
      // Each rule is applied ONLY once its own flag is true (a flag left out falls back to "verified").
      // Until the business confirms a value keep its flag false: the site then never adds it and shows "confirmed on WhatsApp".
      verified: false,
      feeVerified: true,                     // owner confirmed on 27 Nov 2026: 300 ALL per delivery order
      fee: 300,                              // number (lek) added to delivery orders, or null = "confirmed on WhatsApp"
      minOrderVerified: true,                // owner confirmed a 400 ALL minimum on 15 Oct 2026
      minOrder: 400,                         // number (lek) minimum for delivery orders, or null = none
      requireLocation: false,                // true = customers must also give location details / a map link for delivery
      area_sq: null,                         // delivery area text once confirmed, e.g. "Vlorë qendër"
      area_en: null,
      note_sq: "Dërgesa kushton 300 lekë për çdo porosi. Zona e dërgesës konfirmohet nga pizzeria në WhatsApp.",
      note_en: "Delivery costs 300 lek per order. The delivery area is confirmed by the pizzeria on WhatsApp."
    }
  }
};
