def common_unique_items(a: list[int], b: list[int]) -> tuple:
    x = set(a) & set(b)
    x = sorted(x)
    return tuple(x)


list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6]

print(common_unique_items(list1, list2))