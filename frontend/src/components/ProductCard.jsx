import { getSafeMarketplaceLink } from "@/services/marketplace"
import {
  Package,
  Star,
  ExternalLink,
  ShoppingCart
} from "lucide-react"

import { Button } from "@/components/ui/button"
import { Badge } from "@/components/ui/badge"

function ProductCard({ product, onSelectProduct }) {

  const price = new Intl.NumberFormat("en-IN", {
    style: "currency",
    currency: "INR",
    maximumFractionDigits: 2
  }).format(product.price)

  // Allow only official marketplace links
  function getSafeLink() {

    try {

      const url = new URL(product.link)

      const domains = {
        amazon: "amazon.in",
        flipkart: "flipkart.com"
      }

      const domain = domains[product.platform]

      if (!domain) return null

      if (
        url.protocol === "https:" &&
        !url.username &&
        !url.password &&
        (
          url.hostname === domain ||
          url.hostname.endsWith("." + domain)
        )
      ) {
        return url.href
      }

    } catch {
      return null
    }

    return null
  }

  const safeLink = getSafeLink()

  return (

    <div className="border border-neutral-200
                    dark:border-neutral-800
                    rounded-xl overflow-hidden
                    flex flex-col
                    hover:border-violet-500
                    transition-all">

      {/* Product Image */}

      <div className="h-48 bg-white
                      flex items-center
                      justify-center p-4">

        {product.image ? (

          <img
            src={product.image}
            alt={product.title}
            loading="lazy"
            className="max-h-full max-w-full
                       object-contain"
          />

        ) : (

          <Package
            size={48}
            className="text-neutral-400"
          />

        )}

      </div>

      {/* Product Details */}

      <div className="p-4 flex flex-col flex-1">

        <Badge
          variant="secondary"
          className="w-fit capitalize"
        >
          {product.platform}
        </Badge>

        <h3 className="font-medium text-sm
                       mt-3 line-clamp-2">
          {product.title}
        </h3>

        <p className="text-xl font-bold mt-3">
          {price}
        </p>

        <div className="flex items-center gap-1
                        text-sm mt-2">

          <Star
            size={16}
            className="text-yellow-500
                       fill-yellow-500"
          />

          <span>
            {product.rating ?? "Not rated"}
          </span>

        </div>

        <div className="flex-1" />

        {/* View Product Button */}

        <Button
          variant="outline"
          className="w-full mt-4"
          disabled={!safeLink}
          onClick={() => {
            if (safeLink) {
              window.open(
                safeLink,
                "_blank",
                "noopener,noreferrer"
              )
            }
          }}
        >

          View product

          <ExternalLink size={15} />

        </Button>

        {/* Buy Now Button - NEW */}

        <Button
          className="w-full mt-2 gap-2
                     bg-violet-600
                     hover:bg-violet-700
                     text-white"

          disabled={!safeLink || !onSelectProduct}

          onClick={() => onSelectProduct?.(product)}
        >

          <ShoppingCart size={16} />

          Buy Now

        </Button>

      </div>

    </div>

  )
}

export default ProductCard
