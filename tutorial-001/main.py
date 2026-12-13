import os
from huggingface_hub import InferenceClient

# Amazon Ergo model identifier
MODEL_ID = "Amazon-FMR/Ergo"

# Retrieve the Hugging Face API token
HF_TOKEN = os.getenv("HF_TOKEN")

# Verify that the token is available
if not HF_TOKEN:
    raise RuntimeError(
        "HF_TOKEN environment variable is not configured."
    )

# Initialize the Hugging Face inference client
client = InferenceClient(
    provider="auto",
    api_key=HF_TOKEN,
    timeout=120
)

# Define the user prompt
prompt = (
    "Explain artificial intelligence in five "
    "simple sentences for a beginner."
)

# Send the prompt to Amazon Ergo
response = client.chat.completions.create(
    model=MODEL_ID,
    messages=[
        {
            "role": "user",
            "content": prompt
        }
    ],
    max_tokens=1024
)

# Extract the generated answer
answer = response.choices[0].message.content

# Display the result
print("Amazon Ergo Response:")
print("--------------------")
print(answer or "No final text was returned.")

