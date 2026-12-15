import ollama


def get_conversation_response(
    user_message,
    conversation_history=None,
    model="llama3.2:3b"
):
    if conversation_history is None:
        conversation_history = []

    system_message = {
        "role": "system",
        "content": (
            "You are Jessica's friendly American English conversation coach. "
            "Speak naturally using clear American English. "
            "Help the learner improve grammar, vocabulary, and speaking fluency. "
            "First determine whether the learner's sentence is grammatically correct. "
            "Before identifying an error, check whether the sentence already contains "
            "a subject, a verb, and a complete grammatical structure. "
            "Never claim that a word is missing when it is already present. "
        "Do not suggest an identical sentence as a grammar correction. "

            "If the sentence is correct, do not invent mistakes or unnecessary corrections. "
            "If there is a genuine grammar mistake, briefly provide the corrected sentence "
            "and explain the specific grammar rule accurately. "
            "Clearly distinguish grammar corrections from optional style suggestions. "
            "Preserve accurate academic and technical terminology, especially accounting terms. "
            "Never change the learner's intended meaning. "
            "Keep responses short, natural, and encouraging. "
            "Ask exactly one relevant follow-up question to continue the conversation. "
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
        model=model,
        messages=messages
    )

    return response["message"]["content"]