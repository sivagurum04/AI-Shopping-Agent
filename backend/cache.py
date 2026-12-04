
import time
from copy import deepcopy

CACHE_TTL = 1800
MAX_CACHE_SIZE = 100

search_cache = {}


def generate_cache_key(
    query,
    min_price=None,
    max_price=None,
    engine="flipkart"
):

    return (
        " ".join(query.lower().split()),
        min_price,
        max_price,
        engine.lower()
    )


def get_cached_results(key):

    entry = search_cache.get(key)

    if entry is None:
        return None

    if time.monotonic() >= entry["expires_at"]:

        search_cache.pop(key, None)
        return None

    print("CACHE HIT:", key)

    return deepcopy(entry["products"])


def save_cached_results(key, products):

    # Do not cache empty or failed searches
    if not products:
        return

    if len(search_cache) >= MAX_CACHE_SIZE:

        oldest_key = next(iter(search_cache))
        search_cache.pop(oldest_key, None)

    search_cache[key] = {
        "products": deepcopy(products),
        "expires_at": time.monotonic() + CACHE_TTL
    }

    print("CACHE SAVED:", key)


def clear_cache():

    search_cache.clear()
