
export function getSafeMarketplaceLink(product) {

  if (!product?.link) return null

  const domains = {
    amazon: "amazon.in",
    flipkart: "flipkart.com"
  }

  const domain = domains[product.platform]

  if (typeof domain !== "string") return null

  try {

    const url = new URL(product.link)

    const validDomain =
      url.hostname === domain ||
      url.hostname.endsWith("." + domain)

    if (
      url.protocol !== "https:" ||
      !validDomain ||
      url.username ||
      url.password ||
      url.port
    ) {
      return null
    }

    return url.href

  } catch {

    return null

  }

}