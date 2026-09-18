import Link from "next/link";
import { promotionalBanner } from "@/data/homepage";
import { Container } from "@/components/ui/container";
import { Button } from "@/components/ui/button";

export function PromotionalBanner() {
  return (
    <section className="border-y border-border bg-parchment py-12 md:py-16">
      <Container className="flex flex-col items-start justify-between gap-6 md:flex-row md:items-center">
        <div className="max-w-xl">
          <h2 className="font-serif text-3xl md:text-4xl">{promotionalBanner.title}</h2>
          <p className="mt-3 text-muted-foreground">{promotionalBanner.description}</p>
        </div>
        <Button asChild size="lg">
          <Link href={promotionalBanner.buttonLink}>{promotionalBanner.buttonText}</Link>
        </Button>
      </Container>
    </section>
  );
}
