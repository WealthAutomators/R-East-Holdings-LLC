"use client";

import Image from "next/image";
import Link from "next/link";
import { seasonalEditorial } from "@/data/homepage";
import { getProductsBySlugs } from "@/data/products";
import { Container } from "@/components/ui/container";
import { ProductCard } from "@/components/product/product-card";
import { Button } from "@/components/ui/button";

export function SeasonalEditorial() {
  const products = getProductsBySlugs(seasonalEditorial.productSlugs);

  return (
    <section className="py-16 md:py-24">
      <Container>
        <div className="grid gap-0 overflow-hidden border border-border lg:grid-cols-12">
          <div className="relative aspect-[4/3] lg:col-span-7 lg:aspect-auto">
            <Image
              src={seasonalEditorial.image}
              alt={seasonalEditorial.imageAlt}
              fill
              className="object-cover"
              sizes="(max-width: 1024px) 100vw, 58vw"
            />
          </div>
          <div className="flex flex-col justify-between bg-card p-8 lg:col-span-5 lg:p-12">
            <div>
              <p className="text-[11px] uppercase tracking-[0.26em] text-muted-foreground">{seasonalEditorial.eyebrow}</p>
              <h2 className="mt-4 font-serif text-4xl leading-tight md:text-5xl">{seasonalEditorial.title}</h2>
              <p className="mt-5 text-muted-foreground leading-relaxed">{seasonalEditorial.description}</p>
              <Button asChild className="mt-8">
                <Link href={seasonalEditorial.ctaLink}>{seasonalEditorial.ctaText}</Link>
              </Button>
            </div>
            <div className="mt-10 grid grid-cols-2 gap-4">
              {products.slice(0, 2).map((product) => (
                <ProductCard key={product.id} product={product} />
              ))}
            </div>
          </div>
        </div>
        <div className="-mt-px grid grid-cols-2 border border-t-0 border-border md:grid-cols-2">
          {products.slice(2).map((product) => (
            <div key={product.id} className="border-border p-4 md:border-r md:last:border-r-0 md:p-6">
              <ProductCard product={product} />
            </div>
          ))}
        </div>
      </Container>
    </section>
  );
}
