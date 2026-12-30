from server import ask_gemini, review_with_gemini

plan = "Sell foam rollers online. No return policy. Ads start on day one."
goal = "Earn the trust of first customers"

print(ask_gemini("Say hello in one short sentence."))
print(review_with_gemini(plan, goal, "demo", 1))
print(review_with_gemini(plan, goal, "demo", 3))
