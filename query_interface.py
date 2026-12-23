# 1.modules
import json
import sentence_transformers
import os
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
import streamlit as st


#2.model to be used to generate embedding for query
model = sentence_transformers.SentenceTransformer(
    "nomic-ai/nomic-embed-text-v1.5")


#3.taking query input from user and generating embedding for the query
query = st.text_input("Enter your query:", "What is the main topic of the PDF?")
def generate_query_embedding(query):
    print(f"Generating embedding for query: {query}")
    query_embedding = model.encode(query)
    return query_embedding.tolist()


#4.using the function to generate embedding for the query
query_embedding = generate_query_embedding(query)


#5.all files in the pdf_with_embeddings directory
files=os.listdir("pdf_with_embeddings/")


#6.it is for the purpose of creating a single json file from all the json files present in 
# the pdf_with_embeddings directory.
'''all_data = []
for file in files:
    with open(f"pdf_with_embeddings/{file}", "r",encoding='utf-8') as f:
        for line in f:
            data = json.loads(line)
            all_data.append(data)
            

print(pd.DataFrame(all_data))     
with open('data.json', 'w', encoding='utf-8') as f:
    json.dump(all_data, f, ensure_ascii=False, indent=2)

'''

# 7.seeing the similarity between the query embedding 
# and the embeddings of the text data in the pdf files and getting the top 5 results for the query.
with open('data.json', 'r', encoding='utf-8') as f:
    all_data = json.load(f)
similarity_scores = cosine_similarity(
    [query_embedding],
    [item["embedding"] for item in all_data]
)[0]


# 8.spliting the top 5 results for the query and storing them in the top_results
top_indices = similarity_scores.argsort()[-5:][::-1]
top_results = []

for top_index in top_indices:
    result = all_data[top_index]
    result.pop("embedding", None)
    top_results.append(result)


# 9.storing the top 5 results for the query in the top_results.json file
with open('top_results.json', 'w', encoding='utf-8') as f:
    json.dump(top_results, f, ensure_ascii=False, indent=2)


# 10.reading the top_results.json file and displaying it in the streamlit app when the button is clicked
with open("top_results.json", "r", encoding="utf-8") as f:
    content = json.load(f)

if st.button("Show Top 5 Results"):
    st.title("JSON Viewer")
    st.json(content)


    