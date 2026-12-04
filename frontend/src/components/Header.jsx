
import {
  PanelLeft,
  Sun,
  Moon
} from "lucide-react"

import { Button } from "@/components/ui/button"

function Header({
  darkMode,
  toggleTheme,
  toggleSidebar
}) {

  return (
    <header className="h-16 shrink-0 border-b
                       border-neutral-200
                       dark:border-neutral-800
                       flex items-center
                       justify-between px-5">

      <div className="flex items-center gap-3">

        <Button
          variant="ghost"
          size="icon"
          onClick={toggleSidebar}
          aria-label="Toggle sidebar"
        >
          <PanelLeft size={20} />
        </Button>

        <h2 className="font-semibold">
          Shopping Assistant
        </h2>

      </div>

      <Button
        variant="ghost"
        size="icon"
        onClick={toggleTheme}
        aria-label="Toggle color theme"
      >
        {darkMode ? (
          <Sun size={20} />
        ) : (
          <Moon size={20} />
        )}
      </Button>

    </header>
  )
}

export default Header
