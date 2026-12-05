
import os
import logging

from uuid import UUID
from dotenv import load_dotenv

from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import RedirectResponse

from schemas import ChatRequest, RenameChatRequest
from agent import shopping_agent
from security import verify_access
from rate_limiter import check_usage_limit
from chat_repository import (
    create_chat,
    get_chats,
    save_message,
    get_messages,
    rename_chat,
    delete_chat,
    save_preferences,
    get_preferences
)


load_dotenv()

app = FastAPI(title="ShopAgent AI API")

logger = logging.getLogger(__name__)


# CORS configuration
allowed_origins = [
    origin.strip()
    for origin in os.getenv(
        "ALLOWED_ORIGINS",
        "http://localhost:5173,http://127.0.0.1:5173"
    ).split(",")
    if origin.strip()
]
print("ACTIVE CORS ORIGINS:", allowed_origins)
app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=False,
    allow_methods=["GET", "POST", "PATCH", "DELETE"],
    allow_headers=["*"]
)


# Root endpoint
@app.get("/")
def root():

    return RedirectResponse(url="/docs")


# Generate a chat title
def generate_chat_title(message):

    message = " ".join(message.split())

    if len(message) > 40:
        return message[:40] + "..."

    return message


# Chat endpoint
@app.post(
    "/api/chat",
    dependencies=[
        Depends(verify_access),
        Depends(check_usage_limit)
    ]
)
def chat(request: ChatRequest):

    user_input = request.message.strip()
    chat_id = str(request.thread_id)

    if not user_input:

        raise HTTPException(
            status_code=400,
            detail="Message cannot be empty."
        )

    try:

        # Create chat if it does not exist
        create_chat(
            chat_id,
            generate_chat_title(user_input)
        )

        # Restore preferences from database
        previous_preferences = get_preferences(
            chat_id
        )

        config = {
            "configurable": {
                "thread_id": chat_id
            }
        }

        # Execute LangGraph workflow
        result = shopping_agent.invoke(
            {
                "user_input": user_input,
                "preferences": previous_preferences
            },
            config=config
        )

        message = result.get("message", "")
        products = result.get("recommendations", [])
        comparisons = result.get("comparisons", [])

        # Save user message
        save_message(
            chat_id,
            "user",
            user_input
        )

        # Save assistant response
        save_message(
            chat_id,
            "assistant",
            message,
            products,
            comparisons
        )

        # Save updated preferences
        preferences = result.get("preferences")

        if preferences is not None:

            save_preferences(
                chat_id,
                preferences
            )

        return {
            "message": message,
            "search_query": result.get("search_query"),
            "products": products,
            "comparisons": comparisons
        }

    except Exception:

        logger.exception("Chat processing failed")

        raise HTTPException(
            status_code=500,
            detail="Unable to process your request."
        )


# Retrieve all chats
@app.get(
    "/api/chats",
    dependencies=[Depends(verify_access)]
)
def list_chats():

    return get_chats()


# Retrieve messages
@app.get(
    "/api/chats/{chat_id}/messages",
    dependencies=[Depends(verify_access)]
)
def list_messages(chat_id: UUID):

    return get_messages(str(chat_id))


# Rename chat
@app.patch(
    "/api/chats/{chat_id}",
    dependencies=[Depends(verify_access)]
)
def update_chat(
    chat_id: UUID,
    request: RenameChatRequest
):

    title = request.title.strip()

    if not title:

        raise HTTPException(
            status_code=400,
            detail="Title cannot be empty."
        )

    rename_chat(str(chat_id), title)

    return {
        "message": "Chat renamed successfully."
    }


# Delete chat
@app.delete(
    "/api/chats/{chat_id}",
    dependencies=[Depends(verify_access)]
)
def remove_chat(chat_id: UUID):

    delete_chat(str(chat_id))

    return {
        "message": "Chat deleted successfully."
    }
