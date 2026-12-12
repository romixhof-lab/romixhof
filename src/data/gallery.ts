export const galleryFilters = ["All", "Signature Dishes", "Biryani", "Tandoori", "Desserts", "Interiors", "Celebrations"] as const;

export const galleryItems = [
  { assetId: "chicken-biryani", title: "Zafaran Chicken Biryani", categories: ["Signature Dishes", "Biryani"] },
  { assetId: "boneless-mutton-biryani", title: "Zafaran Boneless Mutton Biryani", categories: ["Signature Dishes", "Biryani"] },
  { assetId: "mutton-marag", title: "Marag with Baby Khamiri Roti", categories: ["Signature Dishes"] },
  { assetId: "apricot-delight", title: "Romix Special Apricot Delight", categories: ["Signature Dishes", "Desserts"] },
  { assetId: "tandoori-platter", title: "Tandoori Specialities", categories: ["Tandoori"] },
  { assetId: "gallery-01", title: "A family biryani spread", categories: ["Biryani"] },
  { assetId: "gallery-02", title: "From the tandoor", categories: ["Tandoori"] },
  { assetId: "gallery-03", title: "A sweet finish", categories: ["Desserts"] },
  { assetId: "restaurant-interior-01", title: "Dining room ambience", categories: ["Interiors"] },
  { assetId: "restaurant-entrance", title: "A welcoming entrance", categories: ["Interiors"] },
  { assetId: "restaurant-celebrations", title: "A celebration setting", categories: ["Celebrations"] },
  { assetId: "gallery-04", title: "A table for gathering", categories: ["Celebrations"] },
] as const;
