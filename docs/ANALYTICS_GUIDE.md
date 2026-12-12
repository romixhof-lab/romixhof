# Analytics and consent

## Default behavior

GA4 and Meta Pixel are off by default. The application does not load either vendor script unless it is a public release, indexing has been approved, the integration has separate owner approval, consent management is configured, the relevant integration flag and ID are valid, and consent is granted. No marketing tracker runs in development or local production preview.

There is no consent-management interface included. A consent platform must dispatch a browser event after a visitor makes an applicable choice:

```js
window.dispatchEvent(new CustomEvent("romix:consent", {
  detail: { analytics: true, marketing: false }
}));
```

Only set a consent field to `true` after the visitor has made the corresponding choice. Do not dispatch an affirmative event by default. Follow the legal and consent requirements that apply to the business and visitors before enabling trackers.

## GA4 setup

After approval, set `marketing.ga4MeasurementId` (format `G-...`), `marketing.ga4Enabled`, `marketing.integrationsApproved`, and `marketing.consentManagementConfigured` in `src/config/site.ts`. Confirm the consent platform and privacy disclosures before enabling. GA4 uses `send_page_view: false`; the integration sends page view only after analytics consent.

## Meta Pixel setup

After separate marketing approval, configure `marketing.metaPixelId` and `marketing.metaPixelEnabled`. Meta Pixel loads only when the consent event has `marketing: true`. Verify that the selected consent category and privacy disclosures cover the integration.

## Events

The allowlisted events are `menu_view`, `menu_category_click`, `menu_pdf_download`, `signature_dish_click`, `whatsapp_click`, `reservation_enquiry_click`, `call_click`, `directions_click`, `bulk_order_enquiry_click`, `order_platform_click`, and `social_profile_click`.

Event parameters are restricted to short labels, menu type, category, and platform. Form values, names, phone numbers, email addresses, special requests, WhatsApp message contents, and other customer details must never be sent to analytics. Do not add fields to `safeParams` without a privacy review.

## Validation

Before enabling integrations, test with vendor debug tools and a consent test profile. Confirm no vendor scripts load before consent, denied consent stays denied, events contain no customer-entered data, and consent withdrawal updates the Google consent state and revokes Meta Pixel consent. Keep integration IDs empty in development and preview builds. See Google's [Consent Mode guidance](https://developers.google.com/tag-platform/security/guides/consent) when integrating a consent platform.
