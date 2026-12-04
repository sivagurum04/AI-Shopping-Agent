
import math
import re
from product_matcher import normalize_title


ACCESSORY_KEYWORDS = {
    "smartphone": [
        "back panel",
        "back cover",
        "replacement housing",
        "screen protector",
        "tempered glass",
        "phone case",
        "wall charger",
        "replacement battery",
        "mobile cover"
    ],
    "laptop": [
        "laptop bag",
        "laptop sleeve",
        "laptop stand",
        "replacement keyboard",
        "laptop charger",
        "cooling pad"
    ],
    "headphones": [
        "replacement ear pads",
        "headphone case",
        "replacement cable"
    ],
    "smartwatch": [
        "watch strap",
        "replacement strap",
        "screen protector"
    ]
}


def contains_phrase(title, phrase):

    title = normalize_title(title or "")
    phrase = normalize_title(phrase or "")

    if not phrase:
        return False

    return bool(re.search(
        r"\b" + re.escape(phrase) + r"\b",
        title
    ))


def feature_matches(title, feature):

    feature = normalize_title(feature)

    if contains_phrase(title, feature):
        return True

    feature = re.sub(
        r"\s+(storage|rom)$",
        "",
        feature
    )

    return contains_phrase(title, feature)


def is_relevant_product(product, preferences):

    title = normalize_title(
        product.get("title") or ""
    )

    if not title:
        return False

    category = normalize_title(
        preferences.category or ""
    )

    # Reject obvious accessories
    for keyword in ACCESSORY_KEYWORDS.get(category, []):

        if contains_phrase(title, keyword):
            return False

    # Validate price
    try:
        price = float(product["price"])

        if not math.isfinite(price) or price <= 0:
            return False

    except (KeyError, TypeError, ValueError):
        return False

    # Enforce budget
    if preferences.min_price is not None:

        if price < preferences.min_price:
            return False

    if preferences.max_price is not None:

        if price > preferences.max_price:
            return False

    # Brand, model and features are handled
    # by the recommendation engine.

    return True


def filter_products(products, preferences):

    return [
        product
        for product in products
        if is_relevant_product(product, preferences)
    ]
