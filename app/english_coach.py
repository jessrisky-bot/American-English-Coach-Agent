def correct_sentence(sentence):
 
    corrected = sentence
 
    rules = {
        "discuss about": "discuss",
        "very exciting about": "very excited about",
        "more better": "better",
        "can able": "can"
    }
 
    corrections_count = 0
    found_mistakes = []
 
    for mistake, correction in rules.items():
 
        if mistake in corrected.lower():
            corrections_count += 1
            found_mistakes.append(mistake)

        corrected = corrected.replace(
            mistake,
            correction
        )
 
    return corrected, corrections_count, found_mistakes
