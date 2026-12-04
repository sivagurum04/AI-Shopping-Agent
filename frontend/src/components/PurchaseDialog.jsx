
import {
  ShoppingCart,
  ShieldCheck,
  ExternalLink
} from "lucide-react"

import { Button } from "@/components/ui/button"

import {
  Dialog,
  DialogContent,
  DialogHeader,
  DialogTitle,
  DialogDescription,
  DialogFooter
} from "@/components/ui/dialog"

export default function PurchaseDialog({
  product,
  open,
  onClose,
  onConfirm
}) {

  if (!product) return null

  const formattedPrice = new Intl.NumberFormat(
    "en-IN",
    {
      style: "currency",
      currency: "INR",
      maximumFractionDigits: 2
    }
  ).format(product.price)

  return (

    <Dialog
      open={open}
      onOpenChange={isOpen => {
        if (!isOpen) onClose()
      }}
    >

      <DialogContent className="sm:max-w-md">

        <DialogHeader>

          <DialogTitle className="flex items-center gap-2">

            <ShoppingCart
              size={22}
              className="text-violet-500"
            />

            Confirm product selection

          </DialogTitle>

          <DialogDescription>
            Review your selected product before
            continuing to the marketplace.
          </DialogDescription>

        </DialogHeader>

        {/* Product Details */}

        <div className="flex gap-4 py-4">

          {product.image && (

            <img
              src={product.image}
              alt={product.title}
              className="w-24 h-28 object-contain
                         rounded-lg bg-white"
            />

          )}

          <div className="flex-1 space-y-2">

            <p className="text-sm capitalize
                          text-neutral-500">

              {product.platform}

            </p>

            <h3 className="font-semibold text-sm">

              {product.title}

            </h3>

            <p className="text-xl font-bold
                          text-violet-500">

              {formattedPrice}

            </p>

          </div>

        </div>

        {/* Price Information */}

        <div className="rounded-lg border p-3
                        space-y-3 text-sm">

          <div className="flex justify-between">

            <span>Estimated price</span>

            <span className="font-medium">
              {formattedPrice}
            </span>

          </div>

          <div className="flex justify-between">

            <span>Marketplace</span>

            <span className="capitalize">
              {product.platform}
            </span>

          </div>

        </div>

        {/* Security Information */}

        <div className="flex items-start gap-3
                        rounded-lg p-3
                        bg-neutral-100
                        dark:bg-neutral-800">

          <ShieldCheck
            size={22}
            className="text-green-500 shrink-0"
          />

          <p className="text-xs text-neutral-500">

            No payment will be processed by ShopAgent AI.
            Verify the final price, delivery charges and
            availability on the marketplace before ordering.

          </p>

        </div>

        <DialogFooter>

          <Button
            variant="outline"
            onClick={onClose}
          >
            Cancel
          </Button>

          <Button
            className="gap-2"
            onClick={() => onConfirm(product)}
          >

            Confirm & Continue

            <ExternalLink size={16} />

          </Button>

        </DialogFooter>

      </DialogContent>

    </Dialog>

  )
}
