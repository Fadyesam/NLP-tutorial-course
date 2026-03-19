# Import the lemmatizer from NLTK
from nltk.stem import WordNetLemmatizer

# Create a lemmatizer object
lemmatizer = WordNetLemmatizer()

# Lemmatize the word "playing" as a verb
print(lemmatizer.lemmatize('playing', pos='v'))

# Lemmatize the word "playing" as a noun
print(lemmatizer.lemmatize('playing', pos='n'))

# Lemmatize the word "playing" as an adjective
print(lemmatizer.lemmatize('playing', pos='a'))

# Lemmatize the word "playing" as an adverb
print(lemmatizer.lemmatize('playing', pos='r'))