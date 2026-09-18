"use client";

import { useEffect, useRef, useState } from "react";
import Link from "next/link";
import Image from "next/image";
import { useRouter } from "next/navigation";
import { Search, X } from "lucide-react";
import { searchProducts } from "@/data/products";
import { Input } from "@/components/ui/input";
import { formatPrice } from "@/lib/format";
import { Button } from "@/components/ui/button";

interface SearchOverlayProps {
  open: boolean;
  onOpenChange: (open: boolean) => void;
}

export function SearchOverlay({ open, onOpenChange }: SearchOverlayProps) {
  const [searchQuery, setSearchQuery] = useState("");
  const inputRef = useRef<HTMLInputElement>(null);
  const router = useRouter();
  const searchResults = searchQuery.length > 0 ? searchProducts(searchQuery).slice(0, 6) : [];

  useEffect(() => {
    if (open) {
      setTimeout(() => inputRef.current?.focus(), 50);
    } else {
      setSearchQuery("");
    }
  }, [open]);

  if (!open) return null;

  const handleSearchSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (searchQuery.trim()) {
      router.push(`/shop?search=${encodeURIComponent(searchQuery.trim())}`);
      onOpenChange(false);
    }
  };

  return (
    <div className="fixed inset-0 z-[60]">
      <button className="absolute inset-0 bg-foreground/40" aria-label="Close search" onClick={() => onOpenChange(false)} />
      <div className="relative mx-auto mt-0 w-full max-w-2xl border-b border-border bg-background p-4 shadow-sm sm:mt-16 sm:border sm:p-6">
        <div className="mb-4 flex items-center justify-between">
          <p className="text-xs uppercase tracking-[0.18em] text-muted-foreground">Search the house</p>
          <Button variant="ghost" size="icon" onClick={() => onOpenChange(false)} aria-label="Close search">
            <X className="h-5 w-5" />
          </Button>
        </div>
        <form onSubmit={handleSearchSubmit}>
          <div className="relative">
            <Search className="absolute left-3 top-1/2 h-4 w-4 -translate-y-1/2 text-muted-foreground" />
            <Input
              ref={inputRef}
              type="search"
              placeholder="Search home, table, travel, personal…"
              className="h-12 rounded-sm border-border bg-card pl-10"
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
            />
          </div>
        </form>
        {searchQuery.trim().length > 0 && (
          <div className="mt-3">
            {searchResults.length > 0 ? (
              <>
                {searchResults.map((product) => (
                  <Link
                    key={product.id}
                    href={`/product/${product.slug}`}
                    className="flex items-center gap-3 px-1 py-2.5 transition-colors hover:bg-muted"
                    onClick={() => onOpenChange(false)}
                  >
                    <div className="relative h-12 w-12 shrink-0 overflow-hidden border border-border">
                      <Image
                        src={product.images[0]}
                        alt={product.imageAlt ?? product.name}
                        fill
                        className="object-cover"
                        sizes="48px"
                      />
                    </div>
                    <div>
                      <p className="text-sm font-medium">{product.name}</p>
                      <p className="text-xs text-muted-foreground">{formatPrice(product.salePrice ?? product.price)}</p>
                    </div>
                  </Link>
                ))}
                <button
                  type="button"
                  className="mt-1 w-full border-t border-border px-1 py-3 text-left text-sm font-medium text-primary"
                  onClick={() => {
                    router.push(`/shop?search=${encodeURIComponent(searchQuery.trim())}`);
                    onOpenChange(false);
                  }}
                >
                  View all results for “{searchQuery}”
                </button>
              </>
            ) : (
              <p className="px-1 py-3 text-sm text-muted-foreground">No products found for “{searchQuery}”.</p>
            )}
          </div>
        )}
      </div>
    </div>
  );
}

export function SearchBar() {
  return null;
}
