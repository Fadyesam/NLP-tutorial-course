# Import NLTK library
import nltk

# Download the Treebank dataset (run once)
nltk.download('treebank')

# Import treebank corpus
from nltk.corpus import treebank


# Get the first parsed sentence from the dataset
t = treebank.parsed_sents('wsj_0001.mrg')[0]

# Display the parse tree
print(t)

# Draw the tree graphically
t.draw()