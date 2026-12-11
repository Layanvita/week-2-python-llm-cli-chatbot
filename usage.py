
def estimate_tokens(text):
    # Educational approximation: 4 characters per token.
    return max(1, (len(text) + 3) // 4)


def estimate_cost(prompt, response):

    input_tokens = estimate_tokens(prompt)
    output_tokens = estimate_tokens(response)

    # EXAMPLE PRICES ONLY, NOT ACTUAL PROVIDER PRICING.
    input_price = 0.50
    output_price = 1.50

    cost = (
        input_tokens * input_price
        + output_tokens * output_price
    ) / 1_000_000

    return cost
