import os
from dotenv import load_dotenv
from huggingface_hub import InferenceClient

load_dotenv()

API_KEY = os.getenv("HF_TOKEN")


client = InferenceClient(
    api_key=API_KEY
)


def generate_response(prompt):
    response = client.chat.completions.create(
        model = "meta-llama/Llama-3.1-8B-Instruct",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],

        max_tokens=300
    )
    return response.choices[0].message.content