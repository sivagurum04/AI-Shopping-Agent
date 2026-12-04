
import re
from rapidfuzz import fuzz


# Normalize product titles
def normalize_title(title):

    title = (title or "").lower()

    # Standardize storage and RAM formatting
    title = re.sub(
        r"(\d+)\s*(gb|tb)\b",
        r"\1\2",
        title
    )

    # Remove punctuation
    title = re.sub(r"[^\w\s]", " ", title)

    # Remove extra spaces
    title = " ".join(title.split())

    return title


# Extract product specifications
def extract_specifications(title):

    title = normalize_title(title)

    ram = set(re.findall(
        r"\b(\d+gb)\s*ram\b",
        title
    ))

    storage = set(re.findall(
        r"\b\d+(?:gb|tb)\b",
        title
    )) - ram

    model_ids = set(re.findall(
        r"\b[a-z]+\d+[a-z0-9]*\b",
        title
    ))

    numbers = set(re.findall(
        r"\b\d+\b",
        title
    ))

    colors = set(re.findall(
        r"\b(black|white|blue|green|red|"
        r"silver|grey|gray|gold|purple|pink)\b",
        title
    ))

    colors = {
        "grey" if color == "gray" else color
        for color in colors
    }

    return {
        "ram": ram,
        "storage": storage,
        "model_ids": model_ids,
        "numbers": numbers,
        "colors": colors
    }

# Validate product specifications
def specifications_match(title1, title2):

    specs1 = extract_specifications(title1)
    specs2 = extract_specifications(title2)

    for key in [
        "ram",
        "storage",
        "model_ids",
        "numbers",
        "colors"
    ]:

        value1 = specs1[key]
        value2 = specs2[key]

        # Reject conflicting known specifications
        if value1 and value2 and value1 != value2:
            return False

    return True


# Calculate product similarity
def is_same_product(product1, product2, threshold=85):

    title1 = normalize_title(product1.get("title"))
    title2 = normalize_title(product2.get("title"))

    if not title1 or not title2:
        return False

    brand1 = (product1.get("brand") or "").strip().lower()
    brand2 = (product2.get("brand") or "").strip().lower()

    if brand1 and brand2 and brand1 != brand2:
        return False

    if not specifications_match(title1, title2):
        return False

    score = fuzz.token_sort_ratio(title1, title2)

    return score >= threshold


# Remove repeated product IDs

def remove_duplicates(products):

    seen_ids = set()
    seen_products = set()

    unique_products = []

    for product in products:

        platform = (product.get("platform") or "").lower()
        product_id = product.get("product_id")

        title = normalize_title(
            product.get("title") or ""
        )

        price = product.get("price")

        id_key = (platform, product_id)

        product_key = (
            platform,
            title,
            price
        )

        # Check duplicate product ID
        if product_id and id_key in seen_ids:
            continue

        # Check duplicate product listing
        if title and product_key in seen_products:
            continue

        if product_id:
            seen_ids.add(id_key)

        if title:
            seen_products.add(product_key)

        unique_products.append(product)

    return unique_products



# Group products with matching titles
def group_products(products):

    groups = {}

    for product in products:

        title = normalize_title(
            product.get("title")
        )

        if not title:
            continue

        matched = False

        for group_key, items in groups.items():

            if all(
                is_same_product(product, item)
                for item in items
            ):

                items.append(product)
                matched = True
                break

        if not matched:

            group_key = f"group_{len(groups)}"
            groups[group_key] = [product]

    return groups


# Compare prices across platforms
def compare_prices(products):

    products = remove_duplicates(products)

    groups = group_products(products)

    comparisons = []

    for title, items in groups.items():

        best_offers = {}

        for item in items:

            platform = item["platform"]

            if (
                platform not in best_offers
                or item["price"] <
                best_offers[platform]["price"]
            ):
                best_offers[platform] = item

        offers = sorted(
            best_offers.values(),
            key=lambda item: item["price"]
        )

        # Compare only multiple platforms
        if len(offers) < 2:
            continue

        cheapest = offers[0]
        expensive = offers[-1]

        comparisons.append({
            "title": cheapest["title"],
            "offers": offers,
            "best_platform": cheapest["platform"],
            "lowest_price": cheapest["price"],
            "highest_price": expensive["price"],
            "savings": round(
                expensive["price"] -
                cheapest["price"], 2
            ),
            "match_type": "fuzzy_specification_match"
        })

    return comparisons


