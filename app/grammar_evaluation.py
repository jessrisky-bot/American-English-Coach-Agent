"""Compare local Ollama models on five English grammar examples.

Run from the project root:
    python app/grammar_evaluation.py

Review model responses manually; response times are not accuracy scores.
"""

import time
import ollama

MODELS = ["llama3.2:3b", "qwen3:4b-instruct"]

TEST_SENTENCES = [
    ("Today, I taught my students financial accounting.", "Correct"),
    ("My students was very happy yesterday.", "My students were very happy yesterday."),
    ("I explained the statement of cash flows to my students.", "Correct"),
    ("I am looking forward to meet you.", "I am looking forward to meeting you."),
    ("I have been teaching accounting for ten years.", "Correct"),
]

SYSTEM_PROMPT = (
    "You are a careful American English tutor. Check whether the sentence "
    "is grammatically correct. Do not invent mistakes or make unnecessary "
    "corrections. If correct, explicitly say it is correct. If incorrect, "
    "provide the corrected sentence and briefly explain the actual grammar "
    "rule. Preserve accurate accounting terminology and the original meaning. "
    "Keep feedback concise."
)


def evaluate_model(model_name):
    print("\n" + "=" * 60)
    print("MODEL:", model_name)
    print("=" * 60)
    for number, (sentence, expected) in enumerate(TEST_SENTENCES, 1):
        print(f"\nTEST {number}")
        print("Sentence:", sentence)
        print("Expected:", expected)
        start = time.perf_counter()
        try:
            response = ollama.chat(
                model=model_name,
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": f"Evaluate this sentence: {sentence}"},
                ],
                options={"temperature": 0},
            )
            elapsed = time.perf_counter() - start
            print(f"Response time: {elapsed:.2f} seconds")
            print("AI Feedback:")
            print(response["message"]["content"])
        except Exception as error:
            print("Evaluation error:", error)
        print("-" * 60)


def main():
    print("AMERICAN ENGLISH COACH - AI MODEL GRAMMAR EVALUATION")
    print("Manual review required: this script does not grade model accuracy.")
    for model in MODELS:
        evaluate_model(model)
    print("\nEvaluation completed. Review corrections and explanations manually.")


if __name__ == "__main__":
    main()
