import { NavLink } from "@/types";
import { categories } from "./categories";

export const navigationLinks: NavLink[] = [
  { label: "Shop", href: "/shop" },
  {
    label: "Collections",
    href: "/categories",
    children: categories.map((c) => ({
      label: c.name,
      href: `/categories/${c.slug}`,
    })),
  },
  { label: "New Arrivals", href: "/new-arrivals" },
  { label: "Home", href: "/categories/home-living" },
  { label: "Everyday", href: "/categories/everyday" },
  { label: "Outdoor", href: "/categories/outdoor-living" },
  { label: "Travel", href: "/categories/travel" },
  { label: "Personal", href: "/categories/personal" },
];

export const footerLinks = {
  shop: [
    { label: "All Products", href: "/shop" },
    { label: "New Arrivals", href: "/new-arrivals" },
    { label: "Best Sellers", href: "/best-sellers" },
    { label: "On Sale", href: "/shop?sale=true" },
  ],
  collections: [
    { label: "Home", href: "/categories/home-living" },
    { label: "Kitchen & Dining", href: "/categories/kitchen-dining" },
    { label: "Outdoor Living", href: "/categories/outdoor-living" },
    { label: "Travel", href: "/categories/travel" },
    { label: "Personal", href: "/categories/personal" },
    { label: "Gifts", href: "/categories/gifts" },
  ],
  company: [
    { label: "About Us", href: "/about" },
    { label: "Contact Us", href: "/contact" },
    { label: "FAQs", href: "/faq" },
    { label: "Account", href: "/profile" },
  ],
  customerCare: [
    { label: "Track Order", href: "/track-order" },
    { label: "Returns", href: "/returns" },
    { label: "Shipping Policy", href: "/shipping" },
    { label: "Support", href: "/contact" },
  ],
  legal: [
    { label: "Privacy Policy", href: "/privacy" },
    { label: "Terms & Conditions", href: "/terms" },
    { label: "Refund Policy", href: "/refund" },
  ],
};

export const paymentMethods = [
  { name: "Visa", icon: "/payments/visa.svg" },
  { name: "Mastercard", icon: "/payments/mastercard.svg" },
  { name: "Amex", icon: "/payments/amex.svg" },
  { name: "PayPal", icon: "/payments/paypal.svg" },
  { name: "Apple Pay", icon: "/payments/apple-pay.svg" },
];