# ==========================================
# OFFLINE TESTING
# ==========================================

if __name__ == "__main__":

    import json

    # TEST 1: Duplicate removal and price comparison

    products = [
        {
            "platform": "flipkart",
            "product_id": "FK001",
            "title": "Samsung Galaxy F07 (Green, 64 GB)",
            "price": 11999
        },
        {
            "platform": "flipkart",
            "product_id": "FK001",
            "title": "Samsung Galaxy F07 (Green, 64 GB)",
            "price": 11999
        },
        {
            "platform": "amazon",
            "product_id": "AM001",
            "title": "SAMSUNG Galaxy F07 Green 64GB",
            "price": 11499
        },
        {
            "platform": "amazon",
            "product_id": "AM002",
            "title": "Samsung Galaxy F07 Green 128GB",
            "price": 13999
        }
    ]

    print("\n===== TEST 1: PRICE COMPARISON =====\n")

    unique = remove_duplicates(products)

    print("Original products:", len(products))
    print("Unique products:", len(unique))

    result = compare_prices(unique)

    print("Total comparisons:", len(result))

    print(json.dumps(result, indent=4))


    # TEST 2: Realistic marketplace titles

    print("\n===== TEST 2: MATCHING DEBUG =====\n")

    product1 = {
        "title": "Samsung Galaxy F07 Green 64GB"
    }

    product2 = {
        "title": "Samsung Galaxy F07 (Green, 64 GB) (4 GB RAM)"
    }

    print("Product 1:", product1["title"])
    print("Product 2:", product2["title"])

    print("\nNormalized title 1:",
          normalize_title(product1["title"]))

    print("Normalized title 2:",
          normalize_title(product2["title"]))

    print("\nSpecifications 1:",
          extract_specifications(product1["title"]))

    print("Specifications 2:",
          extract_specifications(product2["title"]))

    print("\nSpecifications match:",
          specifications_match(
              product1["title"],
              product2["title"]
          ))

    print("Similarity:",
          fuzz.token_sort_ratio(
              normalize_title(product1["title"]),
              normalize_title(product2["title"])
          ))

    print("Same product:",
          is_same_product(product1, product2))


    # TEST 3: Different storage variants

    print("\n===== TEST 3: DIFFERENT VARIANTS =====\n")

    product3 = {
        "title": "Samsung Galaxy F07 Green 128GB"
    }

    print("Product 1:", product1["title"])
    print("Product 3:", product3["title"])

    print("Same product:",
          is_same_product(product1, product3))

    print("\n===== TEST 4: CONFLICTING SPECIFICATIONS =====\n")

    test_cases = [
        (
            "Different RAM",
            "Samsung Galaxy F07 Green 64GB 4GB RAM",
            "Samsung Galaxy F07 Green 64GB 8GB RAM",
            False
        ),
        (
            "Different Color",
            "Samsung Galaxy F07 Green 64GB",
            "Samsung Galaxy F07 Black 64GB",
            False
        ),
        (
            "Different Model",
            "Samsung Galaxy F07 Green 64GB",
            "Samsung Galaxy F06 Green 64GB",
            False
        ),
        (
            "Different Laptop Storage",
            "Lenovo IdeaPad Slim 3 8GB RAM 512GB SSD",
            "Lenovo IdeaPad Slim 3 8GB RAM 256GB SSD",
            False
        ),
        (
            "Reordered Title",
            "Samsung Galaxy F07 Green 64GB",
            "Samsung Galaxy F07 64GB Green",
            True
        )
    ]

    for name, title1, title2, expected in test_cases:

        result = is_same_product(
            {"title": title1},
            {"title": title2}
        )

        status = "PASSED" if result == expected else "FAILED"

        print(f"{name}: {result} - {status}")
