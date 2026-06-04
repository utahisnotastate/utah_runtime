// Zero-SDK intent: resolved at runtime via SemanticBinder (dry-run without UTAH_API_KEY)
async function checkout() {
  const result = await Utah.Stripe.charge({ amount: 500, currency: "usd" });
  console.log("Semantic call bridged:", JSON.stringify(result));
}

checkout();
