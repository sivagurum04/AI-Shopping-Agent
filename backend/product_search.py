
import os
import requests
import json
import logging

from dotenv import load_dotenv

from cache import (
    generate_cache_key,
    get_cached_results,
    save_cached_results
)

load_dotenv()

logger = logging.getLogger(__name__)

API_KEY = os.getenv("SERPAPI_API_KEY")


# Search products from a particular platform
def search_products(query, min_price=None,
                    max_price=None, engine="flipkart"):

    # Validate search engine
    if engine not in ("flipkart", "amazon"):
        raise ValueError("Unsupported search engine")

    # Generate cache key
    cache_key = generate_cache_key(
        query=query,
        min_price=min_price,
        max_price=max_price,
        engine=engine
    )

    # Check cached results
    cached_products = get_cached_results(cache_key)

    if cached_products is not None:
        return cached_products

    print("CACHE MISS:", cache_key)

    url = "https://serpapi.com/search.json"

    params = {
        "engine": engine,
        "api_key": API_KEY
    }

    # Flipkart parameters
    if engine == "flipkart":

        params["q"] = query

        if min_price is not None:
            params["min_price"] = min_price

        if max_price is not None:
            params["max_price"] = max_price

    # Amazon parameters
    elif engine == "amazon":

        params["k"] = query
        params["amazon_domain"] = "amazon.in"

    try:

        response = requests.get(
            url,
            params=params,
            timeout=30
        )

        # Handle API rate limit
        if response.status_code == 429:

            logger.warning(
                "%s API rate limit reached.", engine
            )

            return []

        # Handle authorization errors
        if response.status_code in (401, 403):

            logger.error(
                "%s API authorization failed.", engine
            )

            return []

        # Handle other HTTP errors
        if response.status_code != 200:

            logger.error(
                "%s search failed with status %s",
                engine,
                response.status_code
            )

            return []

        # Parse JSON response
        data = response.json()

        # Validate response format
        if not isinstance(data, dict):

            logger.error(
                "%s returned an invalid response.", engine
            )

            return []

        # Handle SerpApi errors
        if "error" in data:

            logger.error(
                "%s API returned an error.", engine
            )

            return []

        products = data.get("organic_results", [])

        if not isinstance(products, list):
            return []

        normalized_products = []

        for product in products:

            if not isinstance(product, dict):
                continue

            price = product.get("extracted_price")

            if not isinstance(price, (int, float)):
                continue

            # Apply budget filters to both platforms
            if min_price is not None and price < min_price:
                continue

            if max_price is not None and price > max_price:
                continue

            normalized_products.append({
                "platform": engine,
                "product_id": (
                    product.get("product_id")
                    if engine == "flipkart"
                    else product.get("asin")
                ),
                "title": product.get("title"),
                "brand": product.get("brand"),
                "price": price,
                "currency": "INR",
                "rating": product.get("rating"),
                "image": product.get("thumbnail"),
                "link": (
                    product.get("link_clean")
                    or product.get("link")
                )
            })

        # Save successful results in cache
        save_cached_results(
            cache_key,
            normalized_products
        )

        return normalized_products

    # Handle request timeout
    except requests.exceptions.Timeout:

        logger.warning(
            "%s search timed out.", engine
        )

        return []

    # Handle internet connection failure
    except requests.exceptions.ConnectionError:

        logger.warning(
            "%s connection failed.", engine
        )

        return []

    # Handle other request and JSON errors
    except (requests.RequestException, ValueError):

        logger.error(
            "%s search could not be completed.", engine
        )

        return []


# Search both platforms
def search_all_platforms(query, min_price=None,
                         max_price=None):

    flipkart_products = search_products(
        query,
        min_price,
        max_price,
        engine="flipkart"
    )

    amazon_products = search_products(
        query,
        min_price,
        max_price,
        engine="amazon"
    )

    all_products = flipkart_products + amazon_products

    return all_products


# Test the program
if __name__ == "__main__":

    query = input("Enter product name: ")

    products = search_all_platforms(query)

    print(json.dumps(
        products,
        indent=4,
        ensure_ascii=False
    ))

    print(f"\nTotal products found: {len(products)}")
