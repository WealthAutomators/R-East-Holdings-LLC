"use client";

import Image from "next/image";
import Link from "next/link";
import { outdoorWeekend } from "@/data/homepage";
import { getProductsBySlugs } from "@/data/products";
import { Container } from "@/components/ui/container";
import { ProductCard } from "@/components/product/product-card";
import { Button } from "@/components/ui/button";

export function OutdoorWeekend() {
  const products = getProductsBySlugs(outdoorWeekend.productSlugs);

  return (
    <section className="bg-forest py-16 text-primary-foreground md:py-24">
      <Container>
        <div className="grid gap-10 lg:grid-cols-12 lg:items-end">
          <div className="lg:col-span-5">
            <p className="text-[11px] uppercase tracking-[0.26em] text-primary-foreground/70">{outdoorWeekend.eyebrow}</p>
            <h2 className="mt-3 font-serif text-4xl md:text-5xl">{outdoorWeekend.title}</h2>
            <p className="mt-5 max-w-md text-primary-foreground/80 leading-relaxed">{outdoorWeekend.description}</p>
            <Button asChild className="mt-8 bg-background text-foreground hover:bg-parchment">
              <Link href={outdoorWeekend.ctaLink}>{outdoorWeekend.ctaText}</Link>
            </Button>
          </div>
          <div className="relative aspect-[16/10] overflow-hidden lg:col-span-7">
            <Image
              src={outdoorWeekend.image}
              alt={outdoorWeekend.imageAlt}
              fill
              className="object-cover"
              sizes="(max-width: 1024px) 100vw, 58vw"
            />
          </div>
        </div>
        <div className="mt-12 grid grid-cols-2 gap-4 md:grid-cols-3 lg:grid-cols-6">
          {products.map((product) => (
            <div key={product.id} className="[&_.text-foreground]:text-primary-foreground [&_.text-muted-foreground]:text-primary-foreground/70">
              <ProductCard product={product} />
            </div>
          ))}
        </div>
      </Container>
    </section>
  );
}
