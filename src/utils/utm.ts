const allowedCampaignParams = new Set(["utm_source", "utm_medium", "utm_campaign", "utm_term", "utm_content", "utm_id"]);

export function campaignParams(search: string): [string, string][] {
  const params = new URLSearchParams(search);
  return [...params.entries()].filter(([key, value]) => allowedCampaignParams.has(key.toLowerCase()) && value.length <= 200);
}

export function preserveCampaignParams(anchor: HTMLAnchorElement, search: string, origin: string): void {
  const entries = campaignParams(search);
  if (!entries.length || !anchor.href) return;
  const link = new URL(anchor.href, origin);
  if (link.origin !== origin || link.hash && !link.pathname) return;
  for (const [key, value] of entries) if (!link.searchParams.has(key)) link.searchParams.set(key, value);
  anchor.href = `${link.pathname}${link.search}${link.hash}`;
}
