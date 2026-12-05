
const API_URL =
    import.meta.env.VITE_API_URL || "http://127.0.0.1:8000";


// Get demo access key
function getAccessKey() {

    let key = sessionStorage.getItem("shopagent_access_key");

    if (!key) {

        key = window.prompt(
            "Enter ShopAgent AI demo access key:"
        );

        if (key?.trim()) {

            key = key.trim();

            sessionStorage.setItem(
                "shopagent_access_key",
                key
            );
        }
    }

    return key?.trim() || "";
}


// Common API request function
async function request(endpoint, options = {}) {

    const accessKey = getAccessKey();

    if (!accessKey) {
        throw new Error("Demo access key is required.");
    }

    const response = await fetch(
        `${API_URL}${endpoint}`,
        {
            ...options,
            headers: {
                "Content-Type": "application/json",
                ...options.headers,
                Authorization: `Bearer ${accessKey}`
            }
        }
    );

    if (!response.ok) {

        const error = await response.json().catch(() => ({}));

        // Remove invalid access key
        if (response.status === 401) {

            sessionStorage.removeItem(
                "shopagent_access_key"
            );

            throw new Error("Invalid demo access key.");
        }

        throw new Error(
            error.detail || `API request failed: ${response.status}`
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
