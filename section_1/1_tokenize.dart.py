# Import the main NLP library
import nltk

# Download the tokenizer model (needed only the first time)
nltk.download('punkt')

# Import sentence tokenizer
from nltk.tokenize import sent_tokenize

# Example text
mytext = "Hello Adam, how are you? I hope everything is going well. Today is a good day, see you dude."

# Split the text into sentences
print("\nsent_tokenize :", sent_tokenize(mytext))


# Another example with abbreviation (Mr.)
mytext = "Hello Mr. Adam, how are you? I hope everything is going well. Today is a good day, see you dude."

# Sentence tokenizer understands that 'Mr.' is not the end of a sentence
print("\nsent_tokenize :", sent_tokenize(mytext))


# Import word tokenizer
from nltk.tokenize import word_tokenize

# Same text again
mytext = "Hello Mr. Adam, how are you? I hope everything is going well. Today is a good day, see you dude."

# Split the text into words (tokens)
print("\nword_tokenize :", word_tokenize(mytext))


# Example with another language (French)
mytext = "Bonjour M. Adam, comment allez-vous? J'espere que tout va bien. Aujourd'hui est un bon jour."

# Tokenize sentences in French
print("\nsent_tokenize (French):", sent_tokenize(mytext, "french"))