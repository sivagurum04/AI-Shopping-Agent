
const API_URL = "http://127.0.0.1:8000";


// Common API request function
async function request(endpoint, options = {}) {

    const response = await fetch(
        `${API_URL}${endpoint}`,
        {
            ...options,
            headers: {
                "Content-Type": "application/json",
                ...options.headers
            }
        }
    );

    if (!response.ok) {
        throw new Error(
            `API request failed: ${response.status}`
        );
    }

    return await response.json();
}


// Send a chat message
export async function sendMessage(message, threadId) {

    return request("/api/chat", {
        method: "POST",
        body: JSON.stringify({
            message: message,
            thread_id: threadId
        })
    });
}


// Retrieve all chats
export async function getChats() {

    return request("/api/chats");
}


// Retrieve chat messages
export async function getMessages(chatId) {

    return request(
        `/api/chats/${chatId}/messages`
    );
}


// Rename a chat
export async function renameChat(chatId, title) {

    return request(`/api/chats/${chatId}`, {
        method: "PATCH",
        body: JSON.stringify({
            title: title
        })
    });
}


// Delete a chat
export async function deleteChat(chatId) {

    return request(`/api/chats/${chatId}`, {
        method: "DELETE"
    });
}
