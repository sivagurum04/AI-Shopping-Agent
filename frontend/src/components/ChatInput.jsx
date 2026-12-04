
import { ArrowUp, LoaderCircle } from "lucide-react"
import { Button } from "@/components/ui/button"

function ChatInput({
  input,
  setInput,
  onSend,
  loading
}) {

  function handleKeyDown(event) {

    if (
      event.key === "Enter" &&
      !event.shiftKey &&
      !event.nativeEvent.isComposing
    ) {
      event.preventDefault()

      if (input.trim() && !loading) {
        onSend()
      }
    }
  }

  return (
    <div className="p-4 md:p-6">

      <div className="max-w-3xl mx-auto">

        <div className="rounded-2xl border
                        border-neutral-300
                        dark:border-neutral-800
                        bg-neutral-50
                        dark:bg-neutral-900
                        p-3">

          <textarea
            value={input}
            onChange={event =>
              setInput(event.target.value)
            }
            onKeyDown={handleKeyDown}
            placeholder="Describe what you want to buy..."
            rows={2}
            maxLength={2000}
            className="w-full resize-none
                       bg-transparent outline-none p-2"
          />

          <div className="flex items-center
                          justify-between">

            <span className="text-xs text-neutral-500">
              Amazon · Flipkart
            </span>

            <Button
              size="icon"
              onClick={onSend}
              disabled={!input.trim() || loading}
              aria-label="Send message"
              className="rounded-full bg-violet-600
                         hover:bg-violet-700 text-white"
            >
              {loading ? (
                <LoaderCircle
                  className="animate-spin"
                  size={20}
                />
              ) : (
                <ArrowUp size={20} />
              )}
            </Button>

          </div>

        </div>

        <p className="text-xs text-neutral-500
                      text-center mt-3">
          Prices and availability may change.
        </p>

      </div>

    </div>
  )
}

export default ChatInput
