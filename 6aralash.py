def group_by_first_letter(words: list[str]) -> dict:
    natija = {}

    for x in words:
        harf = x[0]

        if harf not in natija:
            natija[harf] = []

        natija[harf].append(x)

    return natija


words = ["apple", "arm", "banana", "cat", "code"]

print(group_by_first_letter(words))