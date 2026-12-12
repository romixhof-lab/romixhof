# Digital marketing integrations

## Social profiles

Set confirmed Facebook, Instagram, YouTube, WhatsApp, and Google Business Profile URLs or number in `src/config/site.ts`. Blank values hide their links. The same configured profiles feed the footer and, when the canonical URL is configured, the Restaurant JSON-LD `sameAs` values. Use the official business profile URL, not a search result URL.

## Campaign URLs and UTM tags

Use lowercase, stable values and the standard fields below. Do not put a person's name, phone, email, order, or other personal information in any query value.

| Channel | `utm_source` | Example `utm_medium` | Example `utm_campaign` |
| --- | --- | --- | --- |
| Instagram | `instagram` | `social` or `paid_social` | `weekday_lunch_2026q4` |
| Facebook | `facebook` | `social` or `paid_social` | `family_gathering_2026q4` |
| Google advertisements | `google` | `cpc` | `lunch_search_2026q4` |
| WhatsApp | `whatsapp` | `messaging` | `menu_share_2026q4` |
| QR codes | `qr` | `offline` | `table_card_2026q4` |

Example:

```text
https://<approved-host>/offers/weekday-lunch/?utm_source=instagram&utm_medium=paid_social&utm_campaign=weekday_lunch_2026q4&utm_content=story_a
```

The browser helper forwards only allowlisted `utm_*` parameters to same-origin links. It does not persist them or append them to external destinations. Campaign routes and content are defined in `src/data/campaigns.ts`; the current entries are development samples. Replace sample copy with owner-approved terms, dates, eligibility and destination before setting `approval: "approved"` and enabling `features.offers` for release. A campaign must never imply an active discount or price before approval.

## Google Business Profile

Create or claim the real business profile at [Google Business Profile](https://business.google.com/add), then complete the verification method offered by Google. Google's [verification overview](https://support.google.com/business/answer/7107242?hl=en-IN) describes the process. Keep the name, address, phone, hours, website, menu URL, and photos consistent with information the owner has confirmed. Populate the site configuration only after confirming the business details and the correct profile URL.

## Google Search Console

Verify the approved canonical domain in [Search Console](https://search.google.com/search-console/about), then submit its sitemap after the public site is hosted and indexing has been approved. See [ownership verification](https://support.google.com/webmasters/answer/9008080?hl=en) and the [sitemap report](https://support.google.com/webmasters/answer/7451001). Recheck sitemap coverage and canonical selection after site changes.

## Campaign measurement

Keep tracking disabled until analytics approval and relevant consent handling are in place. Use aggregate campaign names and creative labels only. Do not include customer information in UTMs, analytics events, or third-party URLs.
