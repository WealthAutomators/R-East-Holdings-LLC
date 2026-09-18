import { Feature, HeroSlide, LifestyleCollection, PromoBanner } from "@/types";

export const utilityBarMessage =
  "Complimentary shipping on orders over $75 · Thoughtfully packed from Doylestown, Pennsylvania";

export const heroSlides: HeroSlide[] = [
  {
    id: "1",
    image: "/hero/countryside-home.jpg",
    headline: "Modern Living, Quietly Kept",
    description:
      "Useful, beautiful things for the house, the table, and the hours in between — curated for contemporary countryside living.",
    ctaText: "Shop the House",
    ctaLink: "/shop",
    secondaryCtaText: "The East Edit",
    secondaryCtaLink: "/shop?sale=true",
  },
];

export const brandIntro = {
  eyebrow: "R East Holdings LLC",
  title: "A considered edit for the way a house actually lives.",
  description:
    "We gather well-made objects for cooking, gathering, rest, and weekend hours outside. Nothing ornamental for its own sake — just goods that earn their place.",
};

export const livingCollections: LifestyleCollection[] = [
  {
    id: "at-home",
    name: "At Home",
    href: "/categories/home-living",
    image: "/collections/at-home.jpg",
    description: "Linens, light, and rooms that feel finished.",
  },
  {
    id: "gather",
    name: "Gather",
    href: "/categories/kitchen-dining",
    image: "/collections/gather.jpg",
    description: "The table, the kitchen, the extra setting.",
  },
  {
    id: "everyday",
    name: "Everyday",
    href: "/categories/everyday",
    image: "/collections/everyday.jpg",
    description: "Quiet tools for the week as it actually unfolds.",
  },
  {
    id: "away",
    name: "Away",
    href: "/categories/travel",
    image: "/collections/away.jpg",
    description: "Overnight bags and the ease of leaving.",
  },
  {
    id: "outdoor",
    name: "Outdoor",
    href: "/categories/outdoor-living",
    image: "/collections/outdoor.jpg",
    description: "Terrace hours, garden work, a slower weekend.",
  },
  {
    id: "personal",
    name: "Personal",
    href: "/categories/personal",
    image: "/collections/personal.jpg",
    description: "Bath, scent, and the private shelf.",
  },
];

export const features: Feature[] = [
  {
    id: "1",
    icon: "truck",
    title: "Thoughtful Shipping",
    description: "Free shipping on orders over $75, packed with care from Pennsylvania.",
  },
  {
    id: "2",
    icon: "shield",
    title: "Secure Checkout",
    description: "Your payment information is protected with industry-standard encryption.",
  },
  {
    id: "3",
    icon: "rotate",
    title: "Easy Returns",
    description: "30-day returns on most items, with a process that stays simple.",
  },
  {
    id: "4",
    icon: "headphones",
    title: "A Real Person",
    description: "Write us any weekday. We answer from Doylestown, not a script.",
  },
  {
    id: "5",
    icon: "star",
    title: "Chosen, Not Stocked",
    description: "Every product is selected for use, design, and how it lives in a house.",
  },
];

export const dealsEndTime = new Date(Date.now() + 1000 * 60 * 60 * 18).toISOString();

export const homepageDealsSlugs = [
  "considered-gift-box",
  "bath-towel-set",
  "sunglasses-classic",
  "hammered-copper-kettle",
] as const;

export const homepageBestsellerSlugs = [
  "meadow-linen-duvet",
  "celadon-fluted-dish",
  "east-weekender",
  "everyday-ceramic-mug",
  "riverstone-knit-throw",
  "beeswax-scented-candle",
  "hearth-cast-iron-skillet",
  "organic-cotton-tee",
] as const;

export const homepageFeaturedSlugs = [
  "meadow-linen-duvet",
  "studio-ceramic-planter",
  "walnut-serving-board",
  "brass-stem-table-lamp",
  "east-weekender",
  "heritage-leather-belt",
] as const;

export const homepageNewArrivalSlugs = [
  "beeswax-scented-candle",
  "leather-messenger",
  "steep-ceramic-teapot",
  "meadow-picnic-blanket",
  "quiet-hours-diffuser",
  "railroad-stripe-trousers",
] as const;

export const eastEdit = {
  eyebrow: "The East Edit",
  title: "Chosen for use, not display.",
  description:
    "A small selection around utility, comfort, and the kind of quality you notice in the hand. These are the pieces we would keep in a Doylestown house.",
  image: "/editorial/east-edit.jpg",
  imageAlt: "Bright living room with wood beams, arched windows, and a quiet seating arrangement",
  ctaText: "Shop the Edit",
  ctaLink: "/shop",
  productSlugs: [
    "harewood-ceramic-vase",
    "linen-hardcover-journal",
    "morning-pour-over-set",
    "wool-wrap-scarf",
  ] as const,
};

