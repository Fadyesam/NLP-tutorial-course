# Import NLTK
import nltk

# Download stopwords dataset (run once)
nltk.download('stopwords')

# Import stopwords corpus
from nltk.corpus import stopwords

# Get English stop words
stop_words = set(stopwords.words('english'))

# Print stop words
print("Stop Words in English:\n")
print(stop_words)


# Example of filtering stop words from a sentence
# Import tokenizer
from nltk.tokenize import word_tokenize

# Download tokenizer model
nltk.download('punkt')

# Example sentence
text = "This is a simple example to show how to remove stop words in NLP"

# Tokenize sentence into words
words = word_tokenize(text)

# Remove stop words
filtered_words = []

for word in words:
    if word.lower() not in stop_words:
        filtered_words.append(word)

print("\nOriginal Words:")
print(words)

print("\nAfter Removing Stop Words:")
print(filtered_words)

#example2 
# Import NLTK library
import nltk

# Download stopwords dataset (run once)
nltk.download('stopwords')

# Import tokenizers
from nltk.tokenize import sent_tokenize, word_tokenize

# Import stopwords
from nltk.corpus import stopwords


# Example text
data = "All work and no play makes jack dull boy. All work and no play makes jack a dull boy."


# Get English stop words
stopWords = set(stopwords.words('english'))


# Convert the text into words (tokenization)
words = word_tokenize(data)


# Create empty list for filtered words
wordsFiltered = []


# Remove stop words
for w in words:
    if w.lower() not in stopWords:
        wordsFiltered.append(w)


# Print filtered words
print(wordsFiltered) 