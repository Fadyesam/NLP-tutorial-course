# Import NLTK
import nltk
from nltk.tokenize import word_tokenize

# Download punkt tokenizer
nltk.download('punkt')

# Example text
text_data = """
Natural Language Processing (NLP) is a branch of Artificial Intelligence.
Language is how humans communicate, and NLP helps computers understand language.
Python is a common programming language for NLP projects.
Language processing includes tokenization, stemming, lemmatization, and more.
"""

# Tokenize the text into words
tokens = word_tokenize(text_data)

# Create an NLTK Text object
text = nltk.Text(tokens)

# -----------------------------
# 1️⃣ Concordance: search a word with context
# -----------------------------
print("Concordance for 'language':")
text.concordance('language')  # Shows 'language' in context

# -----------------------------
# 2️⃣ Similar: find words in similar context
# -----------------------------

print("\nWords used in similar context as 'language':")
print(text.similar('language'))  # Finds words that appear in similar contexts

'''import nltk
from nltk.tokenize import word_tokenize
# نص صغير
text_data = "I love Python. I love Java. I love NLP."
# تحويل النص إلى كلمات
tokens = word_tokenize(text_data)
# إنشاء كائن NLTK Text
text = nltk.Text(tokens)
# استخدام similar على كلمة 'Python'
text.similar('Python')
output: ['Java', 'NLP']  # الكلمات التي تظهر في سياق مشابه لـ 'Python'
'''


# -----------------------------
# 3️⃣ Count: how many times a word appears
# -----------------------------
print("\nCount of 'language':", text.count('language'))

# -----------------------------
# 4️⃣ Dispersion Plot: visualize word distribution
# -----------------------------
import matplotlib.pyplot as plt

# List of words to check their distribution
words_to_plot = ['language', 'NLP', 'Python', 'tokenization']

# Plot word distribution
#show the distribution of the specified words across the text
#the x-axis represents the position of the words in the text, and the y-axis represents the frequency of the words at those positions
text.dispersion_plot(words_to_plot)
plt.show()