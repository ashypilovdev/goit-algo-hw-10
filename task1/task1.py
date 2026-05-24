import time

COINS = [50, 25, 10, 5, 2, 1]

def find_coins_greedy(amount: int) -> dict:
    result = {}
    for coin in COINS:
        if amount >= coin:
            count = amount // coin
            result[coin] = count
            amount -= coin * count
    return result

def find_min_coins(amount: int) -> dict:
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    coin_used = [0] * (amount + 1)

    for i in range(1, amount + 1):
        for coin in COINS:
            if coin <= i and dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
                coin_used[i] = coin

    result = {}
    while amount > 0:
        coin = coin_used[amount]
        result[coin] = result.get(coin, 0) + 1
        amount -= coin
    return dict(sorted(result.items()))

# Test
print("=== Тест для суми 113 ===")
print("Жадібний:", find_coins_greedy(113))
print("ДП:      ", find_min_coins(113))

# Benchmark
test_amounts = [113, 1000, 10000, 100000]
print("\n=== Порівняння часу виконання ===")
for amount in test_amounts:
    t0 = time.perf_counter()
    for _ in range(100):
        find_coins_greedy(amount)
    greedy_time = (time.perf_counter() - t0) / 100 * 1e6

    t0 = time.perf_counter()
    find_min_coins(amount)
    dp_time = (time.perf_counter() - t0) * 1e6

    print(f"Сума {amount:>7}: Жадібний = {greedy_time:.2f} мкс | ДП = {dp_time:.2f} мкс")