import PriceComparison from "./PriceComparison";
import { Sparkles } from "lucide-react"
import ProductCard from "./ProductCard"

function ChatMessage({ message, onSelectProduct }) {

  if (message.role === "user") {

    return (
      <div className="flex justify-end mb-6">

        <div className="bg-neutral-200
                        dark:bg-neutral-800
                        rounded-2xl px-5 py-3
                        max-w-[85%] whitespace-pre-wrap">

          {message.content}

        </div>

      </div>
    )
  }
  console.log("Comparisons:", message.comparisons);
  return (
    <div className="mb-8">

      <div className="flex items-center gap-2 mb-3">

        <Sparkles
          size={22}
          className="text-violet-500"
        />

        <span className="font-semibold">
          ShopAgent AI
        </span>

      </div>

      <p className="mb-4">
        {message.content}
      </p>

{/* Product Recommendations */}
{message.products?.length > 0 && (
  <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
    {message.products.map((product, index) => (
  <ProductCard
    key={index}
    product={product}
    onSelectProduct={onSelectProduct}
  />
))}
  </div>
)}

{/* Price Comparisons - NEW */}
{message.comparisons?.length > 0 && (
  <div className="mt-6 space-y-4">

    <h3 className="text-lg font-semibold">
      Compare Across Platforms
    </h3>

    <div className="grid grid-cols-1 lg:grid-cols-2 gap-4">

      {message.comparisons.map((comparison, index) => (
       <PriceComparison
        key={index}
        comparison={comparison}
        onSelectProduct={onSelectProduct}
/>
      ))}

    </div>
  </div>
)}


    </div>
  )
}
export default ChatMessage