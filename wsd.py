from nltk.wsd import lesk
from nltk.tokenize import word_tokenize
from nltk.corpus import wordnet

# Sample sentence with ambiguous word
sentence = "He sat on the bank of the river"
word = "bank"

# Tokenize the sentence
tokens = word_tokenize(sentence)

# Apply Lesk algorithm
sense = lesk(tokens, word)

# Display the sense
if sense:
    print("Predicted sense:", sense)
    print("Definition     :", sense.definition())
else:
    print("Sense not found.")
