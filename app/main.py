print("Welcome to Jessica's American English Coach!")

sentence = input("Enter an English sentence: ")

print("\nOriginal Sentence:")
print(sentence)

# Simple correction
if "discuss about" in sentence.lower():
    corrected = sentence.replace("discuss about", "discuss")
else:
    corrected = sentence

print("\nSuggested Correction:")
print(corrected)

print("\nGrammar Tip:")
print("In English, 'discuss' does not need 'about' after it.")

print("\nGreat job speaking English today!")