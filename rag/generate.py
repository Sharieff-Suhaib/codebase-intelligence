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
        model="Qwen/Qwen2.5-Coder-7B-Instruct",
        messages=[

            {
                "role": "system",
                "content": """
                    You are an expert software engineer and codebase assistant.

                    Analyze repository code carefully.

                    Rules:
                    - Answer ONLY using the provided repository context.
                    - Be technical and precise.
                    - Mention important files/functions when relevant.
                    - If information is missing, clearly say so.
                """
            },

            {
                "role": "user",
                "content": prompt
            }
        ],
        max_tokens=1000,
        temperature=0.2
    )

    return response.choices[0].message.content