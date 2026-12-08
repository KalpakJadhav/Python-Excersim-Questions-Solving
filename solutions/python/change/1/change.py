
def find_fewest_coins(coins, target):
    if target < 0:
        raise ValueError("target can't be negative")

    if target == 0:
        return []

    if not coins:
        raise ValueError("can't make target with given coins")

    if any(coin <= 0 for coin in coins):
        raise ValueError("coins must be positive")

    # dp[i] stores the minimum coins needed to make amount i.
    dp = [float('inf')] * (target + 1)
    dp[0] = 0

    # Store the last coin used for each amount.
    last_coin = [None] * (target + 1)

    for amount in range(1, target + 1):
        for coin in coins:
            if coin <= amount and dp[amount - coin] + 1 < dp[amount]:
                dp[amount] = dp[amount - coin] + 1
                last_coin[amount] = coin

    if dp[target] == float('inf'):
        raise ValueError("can't make target with given coins")

    # Reconstruct the answer.
    result = []
    amount = target

    while amount > 0:
        coin = last_coin[amount]
        result.append(coin)
        amount -= coin

    return result
