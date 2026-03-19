# Import NLTK library
import nltk

# Open the text file in read mode
file = open('NLTK.txt', 'r')

# Read the file content
read_file = file.read()

# Convert the text into tokens (words)
tokens = nltk.word_tokenize(read_file)

# Create an NLTK text object
text = nltk.Text(tokens)

# Search for the word "language" and show its context
match = text.concordance('language')