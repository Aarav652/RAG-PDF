# 1.modules
import os
from sentence_transformers import SentenceTransformer
import json


# 2.model use to make embeddings for the text data in the pdf files
model = SentenceTransformer(
    "nomic-ai/nomic-embed-text-v1.5")


# 3.all files in the WORKING-Pdf directory
r=(os.listdir("WORKING-Pdf"))
print(len(r))


#4.making embeddings for the text data in the pdf files and storing them in 
# the pdf_with_embeddings directory
for file in r:
    with open(f"WORKING-Pdf/{file}", "r",encoding='utf-8') as f:
        data = json.load(f)
        for chunk in data:
            page = chunk["page"]
            text = chunk["text"]
            embedding = model.encode(text)
            with open(f"pdf_with_embeddings/{file}", "a", encoding='utf-8') as f:
                f.write(json.dumps({"page": page, "text": text, "embedding": embedding.tolist()}) + "\n")
                print(f"Processed of file: {file}")
