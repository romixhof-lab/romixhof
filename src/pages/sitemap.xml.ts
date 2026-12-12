import type { APIRoute } from "astro";
import { canonicalSiteUrl, featureEnabled, publicIndexingEnabled, site } from "../config/site";
import { campaignLandingPages } from "../data/campaigns";

export const prerender = true;
const xml = (value: string) => value.replaceAll("&", "&amp;").replaceAll("<", "&lt;").replaceAll(">", "&gt;").replaceAll('"', "&quot;").replaceAll("'", "&apos;");

export const GET: APIRoute = () => {
  const paths = new Set<string>();
  if (publicIndexingEnabled) {
    ["/", "/menu/", "/menu/lunch/", "/menu/dinner/", "/menu/drinks/", "/menu/desserts/", "/about/", "/contact/", "/gallery/"].forEach((path) => paths.add(path));
    if (featureEnabled("reservations")) paths.add("/reserve/");
    if (featureEnabled("cateringServices")) paths.add("/catering");
    if (featureEnabled("onlineOrdering")) { paths.add("/order/"); paths.add("/order/online/"); }
    if (featureEnabled("catering")) paths.add("/order/catering/");
    if (featureEnabled("offers")) {
      const approvedCampaigns = campaignLandingPages.filter((campaign) => campaign.approval === "approved");
      if (approvedCampaigns.length) {
        paths.add("/offers/");
        approvedCampaigns.forEach((campaign) => paths.add(`/offers/${campaign.slug}/`));
      }
    }
    if (site.seo.legalPagesApproved) { paths.add("/privacy/"); paths.add("/terms/"); }
  }
  const entries = [...paths].map((path) => `  <url><loc>${xml(`${canonicalSiteUrl}${path}`)}</loc></url>`).join("\n");
  const body = `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">${entries ? `\n${entries}\n` : ""}</urlset>\n`;
  return new Response(body, { headers: { "Content-Type": "application/xml; charset=utf-8" } });
};
