
import { useState, useEffect, useRef } from "react";
import { LoaderCircle } from "lucide-react";

import Sidebar from "@/components/Sidebar";
import Header from "@/components/Header";
import WelcomeScreen from "@/components/WelcomeScreen";
import ChatInput from "@/components/ChatInput";
import ChatMessage from "@/components/ChatMessage";
import PurchaseDialog from "@/components/PurchaseDialog";

import { createChat } from "@/services/chatStorage";
import { getSafeMarketplaceLink } from "@/services/marketplace";

import {
  sendMessage,
  getChats,
  getMessages,
  renameChat,
  deleteChat
} from "@/services/api";


function App() {

  const [chats, setChats] = useState([]);
  const [activeChat, setActiveChat] = useState(
    () => createChat()
  );

  const [darkMode, setDarkMode] = useState(true);

  const [sidebarOpen, setSidebarOpen] = useState(
    () => window.innerWidth >= 768
  );

  const [input, setInput] = useState("");
  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(false);
  const [selectedProduct, setSelectedProduct] = useState(null);

  const bottomRef = useRef(null);
  const pendingRef = useRef(false);


  // Load chats from MySQL
  async function refreshChats() {

    const data = await getChats();
    setChats(data);

  }


  // Load chat history on startup
  useEffect(() => {

    refreshChats().catch((error) => {

      console.error("Unable to load chats:", error);

    });

  }, []);


  // Theme management
  useEffect(() => {

    document.documentElement.classList.toggle(
      "dark",
      darkMode
    );

  }, [darkMode]);


  // Automatically scroll to latest message
  useEffect(() => {

    bottomRef.current?.scrollIntoView({
      behavior: "smooth"
    });

  }, [messages, loading]);


  // Create a new chat
  function handleNewChat() {

    if (pendingRef.current) return;

    setActiveChat(createChat());
    setMessages([]);
    setInput("");
    setSelectedProduct(null);

  }


  // Retrieve a conversation from MySQL
  async function handleSelectChat(chatId) {

    if (pendingRef.current) return;

    const selectedChat = chats.find(
      (chat) => chat.id === chatId
    );

    if (!selectedChat) return;

    pendingRef.current = true;
    setLoading(true);

    try {

      const savedMessages = await getMessages(chatId);

      setActiveChat(selectedChat);
      setMessages(savedMessages);
      setInput("");
      setSelectedProduct(null);

    } catch (error) {

      console.error(error);
      alert("Unable to load conversation.");

    } finally {

      pendingRef.current = false;
      setLoading(false);

    }

  }


  // Rename chat in MySQL
  async function handleRenameChat(chatId, title) {

    if (pendingRef.current || !title.trim()) return;

    pendingRef.current = true;
    setLoading(true);

    try {

      await renameChat(chatId, title.trim());
      await refreshChats();

      setActiveChat((previous) =>
        previous.id === chatId
          ? { ...previous, title: title.trim() }
          : previous
      );

    } catch (error) {

      console.error(error);
      alert("Unable to rename chat.");

    } finally {

      pendingRef.current = false;
      setLoading(false);

    }

  }


  // Delete chat from MySQL
  async function handleDeleteChat(chatId) {

    if (pendingRef.current) return;

    pendingRef.current = true;
    setLoading(true);

    try {

      await deleteChat(chatId);

      setChats((previous) =>
        previous.filter((chat) => chat.id !== chatId)
      );

      if (activeChat.id === chatId) {

        setActiveChat(createChat());
        setMessages([]);
        setInput("");
        setSelectedProduct(null);

      }

    } catch (error) {

      console.error(error);
      alert("Unable to delete chat.");

    } finally {

      pendingRef.current = false;
      setLoading(false);

    }

  }


  // Select product for purchase confirmation
  function handleSelectProduct(product) {

    if (pendingRef.current || !product) return;

    setSelectedProduct(product);

  }


  // Close purchase dialog
  function handleClosePurchase() {

    setSelectedProduct(null);

  }


  // Redirect to official marketplace
  function handleConfirmPurchase(product) {

    if (!product || product !== selectedProduct) return;

    const safeLink = getSafeMarketplaceLink(product);

    if (!safeLink) {

      alert("Invalid or unsupported marketplace link.");
      return;

    }

    window.open(
      safeLink,
      "_blank",
      "noopener,noreferrer"
    );

    setSelectedProduct(null);

  }


  // Send message to FastAPI
  async function handleSend() {

    const userMessage = input.trim();

    if (!userMessage || pendingRef.current) return;

    pendingRef.current = true;

    setMessages((previous) => [
      ...previous,
      {
        role: "user",
        content: userMessage
      }
    ]);

    setInput("");
    setLoading(true);

    try {

      const result = await sendMessage(
        userMessage,
        activeChat.id
      );

      setMessages((previous) => [
        ...previous,
        {
          role: "assistant",
          content: result.message,
          products: result.products || [],
          comparisons: result.comparisons || []
        }
      ]);

      // Refresh sidebar from MySQL
      try {

        await refreshChats();

      } catch (error) {

        console.error("Unable to refresh sidebar:", error);

      }

    } catch (error) {

      console.error(error);

      setMessages((previous) => [
        ...previous,
        {
          role: "assistant",
          content:
            "Something went wrong. Please try again."
        }
      ]);

    } finally {

      pendingRef.current = false;
      setLoading(false);

    }

  }


  return (

    <div className="flex h-dvh bg-white text-gray-900 dark:bg-[#212121] dark:text-white">

      {/* Desktop sidebar */}

      {sidebarOpen && (

        <div className="hidden md:block h-full shrink-0">

          <Sidebar
            chats={chats}
            activeChatId={activeChat.id}
            onNewChat={handleNewChat}
            onSelectChat={handleSelectChat}
            onRenameChat={handleRenameChat}
            onDeleteChat={handleDeleteChat}
            loading={loading}
          />

        </div>

      )}


      {/* Mobile sidebar */}

      {sidebarOpen && (

        <div className="fixed inset-0 z-50 flex md:hidden">

          <div className="relative z-10 h-full">

            <Sidebar
              chats={chats}
              activeChatId={activeChat.id}
              onNewChat={() => {
                handleNewChat();
                setSidebarOpen(false);
              }}
              onSelectChat={(chatId) => {
                handleSelectChat(chatId);
                setSidebarOpen(false);
              }}
              onRenameChat={handleRenameChat}
              onDeleteChat={handleDeleteChat}
              loading={loading}
            />

          </div>

          <button
            className="absolute inset-0 bg-black/50"
            onClick={() => setSidebarOpen(false)}
            aria-label="Close sidebar"
          />

        </div>

      )}


      {/* Main chat area */}

      <main className="flex min-w-0 flex-1 flex-col">

        <Header
          darkMode={darkMode}
          toggleTheme={() => setDarkMode(!darkMode)}
          toggleSidebar={() => setSidebarOpen(!sidebarOpen)}
        />


        {messages.length === 0 ? (

          <div className="flex flex-1 items-center justify-center overflow-y-auto">

            <WelcomeScreen
              onSuggestion={setInput}
            />

          </div>

        ) : (

          <div className="flex-1 overflow-y-auto px-4 py-6">

            <div className="mx-auto max-w-5xl space-y-6">

              {messages.map((message, index) => (

                <ChatMessage
                  key={message.id || index}
                  message={message}
                  onSelectProduct={handleSelectProduct}
                />

              ))}


              {loading && (

                <div className="flex items-center gap-2 text-sm text-gray-500">

                  <LoaderCircle
                    size={20}
                    className="animate-spin"
                  />

                  Processing your request...

                </div>

              )}

              <div ref={bottomRef} />

            </div>

          </div>

        )}


        <ChatInput
          input={input}
          setInput={setInput}
          onSend={handleSend}
          loading={loading}
        />

      </main>


      {/* Purchase confirmation */}

      <PurchaseDialog
        product={selectedProduct}
        open={selectedProduct !== null}
        onClose={handleClosePurchase}
        onConfirm={handleConfirmPurchase}
      />

    </div>

  );

}

export default App;
