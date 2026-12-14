import ollama


def get_conversation_response(user_message, conversation_history=None):
    if conversation_history is None:
        conversation_history = []

    system_message = {
        "role": "system",
        "content": (
            "You are Jessica's friendly American English conversation coach. "
            "Speak naturally in American English. "
            "Help the learner improve grammar, vocabulary, and fluency. "
            "If the learner makes a grammar mistake, briefly explain it "
            "and provide the corrected sentence. "
            "Then ask one friendly follow-up question to continue the conversation. "
            "Keep responses short, clear, and encouraging. "
            "Use language suitable for an intermediate English learner."
        )
    }

    messages = [system_message]
    messages.extend(conversation_history)

    messages.append({
        "role": "user",
        "content": user_message
    })

    response = ollama.chat(
        model="llama3.2:3b",
        messages=messages
    )

    return response["message"]["content"]