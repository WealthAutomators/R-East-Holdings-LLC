"use client";

import Image from "next/image";
import Link from "next/link";
import { motion } from "framer-motion";
import { livingCollections } from "@/data/homepage";
import { Container } from "@/components/ui/container";

export function CollectionsLiving() {
  return (
    <section className="pb-8 md:pb-12">
      <Container>
        <div className="mb-10 flex flex-col gap-3 md:flex-row md:items-end md:justify-between">
          <div>
            <p className="text-[11px] uppercase tracking-[0.26em] text-muted-foreground">Collections for living</p>
            <h2 className="mt-2 font-serif text-4xl md:text-5xl">Rooms, rituals, weekends</h2>
          </div>
          <Link href="/categories" className="text-sm tracking-wide text-primary underline-offset-4 hover:underline">
            All collections
          </Link>
        </div>
        <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-3 lg:gap-5">
          {livingCollections.map((collection, index) => (
            <motion.div
              key={collection.id}
              initial={{ opacity: 0, y: 16 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              transition={{ duration: 0.55, delay: index * 0.05 }}
            >
              <Link href={collection.href} className="group block">
                <div className="relative aspect-[4/5] overflow-hidden">
                  <Image
                    src={collection.image}
                    alt={collection.description}
                    fill
                    className="object-cover transition-transform duration-700 group-hover:scale-[1.04]"
                    sizes="(max-width: 768px) 100vw, 33vw"
                  />
                  <div className="absolute inset-0 bg-gradient-to-t from-foreground/55 via-transparent to-transparent" />
                  <div className="absolute inset-x-0 bottom-0 p-6 text-background">
                    <h3 className="font-serif text-3xl">{collection.name}</h3>
                    <p className="mt-1 text-sm text-background/85">{collection.description}</p>
                  </div>
                </div>
              </Link>
            </motion.div>
          ))}
        </div>
      </Container>
    </section>
  );
}
