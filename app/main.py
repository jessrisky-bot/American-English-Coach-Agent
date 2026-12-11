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

    st.subheader("Suggested Correction")
    st.write(corrected)

    st.subheader("Vocabulary Tip")
    st.write("Try using academic vocabulary when possible.")