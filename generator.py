import os
import openai  # or use llama-cpp, transformers, etc.

class Generator:
    def __init__(self):
        openai.api_key = os.getenv("OPENAI_API_KEY")

    def generate(self, query, context):
        prompt = f"""You are an assistant. Use the context to answer the query accurately.

Context:
{context}

Query: {query}
Answer:"""
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",  # or use mistral/zephyr if local
            messages=[{"role": "user", "content": prompt}],
            stream=True
        )
        return response
