import { featureEnabled } from "../config/site";

export interface NavigationItem { label: string; href: string; feature?: "reservations" | "onlineOrdering" | "catering" | "cateringServices"; children?: NavigationItem[] }
const items: NavigationItem[] = [
  { label: "Home", href: "/" },
  { label: "Menus", href: "/menu/", children: [
    { label: "Lunch Menu", href: "/menu/lunch/" }, { label: "Dinner Menu", href: "/menu/dinner/" },
    { label: "Drinks Menu", href: "/menu/drinks/" }, { label: "Dessert Menu", href: "/menu/desserts/" },
  ] },
  { label: "Catering Services", href: "/catering/", feature: "cateringServices" },
  { label: "Order", href: "/order/", children: [
    { label: "Order Online", href: "/order/online/", feature: "onlineOrdering" },
    { label: "Order Catering", href: "/order/catering/", feature: "catering" },
  ] },
  { label: "Restaurant", href: "/about/", children: [
    { label: "About", href: "/about/" }, { label: "Contact", href: "/contact/" },
  ] },
  { label: "Gallery", href: "/gallery/" },
  { label: "Locate Us", href: "/#locate-us" },
  { label: "Reserve", href: "/reserve/", feature: "reservations" },
];
export const navigation = items.flatMap((item) => {
  const visibleChildren = item.children?.filter((child) => !child.feature || featureEnabled(child.feature));
  if (item.feature && !featureEnabled(item.feature)) return [];
  if (item.children) return visibleChildren?.length ? [{ ...item, children: visibleChildren }] : [];
  return [item];
});
