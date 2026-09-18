"use client";

import Image from "next/image";
import Link from "next/link";
import { eastEdit } from "@/data/homepage";
import { getProductsBySlugs } from "@/data/products";
import { Container } from "@/components/ui/container";
import { ProductCard } from "@/components/product/product-card";
import { Button } from "@/components/ui/button";

export function EastEdit() {
  const products = getProductsBySlugs(eastEdit.productSlugs);

  return (
    <section className="bg-card py-16 md:py-24">
      <Container>
        <div className="grid items-start gap-10 lg:grid-cols-12 lg:gap-14">
          <div className="relative aspect-[4/5] overflow-hidden lg:col-span-6 lg:aspect-auto lg:min-h-[640px]">
            <Image
              src={eastEdit.image}
              alt={eastEdit.imageAlt}
              fill
              className="object-cover"
              sizes="(max-width: 1024px) 100vw, 50vw"
            />
          </div>
          <div className="lg:col-span-6">
            <p className="text-[11px] uppercase tracking-[0.26em] text-muted-foreground">{eastEdit.eyebrow}</p>
            <h2 className="mt-3 font-serif text-4xl md:text-5xl">{eastEdit.title}</h2>
            <p className="mt-5 max-w-lg text-muted-foreground leading-relaxed">{eastEdit.description}</p>
            <Button asChild className="mt-8">
              <Link href={eastEdit.ctaLink}>{eastEdit.ctaText}</Link>
            </Button>
            <div className="mt-10 grid grid-cols-2 gap-4 sm:gap-6">
              {products.map((product) => (
                <ProductCard key={product.id} product={product} />
              ))}
            </div>
          </div>
        </div>
      </Container>
    </section>
  );
}
