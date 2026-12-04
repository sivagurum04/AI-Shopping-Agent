
from typing import TypedDict
from uuid import uuid4

from langgraph.graph import StateGraph, START, END

from memory import memory
from preference_extractor import extract_preferences
from schemas import ShoppingPreferences
from product_search import search_all_platforms

from recommendation_engine import (
    build_search_query,
    calculate_score
)

from product_matcher import (
    remove_duplicates,
    compare_prices
)

from product_filter import filter_products

import json


# Define the agent state
class AgentState(TypedDict, total=False):

    user_input: str
    preferences: ShoppingPreferences
    search_query: str
    products: list[dict]
    recommendations: list[dict]
    comparisons: list[dict]
    message: str


# Node 1: Extract preferences
def extract_node(state: AgentState):

    user_input = state["user_input"]

    previous_preferences = state.get("preferences")

    preferences = extract_preferences(
        user_input,
        previous_preferences
    )

    return {
        "preferences": preferences,
        "search_query": "",
        "products": [],
        "recommendations": [],
        "comparisons": [],
        "message": ""
    }


# Conditional decision
def check_preferences(state: AgentState):

    if not state["preferences"].category:
        return "clarify"

    return "search"


# Node 2: Ask for clarification
def clarify_node(state: AgentState):

    return {
        "message": "What type of product would you like to buy?",
        "recommendations": []
    }


# Node 3: Search products
def search_node(state: AgentState):

    preferences = state["preferences"]

    query = build_search_query(preferences)

    products = search_all_platforms(
        query=query,
        min_price=preferences.min_price,
        max_price=preferences.max_price
    )

    products = remove_duplicates(products)

    print("\nSearch query:", query)
    print("Retrieved products:", len(products))

    return {
        "search_query": query,
        "products": products
    }




def filter_node(state: AgentState):

    preferences = state["preferences"]
    products = state["products"]

    print("\n===== EXTRACTED PREFERENCES =====")
    print(preferences.model_dump_json(indent=4))

    print("\n===== RETRIEVED PRODUCTS =====")

    from product_filter import is_relevant_product

    for index, product in enumerate(products, start=1):

        relevant = is_relevant_product(
            product,
            preferences
        )

        print(f"\nProduct {index}")
        print("Platform:", product.get("platform"))
        print("Title:", product.get("title"))
        print("Brand:", product.get("brand"))
        print("Price:", product.get("price"))
        print("Accepted:", relevant)

    filtered_products = filter_products(
        products,
        preferences
    )

    print("\n===== FILTER SUMMARY =====")
    print("Products before filtering:", len(products))
    print("Products after filtering:", len(filtered_products))
    print("Rejected products:",
          len(products) - len(filtered_products))

    return {
        "products": filtered_products
    }


# Node 5: Rank products
def rank_node(state: AgentState):

    preferences = state["preferences"]
    products = state["products"]

    scored_products = [
        {
            **product,
            "score": calculate_score(
                product,
                preferences
            )
        }
        for product in products
    ]

    ranked_products = sorted(
        scored_products,
        key=lambda product: product["score"],
        reverse=True
    )

    message = (
        "Here are your recommended products."
        if ranked_products
        else (
            "No matching products found. "
            "Try changing your requirements."
        )
    )

    return {
        "recommendations": ranked_products[:5],
        "message": message
    }


# Node 6: Compare prices
def comparison_node(state: AgentState):

    products = state["products"]

    comparisons = compare_prices(products)

    print("Total price comparisons:", len(comparisons))

    return {
        "comparisons": comparisons
    }


# Build the LangGraph workflow
workflow = StateGraph(AgentState)

workflow.add_node("extract", extract_node)
workflow.add_node("clarify", clarify_node)
workflow.add_node("search", search_node)
workflow.add_node("filter", filter_node)
workflow.add_node("rank", rank_node)
workflow.add_node("compare", comparison_node)


# Connect the nodes
workflow.add_edge(START, "extract")

workflow.add_conditional_edges(
    "extract",
    check_preferences,
    {
        "clarify": "clarify",
        "search": "search"
    }
)

workflow.add_edge("clarify", END)

workflow.add_edge("search", "filter")
workflow.add_edge("filter", "rank")
workflow.add_edge("rank", "compare")
workflow.add_edge("compare", END)


# Compile the agent with memory
shopping_agent = workflow.compile(
    checkpointer=memory
)


# Test the agent
if __name__ == "__main__":

    user_input = input(
        "What would you like to buy? "
    )

    config = {
        "configurable": {
            "thread_id": str(uuid4())
        }
    }

    result = shopping_agent.invoke(
        {
            "user_input": user_input
        },
        config=config
    )

    print(json.dumps(
        result,
        indent=4,
        ensure_ascii=False,
        default=lambda obj: obj.model_dump()
    ))
