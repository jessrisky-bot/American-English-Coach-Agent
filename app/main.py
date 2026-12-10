print("Welcome to Jessica's American English Coach!")

sentence = input("Enter an English sentence: ")

print("\nOriginal Sentence:")
print(sentence)

corrected = sentence

rules = {
    "discuss about": "discuss",
    "very exciting about": "very excited about",
    "more better": "better",
    "can able": "can"
}

for mistake, correction in rules.items():
    corrected = corrected.replace(mistake, correction)

print("\nSuggested Correction:")
print(corrected)

print("\nVocabulary Tip:")
print("Try using academic vocabulary when possible.")

print("\nGreat job speaking English today!")