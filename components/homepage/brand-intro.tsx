"use client";

import { motion } from "framer-motion";
import { brandIntro } from "@/data/homepage";
import { Container } from "@/components/ui/container";

export function BrandIntro() {
  return (
    <section className="py-20 md:py-28">
      <Container>
        <motion.div
          className="mx-auto max-w-3xl text-center"
          initial={{ opacity: 0, y: 16 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true, margin: "-80px" }}
          transition={{ duration: 0.7 }}
        >
          <p className="text-[11px] uppercase tracking-[0.26em] text-muted-foreground">{brandIntro.eyebrow}</p>
          <h2 className="mt-5 font-serif text-4xl leading-tight md:text-5xl lg:text-6xl">{brandIntro.title}</h2>
          <p className="mx-auto mt-6 max-w-2xl text-base leading-relaxed text-muted-foreground md:text-lg">
            {brandIntro.description}
          </p>
        </motion.div>
      </Container>
    </section>
  );
}
