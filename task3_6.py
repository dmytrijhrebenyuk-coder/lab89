import string
import matplotlib.pyplot as plt
import nltk
from nltk.corpus import gutenberg, stopwords
from nltk.probability import FreqDist
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize

for name in ["gutenberg", "stopwords", "wordnet", "punkt_tab"]:
    nltk.download(name, quiet=True)


def chart(data, title, filename):
    words, counts = zip(*data)
    plt.figure(figsize=(9, 5))
    plt.bar(words, counts)
    plt.title(title)
    plt.xlabel("Слово")
    plt.ylabel("Кількість")
    plt.tight_layout()
    plt.savefig(filename, dpi=150)
    plt.show()


raw = gutenberg.raw("chesterton-thursday.txt")
tokens = word_tokenize(raw)

# Завдання 3
words = [t.lower() for t in tokens if any(ch.isalnum() for ch in t)]
print("Кількість слів:", len(words))
print("Унікальних слів:", len(set(words)))
print(f"Частка унікальних: {len(set(words)) / len(words):.1%}")

# Завдання 4
top = FreqDist(words).most_common(10)
print("\nТоп-10 слів:", top)
chart(top, "10 найуживаніших слів", "top_words.png")

# Завдання 5
stop = set(stopwords.words("english"))
clean = [w for w in words
         if w not in stop and w.strip(string.punctuation) == w and w.isalpha()]
top_clean = FreqDist(clean).most_common(10)
print("\nТоп-10 без стоп-слів і пунктуації:", top_clean)
chart(top_clean, "10 найуживаніших слів без стоп-слів", "top_clean.png")

# Завдання 6
lemmatizer = WordNetLemmatizer()
lemmas = [lemmatizer.lemmatize(w) for w in clean]
print("\nТоп-10 після лематизації:")
for word, count in FreqDist(lemmas).most_common(10):
    print(f"{word:12} {count}")
