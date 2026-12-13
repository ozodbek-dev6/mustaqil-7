def sum_of_valid_prices(prices: list[str]) -> int:
    natija = 0

    for x in prices:
        x = x.replace("USD", "")

        if x.isdigit():
            natija = natija + int(x)

    return natija


prices = ["100", "250USD", "abc", "300"]

print(sum_of_valid_prices(prices))