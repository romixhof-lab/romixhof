export const menuCategories = [
  "soups",
  "tandoori-starters",
  "starters",
  "indian-main-course",
  "chinese",
  "biryani",
  "breads",
  "lunch-special-combos",
  "desserts",
  "add-ons",
  "mojitos-and-beverages",
  "bulk-orders",
] as const;

export type MenuCategory = (typeof menuCategories)[number];
export type DietaryClassification = "vegetarian" | "non-vegetarian" | "vegan" | "contains-egg" | "multiple" | "unverified";
export type DietaryReviewStatus = "verified" | "needs-review" | "not-applicable";
export type MenuAvailability = "available" | "unavailable" | "unknown" | "sample-only";
export type MenuVerificationStatus = "verified" | "needs-review" | "development-sample" | "missing";
export type MenuPriceVariantLabel =
  | "Single" | "Full" | "Family" | "Jumbo" | "Half" | "With Bone" | "Boneless"
  | "Plain" | "Butter" | "Veg" | "Paneer" | "Mushroom" | "Egg" | "Chicken" | "Prawns"
  | "Normal" | "Zafaran" | "Tikka" | "Haralia" | "Malai" | "Corn" | "Kurkure" | "Peri Peri" | "Dry" | "In Sauce"
  | "Tandoori preparation" | "30-35 Pax" | "50 Pax" | "100 Pax" | "Per kilogram" | "MRP";

export interface MenuPriceVariant {
  label: MenuPriceVariantLabel | string;
  price: number | null;
  priceDisplay?: string | null;
  servingQuantity: string | null;
  dietaryClassification?: DietaryClassification;
  availability: MenuAvailability;
  sourcePdfPage: number | null;
  verificationStatus: MenuVerificationStatus;
}

export interface MenuItemData {
  id: string;
  sourceMenuItemId?: string | null;
  name: string;
  category: MenuCategory;
  subcategory: string | null;
  description: string | null;
  notes?: string | null;
  sourceName?: string | null;
  dietaryClassification: DietaryClassification;
  dietaryReviewStatus: DietaryReviewStatus;
  currency: "INR";
  price: number | null;
  priceDisplay?: string | null;
  priceVariants: MenuPriceVariant[];
  servingQuantity: string | null;
  imageAssetId: string | null;
  signatureDish: boolean;
  availability: MenuAvailability;
  sourcePdfPage: number | null;
  verificationStatus: MenuVerificationStatus;
}

export interface MenuDataset {
  schemaVersion: number;
  dataStatus: "verified" | "development-sample" | "incomplete";
  sourcePdf: string | null;
  notice: string;
  items: MenuItemData[];
}
