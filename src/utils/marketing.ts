import { isPublicRelease, publicIndexingEnabled, site } from "../config/site";

const ga4Id = site.marketing.ga4MeasurementId.trim();
const pixelId = site.marketing.metaPixelId.trim();
const marketingApproved = isPublicRelease && publicIndexingEnabled && site.marketing.integrationsApproved && site.marketing.consentManagementConfigured;
const ga4Enabled = marketingApproved && site.marketing.ga4Enabled && /^G-[A-Z0-9]+$/i.test(ga4Id);
const pixelEnabled = marketingApproved && site.marketing.metaPixelEnabled && /^\d{5,20}$/.test(pixelId);
const eventNames = new Set([
  "menu_view", "menu_category_click", "menu_pdf_download", "signature_dish_click", "whatsapp_click",
  "reservation_enquiry_click", "call_click", "directions_click", "bulk_order_enquiry_click",
  "order_platform_click", "social_profile_click",
]);
const allowedParams = new Set(["menu_type", "category", "label", "platform", "campaign"]);

interface ConsentDetail { analytics?: boolean; marketing?: boolean }
type Gtag = (...args: unknown[]) => void;
type Fbq = (...args: unknown[]) => void;
declare global {
  interface Window {
    dataLayer?: unknown[];
    gtag?: Gtag;
    fbq?: Fbq;
  }
}

function safeParams(params: Record<string, unknown>): Record<string, string> {
  return Object.fromEntries(Object.entries(params)
    .filter(([key, value]) => allowedParams.has(key) && typeof value === "string" && value.length <= 100)
    .map(([key, value]) => [key, String(value)]));
}

export function trackMarketingEvent(name: string, params: Record<string, unknown> = {}): void {
  if (!eventNames.has(name)) return;
  const payload = safeParams(params);
  window.gtag?.("event", name, payload);
  if (window.fbq) window.fbq("trackCustom", name, payload);
}

export function initializeMarketingIntegrations(): void {
  if (!ga4Enabled && !pixelEnabled) return;
  window.addEventListener("romix:consent", (event) => {
    const consent = (event as CustomEvent<ConsentDetail>).detail;
    if (!consent || typeof consent !== "object") return;
    if (window.gtag && consent.analytics === false) {
      window.gtag("consent", "update", { analytics_storage: "denied", ad_storage: "denied", ad_user_data: "denied", ad_personalization: "denied" });
    }
    if (window.fbq && consent.marketing === false) window.fbq("consent", "revoke");
    if (ga4Enabled && consent.analytics === true && !window.gtag) {
      window.dataLayer = window.dataLayer ?? [];
      window.gtag = (...args) => window.dataLayer?.push(args);
      window.gtag("consent", "default", { analytics_storage: "denied", ad_storage: "denied", ad_user_data: "denied", ad_personalization: "denied" });
      window.gtag("js", new Date());
      window.gtag("config", ga4Id, { send_page_view: false });
      const script = document.createElement("script");
      script.async = true;
      script.src = `https://www.googletagmanager.com/gtag/js?id=${encodeURIComponent(ga4Id)}`;
      document.head.append(script);
      window.gtag("consent", "update", { analytics_storage: "granted" });
      window.gtag("event", "page_view");
      const page = document.querySelector<HTMLElement>("[data-analytics-page]");
      if (page?.dataset.analyticsPage) {
        const menuType = page.dataset.analyticsMenuType;
        window.gtag("event", page.dataset.analyticsPage, menuType ? { menu_type: menuType } : {});
      }
    }
    if (pixelEnabled && consent.marketing === true && !window.fbq) {
      const queue = ((...args: unknown[]) => { queue.calls.push(args); }) as Fbq & { calls: unknown[][] };
      queue.calls = [];
      window.fbq = queue;
      const script = document.createElement("script");
      script.async = true;
      script.src = "https://connect.facebook.net/en_US/fbevents.js";
      document.head.append(script);
      window.fbq("init", pixelId);
      window.fbq("consent", "grant");
      window.fbq("track", "PageView");
    }
    if (window.fbq && consent.marketing === true) window.fbq("consent", "grant");
  });
}
