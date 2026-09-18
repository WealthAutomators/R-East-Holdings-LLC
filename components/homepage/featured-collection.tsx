"use client";

import Image from "next/image";
import Link from "next/link";
import { featuredCollection, homepageFeaturedSlugs } from "@/data/homepage";
import { getProductsBySlugs } from "@/data/products";
import { Container } from "@/components/ui/container";
import { ProductCard } from "@/components/product/product-card";
import { Button } from "@/components/ui/button";

export function FeaturedCollection() {
  const products = getProductsBySlugs(homepageFeaturedSlugs);
  const [lead, ...rest] = products;

  if (!lead) return null;

  return (
    <section className="py-16 md:py-24">
      <Container>
        <div className="mb-12 max-w-2xl">
          <p className="text-[11px] uppercase tracking-[0.26em] text-muted-foreground">Featured collection</p>
          <h2 className="mt-3 font-serif text-4xl md:text-5xl">{featuredCollection.title}</h2>
          <p className="mt-4 text-muted-foreground">{featuredCollection.description}</p>
        </div>
        <div className="grid gap-6 lg:grid-cols-12 lg:gap-8">
          <div className="lg:col-span-6">
            <ProductCard product={lead} featured />
          </div>
          <div className="grid grid-cols-2 gap-4 sm:gap-6 lg:col-span-6">
            {rest.slice(0, 4).map((product) => (
              <ProductCard key={product.id} product={product} />
            ))}
          </div>
        </div>
        <div className="mt-10">
          <Button asChild variant="outline">
            <Link href={`/categories/${featuredCollection.categorySlug}`}>Continue through Home</Link>
          </Button>
        </div>
      </Container>
    </section>
  );
}
