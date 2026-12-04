const STORAGE_KEY = "shopagent_chat_history";

// Retrieve saved conversations
export function loadChats() {

  try {

    const stored = localStorage.getItem(STORAGE_KEY);

    const chats = stored ? JSON.parse(stored) : [];

    return Array.isArray(chats) ? chats : [];

  } catch (error) {

    console.error("Unable to load chats:", error);

    return [];

  }
}


// Save conversations
export function saveChats(chats) {

  try {

    localStorage.setItem(
      STORAGE_KEY,
      JSON.stringify(chats)
    );

    return true;

  } catch (error) {

    console.error("Unable to save chats:", error);

    return false;

  }
}


// Create a new conversation
export function createChat() {

  return {
    id: crypto.randomUUID(),
    title: "New Chat",
    messages: [],
    createdAt: new Date().toISOString(),
    updatedAt: new Date().toISOString()
  };

}


// Generate a conversation title
export function generateChatTitle(message) {

  const title = message.trim().replace(/\s+/g, " ");

  return title.length > 40
    ? title.slice(0, 40) + "..."
    : title || "New Chat";

}
