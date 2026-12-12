import { site } from "../config/site";

export const cateringServices = [
  "Corporate Catering",
  "Special Corporate Lunch Boxes",
  "Event & Party Catering",
  "Customised Food Packets",
  "Biryani Handi",
  "Other Catering Requirements",
] as const;

export const cateringCards = [
  {
    title: "Corporate Catering & Special Lunch Boxes",
    label: "Our Specialty",
    description: "Make every workday more flavourful with our specially curated corporate lunch boxes. Choose from vegetarian and non-vegetarian meal options, customised to suit your team's preferences and requirements.",
    occasions: ["Employee lunches", "Corporate meetings", "Business conferences", "Training programmes", "Office celebrations", "Recurring corporate meal requirements"],
    image: "catering-corporate-lunch-boxes",
    service: "Special Corporate Lunch Boxes",
    cta: "Enquire for Corporate Catering",
  },
  {
    title: "Event & Party Catering",
    label: "",
    description: "Celebrate life's special moments with customised vegetarian and non-vegetarian menus for gatherings ranging from 10 to 1,000 guests.",
    occasions: ["Birthday parties", "Family gatherings", "Weddings and receptions", "Housewarming ceremonies", "Anniversaries", "Social and community events"],
    image: "catering-event-buffet",
    service: "Event & Party Catering",
    cta: "Plan Your Event",
  },
  {
    title: "Customised Food Packets",
    label: "",
    description: "Convenient, individually packed meals prepared according to your food preferences, occasion, quantity and budget requirements.",
    occasions: ["Office events", "Conferences and seminars", "Group gatherings", "Community programmes", "Bulk meal requirements"],
    image: "catering-food-packets",
    service: "Customised Food Packets",
    cta: "Enquire for Food Packets",
  },
  {
    title: "Special Biryani Handi",
    label: "",
    description: "Bring the authentic taste of Romix to your celebrations with bulk Biryani Handi orders, available for gatherings starting from 25 guests. Chicken Biryani and Boneless Mutton Biryani are subject to confirmation.",
    occasions: ["Chicken Biryani", "Boneless Mutton Biryani", "Gatherings from 25 guests"],
    image: "catering-biryani-handi",
    service: "Biryani Handi",
    cta: "Enquire for Biryani Handi",
  },
] as const;

export const cateringFaqs = [
  ["What is the minimum number of guests for catering?", "Romix accepts catering enquiries starting from 10 guests."],
  ["Can Romix cater for large events?", "Yes, we cater for gatherings of up to 1,000 guests, subject to availability and arrangements."],
  ["Do you offer both vegetarian and non-vegetarian catering?", "Yes, we offer both vegetarian and non-vegetarian menu options."],
  ["Do you provide corporate lunch boxes?", "Yes, customised corporate lunch boxes are one of our specialties."],
  ["Can I order individual food packets?", "Yes, food packets can be customised according to your requirements."],
  ["What is the minimum order for Biryani Handi?", "Special Biryani Handi orders start from 25 guests."],
  ["Can I customise my catering menu?", "Yes, contact our team to discuss menu preferences, guest count and budget requirements."],
  ["How do I get a catering quotation?", `Complete the catering enquiry form or call our team at ${site.displayPhone}.`],
  ["Do you provide catering at my event location?", "Contact our team with your event location to confirm available catering and delivery arrangements."],
] as const;

