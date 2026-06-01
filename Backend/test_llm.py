from retrieval import retrieve_chunks

from llm_response import generate_response


query = "What is ticket price?"


chunks = retrieve_chunks(query)


answer = generate_response(
    query,
    chunks
)


print("\nAI RESPONSE:\n")

print(answer)