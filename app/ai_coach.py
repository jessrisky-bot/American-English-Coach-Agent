import ollama


def get_ai_feedback(sentence, model="llama3.2:3b"):
    response = ollama.chat(
        model=model,
            messages=[
               {
                "role": "system",
                "content": (
                    "You are a careful and friendly American English coach. "
                    "First determine whether the learner's sentence is grammatically correct. "
                    "If it is correct, explicitly say 'Your sentence is correct.' "
                    "Do not invent mistakes or make unnecessary corrections. "
                    "If there is a genuine grammar error, provide the corrected sentence "
                    "and explain the specific grammar rule accurately and briefly. "
                    "Clearly separate grammar corrections from optional style suggestions. "
                    "Preserve accurate academic and technical terminology. "
                    "Never change the meaning of the learner's sentence. "
                    "Use clear, natural American English suitable for learners. "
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