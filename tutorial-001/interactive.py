import os
from huggingface_hub import InferenceClient

MODEL_ID = "Amazon-FMR/Ergo"

token = os.getenv("HF_TOKEN")

if not token:
    raise RuntimeError("HF_TOKEN is not configured.")

client = InferenceClient(
    provider="auto",
    api_key=token,
    timeout=120
)

print("Amazon Ergo Interactive Assistant")
print("Type 'exit' to close the application.")
print()

while True:
    question = input("You: ").strip()

    if question.lower() == "exit":
        print("Goodbye!")
        break

    if not question:
        continue

    try:
        response = client.chat.completions.create(
            model=MODEL_ID,
            messages=[
                {
                    "role": "user",
                    "content": question
                }
            ],
            max_tokens=1024
        )

        answer = response.choices[0].message.content
        print("\nErgo:", answer or "No final text returned.")
        print()

    except Exception as error:
        print(
            "Inference request failed:",
            type(error).__name__
        )
