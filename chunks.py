import os
import nltk
import json
from nltk.tokenize import sent_tokenize

nltk.download('punkt')

with open("'''/Users/ayushkumarjha/Downloads/AI Training Document.pdf'''", "r") as f:
    text = f.read()

sentences = sent_tokenize(text)
chunks = []
chunk = ""

for sentence in sentences:
    if len(chunk.split()) + len(sentence.split()) < 250:
        chunk += " " + sentence
    else:
        chunks.append(chunk.strip())
        chunk = sentence
chunks.append(chunk.strip())

os.makedirs("chunks", exist_ok=True)
with open("chunks/chunks.json", "w") as f:
    json.dump(chunks, f)
