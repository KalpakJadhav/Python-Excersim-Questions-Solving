
def maximum_value(maximum_weight, items):
    # Create a DP array initialized with zeros
    dp = [0] * (maximum_weight + 1)

    # Process each item
    for item in items:
        weight = item["weight"]
        value = item["value"]

        # Iterate backwards to avoid selecting an item more than once
        for capacity in range(maximum_weight, weight - 1, -1):
            dp[capacity] = max(
                dp[capacity],
                dp[capacity - weight] + value
            )

    return dp[maximum_weight]
