import Image from "next/image";
import { brandPhilosophy } from "@/data/homepage";
import { Container } from "@/components/ui/container";

export function BrandPhilosophy() {
  return (
    <section className="py-16 md:py-24">
      <Container>
        <div className="grid items-center gap-12 lg:grid-cols-2 lg:gap-20">
          <div className="order-2 lg:order-1">
            <p className="text-[11px] uppercase tracking-[0.26em] text-muted-foreground">{brandPhilosophy.eyebrow}</p>
            <h2 className="mt-3 font-serif text-4xl md:text-5xl">{brandPhilosophy.title}</h2>
            <p className="mt-5 max-w-lg leading-relaxed text-muted-foreground">{brandPhilosophy.description}</p>
            <dl className="mt-10 grid gap-8 sm:grid-cols-2">
              {brandPhilosophy.points.map((point) => (
                <div key={point.title}>
                  <dt className="text-sm font-semibold tracking-wide">{point.title}</dt>
                  <dd className="mt-2 text-sm leading-relaxed text-muted-foreground">{point.body}</dd>
                </div>
              ))}
            </dl>
          </div>
          <div className="relative order-1 aspect-[4/5] overflow-hidden lg:order-2">
            <Image
              src={brandPhilosophy.image}
              alt={brandPhilosophy.imageAlt}
              fill
              className="object-cover"
              sizes="(max-width: 1024px) 100vw, 50vw"
            />
          </div>
        </div>
      </Container>
    </section>
  );
}
