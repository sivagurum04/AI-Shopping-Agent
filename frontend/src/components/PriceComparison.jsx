
import {
  ChartNoAxesColumn,
  ExternalLink,
  Wallet,
  ShoppingCart
} from "lucide-react";

import { Card } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";

import { getSafeMarketplaceLink } from "@/services/marketplace";

const formatPrice = (price) =>
  new Intl.NumberFormat("en-IN", {
    style: "currency",
    currency: "INR",
    maximumFractionDigits: 2,
  }).format(price);

export default function PriceComparison({
  comparison,
  onSelectProduct
}) {

  return (

    <Card className="p-4 gap-4">

      {/* Heading */}

      <div className="flex items-center gap-2">

        <ChartNoAxesColumn
          size={20}
          className="text-emerald-500"
        />

        <h3 className="font-semibold">
          Price Comparison
        </h3>

      </div>

      {/* Product title */}

      <p className="text-sm font-medium">
        {comparison.title}
      </p>

      {/* Marketplace offers */}

      <div className="space-y-3">

        {comparison.offers.map((offer, index) => {

          const isLowest =
            offer.price === comparison.lowest_price;

          const safeLink =
            getSafeMarketplaceLink(offer);

          return (

            <div
              key={`${offer.platform}-${index}`}
              className="rounded-xl border p-3 space-y-3"
            >

              {/* Marketplace and Price */}

              <div className="flex flex-wrap items-center
                              justify-between gap-3">

                <div className="space-y-1">

                  <p className="font-medium capitalize">
                    {offer.platform}
                  </p>

                  {isLowest && (

                    <Badge className="bg-emerald-600 text-white">
                      Lowest Price
                    </Badge>

                  )}

                </div>

                <div className="flex items-center gap-3">

                  <span className="font-bold">
                    {formatPrice(offer.price)}
                  </span>

                  {/* View Product Button */}

                  <Button
                    variant="outline"
                    size="icon"
                    disabled={!safeLink}
                    aria-label={`View ${offer.platform} offer`}
                    onClick={() =>
                      safeLink &&
                      window.open(
                        safeLink,
                        "_blank",
                        "noopener,noreferrer"
                      )
                    }
                  >

                    <ExternalLink size={16} />

                  </Button>

                </div>

              </div>

              {/* Buy Now Button - NEW */}

              <Button
                className="w-full gap-2
                           bg-violet-600
                           hover:bg-violet-700
                           text-white"

                disabled={!safeLink || !onSelectProduct}

                onClick={() => onSelectProduct?.(offer)}
              >

                <ShoppingCart size={16} />

                Buy Now

              </Button>

            </div>

          );

        })}

      </div>

      {/* Potential savings */}

      <div className="flex items-center justify-between
                      rounded-xl bg-emerald-500/10 p-3
                      text-emerald-600 dark:text-emerald-400">

        <div className="flex items-center gap-2">

          <Wallet size={18} />

          <span className="text-sm">
            Potential Savings
          </span>

        </div>

        <span className="font-bold">
          {formatPrice(comparison.savings)}
        </span>

      </div>

      {/* Disclaimer */}

      <p className="text-xs text-muted-foreground">

        Matched using product titles. Verify specifications,
        availability and delivery charges before purchasing.

      </p>

    </Card>

  );
}
