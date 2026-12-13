def remove_stopwords(text: str, stopwords: set[str]) -> list[str]:
    sozlar = text.split()

    natija = list(filter(lambda x: x not in stopwords, sozlar))

    return natija


text = "this is a simple text for testing"
stopwords = {"is", "a", "for"}

print(remove_stopwords(text, stopwords))