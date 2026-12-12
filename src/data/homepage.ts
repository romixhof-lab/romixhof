export const heroSlides = [
  { assetId: "hero-tandoori-grill", mobileAssetId: "hero-tandoori-grill-mobile", eyebrow: "ROMIX · HOUSE OF FLAVOURS" },
  { assetId: "hero-biryani", mobileAssetId: "hero-biryani-mobile", eyebrow: "ROMIX · HOUSE OF FLAVOURS" },
  { assetId: "hero-chef-cooking", mobileAssetId: "hero-chef-cooking-mobile", eyebrow: "ROMIX · HOUSE OF FLAVOURS" },
] as const;

export const signatureDishes = [
  { name: "Unique Paneer Pasanda", assetId: "paneer-pasanda", verifyAvailabilityAndPrice: true, verifiedFromPdf: false },
  { name: "Zafaran Chicken", assetId: "chicken-biryani", verifiedFromPdf: true },
  { name: "Marag + Baby Khamiri Roti", assetId: "mutton-marag", verifiedFromPdf: true },
  { name: "Zafaran Boneless Mutton", assetId: "boneless-mutton-biryani", verifiedFromPdf: true },
  { name: "Romix Special Apricot Delight", assetId: "apricot-delight", verifiedFromPdf: true },
  { name: "Tandoori Specialities", assetId: "tandoori-platter", verifiedFromPdf: false },
] as const;

export const menuCards = [
  { name: "Lunch Menu", assetId: "menu-lunch", href: "/menu/lunch/" },
  { name: "Dinner Menu", assetId: "menu-dinner", href: "/menu/dinner/" },
  { name: "Drinks Menu", assetId: "menu-drinks", href: "/menu/drinks/" },
  { name: "Dessert Menu", assetId: "menu-desserts", href: "/menu/desserts/" },
] as const;

export const lunchSpecial = {
  days: "Monday to Friday",
  hours: "12 Noon to 3 PM IST",
  price: "Starting from Rs.199",
  serving: "For one person",
} as const;

export const menuPromises = [
  { text: "We do not use artificial food colours.", icon: "sparkles" },
  { text: "We use only RO water for cooking.", icon: "water" },
  { text: "Separate kitchen utensils are used for Vegetarian & Non-Vegetarian preparations.", icon: "utensils" },
  { text: "We use only Halal-certified meat.", icon: "halal" },
] as const;

export const menuPdfVerified = true;
