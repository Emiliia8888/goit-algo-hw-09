import time
from typing import Dict, List
import math

def find_coins_greedy(amount: int, coins: List[int]) -> Dict[int, int]:
    """
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    result = {}
    remaining = amount

    for coin in sorted(coins, reverse=True):
        if remaining >= coin:
            count = remaining // coin
            result[coin] = count
            remaining -= coin * count

    return result


def find_min_coins(amount: int, coins: List[int]) -> Dict[int, int]:
    """
    Time Complexity: O(amount * n)
    Space Complexity: O(amount)
    """
    # dp[i] = minimum number of coins needed for amount i
    dp = [math.inf] * (amount + 1)
    dp[0] = 0

    # track which coin was last used
    last_coin = [-1] * (amount + 1)

    for i in range(1, amount + 1):
        for coin in coins:
            if coin <= i and dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
                last_coin[i] = coin

    # reconstruct solution
    result = {}
    current = amount

    while current > 0:
        coin = last_coin[current]
        result[coin] = result.get(coin, 0) + 1
        current -= coin

    return result

def benchmark(amount, coins: List[int]):
    print(f"\nAmount: {amount}, Coins: {coins}")

    start = time.perf_counter()
    greedy_result = find_coins_greedy(amount, coins)
    greedy_time = (time.perf_counter() - start) * 1000

    start = time.perf_counter()
    dp_result = find_min_coins(amount, coins)
    dp_time = (time.perf_counter() - start) * 1000

    print(f"Greedy time: {greedy_time:.3f} ms - {greedy_result}")
    print(f"DP time:     {dp_time:.3f} ms - {dp_result}")


if __name__ == '__main__':
    # Both approaches produce the same result
    benchmark(113, [50, 25, 10, 5, 2, 1])

    # Greedy fails - 6+6 is optimal
    benchmark(12, [10, 6, 1])

    # DP is slow
    for amount in [1_000, 5_000, 10_000, 50_000]:
        benchmark(amount,[500, 100, 50, 20, 10, 5, 2, 1])
