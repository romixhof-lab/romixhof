export interface SiteConfiguration {
  restaurantName: string; brandName: string; tagline: string; addressLine1: string; addressLine2: string; locality: string; city: string; state: string; postalCode: string; country: string; countryCode: string; telephone: string; displayPhone: string; whatsappNumber: string; email: string;
  openingHours: { days: string; hours: string }[]; googleMapsLocationUrl: string; googleMapsEmbedUrl: string; googleMapsDirectionsUrl: string; googlePlaceId: string; instagramUrl: string;
  facebookUrl: string; youtubeUrl: string; googleBusinessProfileUrl: string; swiggyUrl: string;
  zomatoUrl: string; websiteUrl: string; canonicalUrl: string;
  features: { reservations: boolean; onlineOrdering: boolean; catering: boolean; cateringServices: boolean; offers: boolean };
  cuisine: string[];
  structuredOpeningHours: { days: string[]; opens: string; closes: string }[];
  seo: { indexingApproved: boolean; legalPagesApproved: boolean; structuredDataEnabled: boolean };
  marketing: { ga4MeasurementId: string; ga4Enabled: boolean; metaPixelId: string; metaPixelEnabled: boolean; integrationsApproved: boolean; consentManagementConfigured: boolean };
  buildEnvironment: string;
}
export const site: SiteConfiguration = {
  restaurantName: "Romix House of Flavours",
  brandName: "ROMIX",
  tagline: "HOUSE OF FLAVOURS",
  addressLine1: "OPP NSL ARENA",
  addressLine2: "Uppal – Ramanthapur Road",
  locality: "IDA Uppal",
  city: "Hyderabad",
  state: "Telangana",
  postalCode: "500039",
  country: "India",
  countryCode: "IN",
  telephone: "+917799455545",
  displayPhone: "77 99 45 55 45",
  whatsappNumber: "",
  email: "",
  openingHours: [] as { days: string; hours: string }[],
  googleMapsLocationUrl: "https://www.google.com/maps/search/?api=1&query=Romix+House+of+Flavours+Opp+NSL+Arena+Uppal+Hyderabad&query_place_id=ChIJg7JRiT-ZyzsRPu2mHEjgyNE",
  googleMapsEmbedUrl: "https://maps.google.com/maps?q=Romix%20House%20of%20Flavours%2C%20Opp%20NSL%20Arena%2C%20Uppal%2C%20Hyderabad%2C%20Telangana%20500039&z=17&output=embed",
  googleMapsDirectionsUrl: "https://www.google.com/maps/dir/?api=1&destination=Romix+House+of+Flavours+Opp+NSL+Arena+Uppal+Hyderabad&destination_place_id=ChIJg7JRiT-ZyzsRPu2mHEjgyNE",
  googlePlaceId: "ChIJg7JRiT-ZyzsRPu2mHEjgyNE",
  instagramUrl: "",
  facebookUrl: "",
  youtubeUrl: "",
  googleBusinessProfileUrl: "",
  swiggyUrl: "",
  zomatoUrl: "",
  websiteUrl: "https://romixhof.in",
  canonicalUrl: "",
  features: { reservations: false, onlineOrdering: false, catering: false, cateringServices: true, offers: false },
  cuisine: ["Indian", "Chinese"],
  structuredOpeningHours: [],
  seo: { indexingApproved: false, legalPagesApproved: false, structuredDataEnabled: true },
  marketing: { ga4MeasurementId: "", ga4Enabled: false, metaPixelId: "", metaPixelEnabled: false, integrationsApproved: false, consentManagementConfigured: false },
  buildEnvironment: import.meta.env.MODE,
};

export type SiteFeature = keyof typeof site.features;
export const isPublicRelease = import.meta.env.MODE === "release";
export const addressLines = [
  site.addressLine1,
  site.addressLine2,
  [site.locality, site.city].filter(Boolean).join(", "),
  [site.state && [site.state, site.postalCode].filter(Boolean).join(" – "), site.country].filter(Boolean).join(", "),
].filter(Boolean);
const destination = addressLines.join(", ");
const directionsParams = new URLSearchParams({ api: "1", destination });
if (site.googlePlaceId.trim()) directionsParams.set("destination_place_id", site.googlePlaceId.trim());
export const directionsUrl = destination ? site.googleMapsDirectionsUrl.trim() || `https://www.google.com/maps/dir/?${directionsParams}` : "";
const normalizeCanonicalOrigin = (value: string): string => {
  try {
    const url = new URL(value.trim());
    if (url.protocol !== "https:" || url.pathname !== "/" || url.search || url.hash || url.username || url.password) return "";
    return url.origin;
  } catch {
    return "";
  }
};
export const canonicalSiteUrl = normalizeCanonicalOrigin(site.canonicalUrl);
export const publicIndexingEnabled = isPublicRelease && site.seo.indexingApproved && Boolean(canonicalSiteUrl);
export const featureEnabled = (feature: SiteFeature) => {
  if (!isPublicRelease) return true;
  if (!site.features[feature]) return false;
  if (feature === "reservations" || feature === "catering") return Boolean(site.whatsappNumber);
  if (feature === "cateringServices") return Boolean(site.whatsappNumber || site.telephone);
  if (feature === "onlineOrdering") return Boolean(site.swiggyUrl || site.zomatoUrl || site.whatsappNumber || site.telephone);
  return true;
};