export const homeGather = {
  eyebrow: "Home + Gather",
  title: "The kitchen, then the table.",
  description:
    "Tableware, wood, glass, and the tools that make a meal feel looked after — whether it is Tuesday soup or a longer Saturday.",
  image: "/editorial/home-gather.jpg",
  imageAlt: "Contemporary kitchen with a long island, open shelves, and garden light beyond",
  ctaText: "Shop Kitchen & Dining",
  ctaLink: "/categories/kitchen-dining",
  productSlugs: [
    "celadon-fluted-dish",
    "harvest-serving-bowl",
    "stemware-wine-glasses",
    "walnut-serving-board",
    "matte-flatware-set",
    "steep-ceramic-teapot",
  ] as const,
};

export const outdoorWeekend = {
  eyebrow: "Outdoor + Weekend",
  title: "Hours spent just beyond the door.",
  description:
    "Picnic cloths, a terrace hammock, a bag for two nights. Recreation as a lifestyle — not a gear closet.",
  image: "/editorial/outdoor-weekend.jpg",
  imageAlt: "Sunlit sitting room opening to trees, with leather seating and a woven chair",
  ctaText: "Shop Outdoor & Travel",
  ctaLink: "/categories/outdoor-living",
  productSlugs: [
    "meadow-picnic-blanket",
    "weekend-picnic-basket",
    "terrace-hammock",
    "east-weekender",
    "canvas-daypack",
    "garden-watering-can",
  ] as const,
};

export const seasonalEditorial = {
  eyebrow: "Seasonal Living",
  title: "The house at a slower pace.",
  description:
    "Lower light, a heavier throw, something simmering. A short list for the season as it actually arrives in Bucks County — not a theme, just a shift.",
  image: "/editorial/seasonal.jpg",
  imageAlt: "Candlelit dining table set for a slow seasonal evening",
  ctaText: "Shop Seasonal Layers",
  ctaLink: "/categories/home-living",
  productSlugs: [
    "riverstone-knit-throw",
    "beeswax-scented-candle",
    "wool-wrap-scarf",
    "arc-floor-lamp",
  ] as const,
};

export const promotionalBanner: PromoBanner = {
  id: "1",
  title: "A quieter kind of useful.",
  description: "Take 10% off with code SAVE10 — on pieces chosen to be lived with, not rotated out.",
  buttonText: "Browse the Shop",
  buttonLink: "/shop",
  image: "/banners/open-plan-living.jpg",
};

export const aboutSection = {
  title: "Built around the house, not the catalog.",
  description:
    "R East Holdings LLC began as a way to gather well-made things in one place — for kitchens, guest rooms, porches, and the bag by the door. We are based in Doylestown, and we still choose every piece as if it were going into a house we know.",
  checklist: [
    "Selected for daily use, not novelty",
    "Materials that age honestly",
    "Packed and shipped with care",
    "A person on the other end of the email",
  ],
  buttonText: "Our Story",
  buttonLink: "/about",
  image: "/banners/living-with-patio.jpg",
};

export const brandPhilosophy = {
  eyebrow: "How we choose",
  title: "Comfort, quality, and a little restraint.",
  description:
    "If an object is not useful, beautiful, or kind to live with, it does not belong here. We prefer natural materials, honest construction, and design that recedes until you need it.",
  image: "/editorial/philosophy.jpg",
  imageAlt: "Round dining table by tall windows looking onto trees and a lawn",
  points: [
    { title: "Thoughtful selection", body: "Fewer things, chosen with a house in mind." },
    { title: "Modern comfort", body: "Soft where it should be. Structured where it must be." },
    { title: "Everyday usefulness", body: "If it only works on a photoshoot, we pass." },
    { title: "Quiet quality", body: "You feel it in the weight, the seam, the glaze." },
  ],
};

export const featuredCollection = {
  title: "A few pieces, given room",
  description: "Not a wall of sameness — a short, considered arrangement from the current house.",
  bannerImage: "/banners/open-plan-living.jpg",
  categorySlug: "home-living",
};

export const bestSellerTabs = [
  { label: "All", slug: "all" },
  { label: "Home", slug: "home-living" },
  { label: "Kitchen", slug: "kitchen-dining" },
  { label: "Personal", slug: "personal" },
  { label: "Travel", slug: "travel" },
];

export const newsletter = {
  title: "Notes from the house",
  description: "New arrivals, a seasonal shortlist, and the occasional quiet offer. No weekly noise.",
  placeholder: "Your email address",
  buttonText: "Subscribe",
};

export const sortOptions = [
  { value: "featured", label: "Featured" },
  { value: "newest", label: "Newest" },
  { value: "price-asc", label: "Price: Low to High" },
  { value: "price-desc", label: "Price: High to Low" },
  { value: "rating", label: "Top Rated" },
];
