import ollama


def get_ai_feedback(sentence):
    response = ollama.chat(
        model="llama3.2:3b",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a friendly American English coach. "
                    "Correct grammar mistakes, explain corrections "
                    "clearly, and suggest natural American English. "
                    "Keep your feedback concise and encouraging."
                )
            },
            {
                "role": "user",
                "content": (
                    f"Please correct this sentence and explain "
                    f"any mistakes: {sentence}"
                )
            }
        ]
    )

    return response["message"]["content"]