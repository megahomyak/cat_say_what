import re, simplemma, wordfreq, sys

word_ns = {
    word: n
    for n, word in enumerate(wordfreq.top_n_list("en", 200_000), start=1)
}

text = sys.stdin.read()
words_set = set(re.findall(r'[a-z]+', text.lower()))

def get_n(word):
    word_normalized = simplemma.lemmatize(word, lang="en")
    return word_ns.get(word_normalized)

words_present = []
for word in words_set:
    if get_n(word) is None:
        print(word, "- NOT FOUND")
    else:
        words_present.append(word)
words_ordered = sorted(words_present, key=get_n, reverse=True)

for word in words_ordered:
    print(word, "-", get_n(word))
