"use client";

import { useEffect, useState } from "react";
import { Navbar } from "@/components/navbar/navbar";
import { utilityBarMessage } from "@/data/homepage";
import { cn } from "@/lib/utils";

export function SiteHeader() {
  const [scrolled, setScrolled] = useState(false);

  useEffect(() => {
    const onScroll = () => setScrolled(window.scrollY > 24);
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
    return () => window.removeEventListener("scroll", onScroll);
  }, []);

  return (
    <div className="sticky top-0 z-50">
      <div
        className={cn(
          "overflow-hidden border-b border-border/70 bg-forest text-center text-[11px] tracking-[0.18em] text-primary-foreground uppercase transition-all duration-500",
          scrolled ? "max-h-0 border-transparent py-0 opacity-0" : "max-h-10 py-2 opacity-100"
        )}
      >
        {utilityBarMessage}
      </div>
      <Navbar compact={scrolled} />
    </div>
  );
}
