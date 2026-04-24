import re, simplemma, wordfreq, sys

word_ns = {
    word: n
    for n, word in enumerate(wordfreq.top_n_list("en", 200_000), start=1)
}

text = sys.stdin.read()
words = set(re.findall(r'[a-z]+', text.lower()))

def get_n(word):
    word_normalized = simplemma.lemmatize(word, lang="en")
    return word_ns.get(word_normalized, float("+inf"))

for word in sorted(words, key=get_n):
    n = get_n(word)
    print(word, "-", "UNKNOWN" if n == float("+inf") else n)
