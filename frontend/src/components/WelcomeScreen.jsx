
import {
  ShoppingBag,
  Laptop,
  Smartphone,
  Headphones,
  Tags
} from "lucide-react"

function WelcomeScreen({ onSuggestion }) {

  const suggestions = [
    {
      icon: Laptop,
      title: "Find a laptop",
      prompt: "Find a laptop under 50000"
    },
    {
      icon: Smartphone,
      title: "Best smartphones",
      prompt: "Suggest smartphones under 25000"
    },
    {
      icon: Headphones,
      title: "Find headphones",
      prompt: "Find wireless headphones under 3000"
    },
    {
      icon: Tags,
      title: "Compare prices",
      prompt: "Compare Samsung smartphones under 20000"
    }
  ]

  return (
    <div className="flex-1 overflow-y-auto flex
                    items-center justify-center p-6">

      <div className="w-full max-w-2xl text-center">

        <ShoppingBag
          size={60}
          className="mx-auto text-violet-500 mb-6"
        />

        <h1 className="text-3xl md:text-4xl font-bold">
          What are you shopping for?
        </h1>

        <p className="text-neutral-500 mt-3 mb-10">
          Discover products. Compare prices. Shop smarter.
        </p>

        <div className="grid grid-cols-1
                        sm:grid-cols-2 gap-4">

          {suggestions.map((item) => {

            const Icon = item.icon

            return (
              <button
                key={item.title}
                onClick={() => onSuggestion(item.prompt)}
                className="border border-neutral-200
                           dark:border-neutral-800
                           rounded-xl p-5 text-left
                           hover:border-violet-500
                           hover:bg-violet-500/5
                           transition-all cursor-pointer"
              >

                <Icon
                  size={25}
                  className="text-violet-500 mb-3"
                />

                <p className="font-medium">
                  {item.title}
                </p>

              </button>
            )
          })}

        </div>

      </div>

    </div>
  )
}

export default WelcomeScreen
