export type CampaignApproval = "development-only" | "approved";
export interface CampaignLandingPage {
  slug: string;
  title: string;
  summary: string;
  assetId: string;
  approval: CampaignApproval;
}

// These are layout samples only. Add verified copy and mark approved after owner sign-off.
export const campaignLandingPages: CampaignLandingPage[] = [
  { slug: "weekday-lunch", title: "Weekday Lunch", summary: "A sample campaign landing page. Offer details are pending approval.", assetId: "promotion-lunch-combo", approval: "development-only" },
  { slug: "family-biryani", title: "Family Biryani", summary: "A sample campaign landing page. Offer details are pending approval.", assetId: "promotion-family-biryani", approval: "development-only" },
];
