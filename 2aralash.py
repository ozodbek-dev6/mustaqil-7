def find_long_words(text: str) -> list[tuple]:
    sozlar = text.split()

    uzun_sozlar = filter(lambda x: len(x) >= 5, sozlar)

    natija = list(map(lambda x: (x, len(x)), uzun_sozlar))

    return natija


text = "hello my friend from uzbekistan"

print(find_long_words(text))