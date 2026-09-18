import { HeroBanner } from "@/components/homepage/hero-banner";
import { BrandIntro } from "@/components/homepage/brand-intro";
import { CollectionsLiving } from "@/components/homepage/collections-living";
import { FeaturedCollection } from "@/components/homepage/featured-collection";
import { EastEdit } from "@/components/homepage/east-edit";
import { NewArrivals } from "@/components/homepage/new-arrivals";
import { HomeGather } from "@/components/homepage/home-gather";
import { OutdoorWeekend } from "@/components/homepage/outdoor-weekend";
import { BestSellers } from "@/components/homepage/best-sellers";
import { SeasonalEditorial } from "@/components/homepage/seasonal-editorial";
import { PromotionalBanner } from "@/components/homepage/promotional-banner";
import { BrandPhilosophy } from "@/components/homepage/brand-philosophy";
import { Newsletter } from "@/components/homepage/newsletter";

export default function HomePage() {
  return (
    <>
      <HeroBanner />
      <BrandIntro />
      <CollectionsLiving />
      <FeaturedCollection />
      <EastEdit />
      <NewArrivals />
      <HomeGather />
      <OutdoorWeekend />
      <BestSellers />
      <SeasonalEditorial />
      <PromotionalBanner />
      <BrandPhilosophy />
      <Newsletter />
    </>
  );
}
