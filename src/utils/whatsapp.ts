export interface EnquiryMessage {
  kind: string;
  name: string;
  date?: string;
  time?: string;
  guests?: string;
  packageName?: string;
  details?: string;
}

export function buildWhatsAppHref(phone: string, message: string): string | null {
  const number = phone.replace(/\D/g, "");
  return number ? `https://wa.me/${number}?text=${encodeURIComponent(message)}` : null;
}

export function formatEnquiryMessage(enquiry: EnquiryMessage): string {
  const lines = [
    `Romix ${enquiry.kind} enquiry`,
    `Name: ${enquiry.name}`,
    enquiry.date && `Preferred date: ${enquiry.date}`,
    enquiry.time && `Preferred time: ${enquiry.time}`,
    enquiry.guests && `Guests: ${enquiry.guests}`,
    enquiry.packageName && `Package: ${enquiry.packageName}`,
    enquiry.details && `Additional requests: ${enquiry.details}`,
    "Please confirm availability with me.",
  ];
  return lines.filter(Boolean).join("\n");
}
