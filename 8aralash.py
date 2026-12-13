def invert_dictionary(data: dict) -> dict:
    natija = {}

    for key in data:
        value = data[key]

        if value not in natija:
            natija[value] = []

        natija[value].append(key)

    return natija


data = {"a": 1, "b": 2, "c": 1}

print(invert_dictionary(data))