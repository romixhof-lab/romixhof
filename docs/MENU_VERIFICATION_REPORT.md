# Menu verification report

## Source and method

Source: `reference/Romix Menu Revised.pdf` (11 pages). The PDF is image-only; automated text extraction returned no embedded text. Menu content below was transcribed by visually reviewing the page artwork. Prices and serving terms marked verified match the legible printed source. This is a transcription review, not owner approval of the current menu for future use; confirm the listed ambiguities before public release.

The source PDF is also available as the requested complete-menu download at `public/menus/romix-menu.pdf`. Its original upload remains preserved under `reference/`.

## Inventory

- 107 canonical regular menu records consolidated from 113 printed item/variant rows on pages 2–9; 105 are verified, and two require source clarification.
- 11 lunch combos transcribed from page 7, including weekday hours, serving quantity and notes.
- 5 bulk-order records transcribed from page 10: two handi packages with three serving-size prices each, and three sweets priced per kilogram.
- Six signature entries: four link to canonical records also present in the regular menu; two (Paneer Pasanda and the broad Tandoori Specialities label) are retained from the earlier site brief and marked `needs-review`, without invented prices.
- 121 verified canonical menu records: 105 regular records, 11 lunch combos and five bulk-order records. Signature references do not inflate this count.
- 11 explicitly unavailable price cells are stored as `null` with availability `unavailable`; the UI labels them “Not listed.” The Cool Drink & Water Bottle entry is shown as “On MRP,” without an invented numeric value.
- Supported price/serving variants in the source include Single, Full, Family, Jumbo, Half, With Bone, Boneless, Plain, Butter, ingredient/preparation options, 30–35 Pax, 50 Pax, 100 Pax, per kilogram and MRP.

## Manual verification required

- Page 3: the first starter row name is clipped/unclear (“65”); verify its name and option alignment.
- Page 3: verify the row alignment and category of the Ghee Roast Mutton price.
- Page 7: verify the printed “Dum Ka Chicken” wording in the mutton biryani lunch combo.
- Page 9: verify “Blue Angle” spelling and the asterisk on “Virgin Mojito / Strawberry / Green Apple *”.
- Page 6: source spells “Plane”; data normalizes this to “Plain” for the bread option.
- Page 8: dessert options and ingredients should be confirmed where the PDF gives no dietary label.
- Dietary classifications are unverified for 19 regular menu records and five bulk-order records. The signature dataset has one duplicate dietary-review reference (Apricot Delight) plus two site-brief entries that are not verified menu items. Only clear source labels participate in dietary filters.
- Paneer Pasanda is absent from the PDF and has no price. Tandoori Specialities is a category label, not a separately priced item in the PDF. Both remain review-only and are omitted from public-release homepage signatures.

## Data handling

Data is in `src/data/menu.json`, `src/data/lunch-combos.json`, `src/data/bulk-orders.json`, and `src/data/signature-dishes.json`. Every priced record includes its source page. Null/unavailable prices are not converted to zero. Dish records are static HTML at build time; search and dietary filters use lightweight browser JavaScript.
