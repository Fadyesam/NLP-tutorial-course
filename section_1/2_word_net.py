# Import NLTK library
import nltk

# Download WordNet dataset (run once)
nltk.download('wordnet')

# Import WordNet from NLTK
from nltk.corpus import wordnet


# -----------------------------
# Get definitions and examples
# -----------------------------

# Get meanings of the word "pain"
syn = wordnet.synsets("pain")

print("Definition of pain:")
print(syn[0].definition())

print("Example sentence:")
print(syn[0].examples())

print("\n---------------------\n")


# Get meaning of NLP
syn = wordnet.synsets("NLP")

print("Definition of NLP:")
print(syn[0].definition())

print("\n---------------------\n")


# Get meaning of Python
syn = wordnet.synsets("Python")

print("Definition of Python:")
print(syn[0].definition())

print("\n---------------------\n")


# -----------------------------
# Get synonyms
# -----------------------------

synonyms = []

# Collect synonyms of the word "computer"
for syn in wordnet.synsets("computer"):
    for lemma in syn.lemmas():
        synonyms.append(lemma.name())

print("Synonyms of computer:")
print(synonyms)

print("\n---------------------\n")


# -----------------------------
# Get antonyms
# -----------------------------

antonyms = []

# Collect antonyms of the word "small"
for syn in wordnet.synsets("small"):
    for lemma in syn.lemmas():
        if lemma.antonyms():
            antonyms.append(lemma.antonyms()[0].name())

print("Antonyms of small:")
print(antonyms)

print("\n---------------------\n")


# -----------------------------
# Word Stemming
# -----------------------------

# Import Porter Stemmer
from nltk.stem import PorterStemmer

# Create stemmer object
stemmer = PorterStemmer()

# Example word
word = "working"

print("Original word:", word)
print("Stemmed word:", stemmer.stem(word))