
from product_matcher import remove_duplicates, normalize_title
from preference_extractor import extract_preferences
from product_search import search_all_platforms
from product_filter import (
    filter_products,
    feature_matches,
    contains_phrase
)

import json
import re


def get_core_model(preferences):

    model = normalize_title(preferences.model or "")

    # Remove specifications already present in features
    for feature in preferences.features:

        feature = normalize_title(feature)

        if re.fullmatch(
            r"(4g|5g|\d+(gb|tb))",
            feature
        ):
            model = re.sub(
                r"\b" + re.escape(feature) + r"\b",
                "",
                model
            )

    return " ".join(model.split())


def build_search_query(preferences):

    parts = [
        preferences.brand,
        preferences.model or preferences.category,
        *preferences.features,
        preferences.use_case
    ]

    words = []

    for part in parts:

        if part:

            for word in part.split():

                if word.lower() not in [
                    item.lower() for item in words
                ]:
                    words.append(word)

    return " ".join(words)


def calculate_score(product, preferences):

    score = 0

    title = normalize_title(
        product.get("title") or ""
    )

    brand = normalize_title(
        product.get("brand") or ""
    )

    # Brand relevance - 20 points
    if preferences.brand:

        if (
            contains_phrase(title, preferences.brand)
            or brand == normalize_title(preferences.brand)
        ):
            score += 20

    # Model relevance - 50 points
    model = get_core_model(preferences)

    if model:

        if contains_phrase(title, model):
            score += 50

    # Feature relevance - 20 points
    if preferences.features:

        matched = sum(
            1 for feature in preferences.features
            if feature_matches(title, feature)
        )

        score += (
            matched / len(preferences.features)
        ) * 20

    # Rating - 10 points
    try:

        rating = float(product.get("rating"))

        if 0 <= rating <= 5:
            score += rating / 5 * 10

    except (TypeError, ValueError):
        pass

    return round(score, 2)


def recommend_products(user_input):

    preferences = extract_preferences(user_input)

    if not preferences.category:

        return {
            "message": "Please specify a product category.",
            "recommendations": []
        }

    query = build_search_query(preferences)

    products = search_all_platforms(
        query=query,
        min_price=preferences.min_price,
        max_price=preferences.max_price
    )

    products = remove_duplicates(products)

    products = filter_products(
        products,
        preferences
    )

    for product in products:

        product["score"] = calculate_score(
            product,
            preferences
        )

    ranked_products = sorted(
        products,
        key=lambda product: product["score"],
        reverse=True
    )

    return {
        "preferences": preferences.model_dump(),
        "search_query": query,
        "total_products": len(products),
        "recommendations": ranked_products[:5]
    }


if __name__ == "__main__":

    user_input = input(
        "What would you like to buy? "
    )

    result = recommend_products(user_input)

    print(json.dumps(
        result,
        indent=4,
        ensure_ascii=False
    ))
