
import { useState } from "react"

import {
  ShoppingBag,
  Plus,
  MessageSquare,
  CircleUserRound,
  MoreHorizontal,
  Pencil,
  Trash2
} from "lucide-react"

import { Button } from "@/components/ui/button"
import { Input } from "@/components/ui/input"

import {
  DropdownMenu,
  DropdownMenuContent,
  DropdownMenuItem,
  DropdownMenuTrigger
} from "@/components/ui/dropdown-menu"

import {
  Dialog,
  DialogContent,
  DialogHeader,
  DialogTitle,
  DialogDescription,
  DialogFooter
} from "@/components/ui/dialog"

export default function Sidebar({
  onNewChat,
  chats = [],
  activeChatId,
  onSelectChat,
  onRenameChat,
  onDeleteChat,
  loading = false
}) {

  const [renameChat, setRenameChat] = useState(null)
  const [newTitle, setNewTitle] = useState("")
  const [deleteChat, setDeleteChat] = useState(null)

  function openRenameDialog(chat) {

    setRenameChat(chat)
    setNewTitle(chat.title)

  }

  function confirmRename() {

    if (!renameChat || !newTitle.trim() || loading) return

    onRenameChat(renameChat.id, newTitle)

    setRenameChat(null)
    setNewTitle("")

  }

  function confirmDelete() {

    if (!deleteChat || loading) return

    onDeleteChat(deleteChat.id)

    setDeleteChat(null)

  }

  return (

    <aside className="w-64 h-full flex flex-col
                      border-r bg-neutral-50
                      dark:bg-neutral-900
                      dark:border-neutral-800">

      {/* Application Logo */}

      <div className="flex items-center gap-3 p-5">

        <ShoppingBag
          className="text-violet-500"
          size={24}
        />

        <h1 className="font-bold text-lg">
          ShopAgent AI
        </h1>

      </div>

      {/* New Chat Button */}

      <div className="px-4 pb-5">

        <Button
          variant="outline"
          className="w-full justify-start gap-2"
          onClick={onNewChat}
          disabled={loading}
        >
          <Plus size={17} />
          New chat
        </Button>

      </div>

      {/* Recent Chats */}

      <div className="flex-1 min-h-0 overflow-y-auto px-3">

        <p className="px-2 mb-3 text-xs font-medium
                      text-neutral-500 uppercase">

          Recent Chats

        </p>

        {chats.length === 0 ? (

          <div className="flex items-center gap-2
                          px-2 text-sm text-neutral-500">

            <MessageSquare size={16} />

            No conversations yet

          </div>

        ) : (

          <div className="space-y-1">

            {chats.map(chat => (

              <div
                key={chat.id}
                className={`group flex items-center
                            rounded-lg transition-colors
                  ${
                    activeChatId === chat.id
                      ? "bg-violet-500/10 text-violet-600 dark:text-violet-400"
                      : "hover:bg-neutral-200 dark:hover:bg-neutral-800"
                  }
                `}
              >

                {/* Open Conversation */}

                <button
                  className="flex-1 min-w-0 flex
                             items-center gap-3
                             px-3 py-3 text-left text-sm"
                  onClick={() => onSelectChat(chat.id)}
                  title={chat.title}
                  disabled={loading}
                >

                  <MessageSquare
                    size={16}
                    className="shrink-0"
                  />

                  <span className="truncate">
                    {chat.title}
                  </span>

                </button>

                {/* Three-dot Menu */}

                <DropdownMenu>

                  <DropdownMenuTrigger asChild>

                    <Button
                      variant="ghost"
                      size="icon"
                      className="shrink-0 mr-1"
                      aria-label={`Options for ${chat.title}`}
                      disabled={loading}
                    >

                      <MoreHorizontal size={17} />

                    </Button>

                  </DropdownMenuTrigger>

                  <DropdownMenuContent align="end">

                    <DropdownMenuItem
                      onSelect={() => openRenameDialog(chat)}
                    >

                      <Pencil size={15} />

                      Rename

                    </DropdownMenuItem>

                    <DropdownMenuItem
                      className="text-red-500"
                      onSelect={() => setDeleteChat(chat)}
                    >

                      <Trash2 size={15} />

                      Delete

                    </DropdownMenuItem>

                  </DropdownMenuContent>

                </DropdownMenu>

              </div>

            ))}

          </div>

        )}

      </div>

      {/* Rename Dialog */}

      <Dialog
        open={renameChat !== null}
        onOpenChange={open => {
          if (!open) setRenameChat(null)
        }}
      >

        <DialogContent>

          <DialogHeader>

            <DialogTitle>
              Rename conversation
            </DialogTitle>

            <DialogDescription>
              Enter a new title for this conversation.
            </DialogDescription>

          </DialogHeader>

          <Input
            value={newTitle}
            maxLength={100}
            onChange={e => setNewTitle(e.target.value)}
            onKeyDown={e => {
              if (e.key === "Enter") confirmRename()
            }}
            placeholder="Conversation title"
          />

          <DialogFooter>

            <Button
              variant="outline"
              onClick={() => setRenameChat(null)}
            >
              Cancel
            </Button>

            <Button
              onClick={confirmRename}
              disabled={!newTitle.trim() || loading}
            >
              Save
            </Button>

          </DialogFooter>

        </DialogContent>

      </Dialog>

      {/* Delete Confirmation Dialog */}

      <Dialog
        open={deleteChat !== null}
        onOpenChange={open => {
          if (!open) setDeleteChat(null)
        }}
      >

        <DialogContent>

          <DialogHeader>

            <DialogTitle>
              Delete conversation?
            </DialogTitle>

            <DialogDescription>
              Remove "{deleteChat?.title}" from your
              saved chat history on this browser?
              This cannot be undone through the app.
            </DialogDescription>

          </DialogHeader>

          <DialogFooter>

            <Button
              variant="outline"
              onClick={() => setDeleteChat(null)}
            >
              Cancel
            </Button>

            <Button
              variant="destructive"
              onClick={confirmDelete}
              disabled={loading}
            >
              Delete
            </Button>

          </DialogFooter>

        </DialogContent>

      </Dialog>

      {/* User Profile */}

      <div className="border-t dark:border-neutral-800
                      p-4 flex items-center gap-3">

        <CircleUserRound size={30} />

        <div>

          <p className="text-sm font-medium">
            Guest user
          </p>

          <p className="text-xs text-neutral-500">
            Shopping assistant
          </p>

        </div>

      </div>

    </aside>

  )
}
