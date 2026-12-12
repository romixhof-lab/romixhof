import type { APIRoute } from "astro";
import { canonicalSiteUrl, publicIndexingEnabled } from "../config/site";

export const prerender = true;
export const GET: APIRoute = () => {
  const body = publicIndexingEnabled
    ? `User-agent: *\nAllow: /\nSitemap: ${canonicalSiteUrl}/sitemap.xml\n`
    : "User-agent: *\nAllow: /\n";
  return new Response(body, { headers: { "Content-Type": "text/plain; charset=utf-8" } });
};
