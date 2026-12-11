import streamlit as st

st.title("🇺🇸 American English Coach Agent")

sentence = st.text_area(
    "Enter an English sentence:",
    height=100
)

if st.button("Check My English"):

    corrected = sentence

    rules = {
        "discuss about": "discuss",
        "very exciting about": "very excited about",
        "more better": "better",
        "can able": "can"
    }

    for mistake, correction in rules.items():
        corrected = corrected.replace(mistake, correction)

    st.subheader("✅ Grammar Correction")
    st.write(corrected)

    st.subheader("📖 Explanation")

    if corrected != sentence:
        st.write(
            "Your sentence contained one or more grammar issues. "
            "The corrected version improves standard English usage."
        )
    else:
        st.write(
            "Great job! No grammar issues were detected using the current rules."
        )

    st.subheader("🇺🇸 American English Version")

    american_version = corrected.replace(
        "Today we will",
        "Today we'll"
    )

    st.write(american_version)

    st.subheader("📚 Vocabulary Tip")

    st.write(
        "In formal and academic English, consider using verbs such as "
        "'analyze', 'examine', 'evaluate', or 'explore' instead of repeatedly "
        "using common verbs like 'look at' or 'talk about'."
    )

    st.success("Great job practicing English today!")