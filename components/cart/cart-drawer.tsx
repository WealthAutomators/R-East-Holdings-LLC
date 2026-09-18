"use client";

import Image from "next/image";
import Link from "next/link";
import { X } from "lucide-react";
import { useCart } from "@/context/CartContext";
import { formatPrice } from "@/lib/format";
import { getEffectivePrice } from "@/data/products";
import { Button } from "@/components/ui/button";
import { QuantitySelector } from "@/components/ui/quantity-selector";

interface CartDrawerProps {
  open: boolean;
  onOpenChange: (open: boolean) => void;
}

export function CartDrawer({ open, onOpenChange }: CartDrawerProps) {
  const { items, removeFromCart, updateQuantity, subtotal, itemCount } = useCart();

  if (!open) return null;

  return (
    <div className="fixed inset-0 z-[60]">
      <button className="absolute inset-0 bg-foreground/40" aria-label="Close cart" onClick={() => onOpenChange(false)} />
      <aside className="absolute inset-y-0 right-0 flex w-full max-w-md flex-col bg-background shadow-xl">
        <div className="flex h-16 items-center justify-between border-b border-border px-5">
          <h2 className="font-serif text-2xl">Cart {itemCount > 0 && <span className="text-lg text-muted-foreground">({itemCount})</span>}</h2>
          <Button variant="ghost" size="icon" onClick={() => onOpenChange(false)} aria-label="Close cart">
            <X className="h-5 w-5" />
          </Button>
        </div>

        <div className="flex-1 overflow-y-auto px-5 py-4">
          {items.length === 0 ? (
            <div className="py-16 text-center">
              <p className="text-muted-foreground">Your cart is empty.</p>
              <Button asChild className="mt-6" onClick={() => onOpenChange(false)}>
                <Link href="/shop">Continue shopping</Link>
              </Button>
            </div>
          ) : (
            <ul className="space-y-5">
              {items.map((item) => (
                <li key={item.product.id} className="flex gap-4">
                  <Link href={`/product/${item.product.slug}`} className="relative h-24 w-20 shrink-0 overflow-hidden border border-border" onClick={() => onOpenChange(false)}>
                    <Image
                      src={item.product.images[0]}
                      alt={item.product.imageAlt ?? item.product.name}
                      fill
                      className="object-cover"
                      sizes="80px"
                    />
                  </Link>
                  <div className="min-w-0 flex-1">
                    <div className="flex items-start justify-between gap-2">
                      <Link href={`/product/${item.product.slug}`} className="text-sm font-medium leading-snug hover:text-primary" onClick={() => onOpenChange(false)}>
                        {item.product.name}
                      </Link>
                      <button
                        type="button"
                        className="text-muted-foreground hover:text-foreground"
                        onClick={() => removeFromCart(item.product.id)}
                        aria-label={`Remove ${item.product.name}`}
                      >
                        <X className="h-4 w-4" />
                      </button>
                    </div>
                    <p className="mt-1 text-sm">{formatPrice(getEffectivePrice(item.product))}</p>
                    <div className="mt-3">
                      <QuantitySelector
                        quantity={item.quantity}
                        onChange={(qty) => updateQuantity(item.product.id, qty)}
                      />
                    </div>
                  </div>
                </li>
              ))}
            </ul>
          )}
        </div>

        {items.length > 0 && (
          <div className="border-t border-border p-5">
            <div className="mb-4 flex items-center justify-between text-sm">
              <span className="text-muted-foreground">Subtotal</span>
              <span className="font-medium">{formatPrice(subtotal)}</span>
            </div>
            <Button asChild className="w-full" size="lg">
              <Link href="/checkout" onClick={() => onOpenChange(false)}>
                Checkout
              </Link>
            </Button>
            <Button asChild variant="outline" className="mt-2 w-full">
              <Link href="/cart" onClick={() => onOpenChange(false)}>
                View cart
              </Link>
            </Button>
          </div>
        )}
      </aside>
    </div>
  );
}
