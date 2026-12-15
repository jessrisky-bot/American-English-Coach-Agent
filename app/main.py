import streamlit as st
import csv
import pandas as pd
from datetime import date
from english_coach import correct_sentence
from ai_coach import get_ai_feedback
from speech_recognition import transcribe_audio
from text_to_speech import generate_speech
from conversation_coach import get_conversation_response

selected_model = st.selectbox(
    "🤖 Choose Your AI Model",
    ["llama3.2:3b", "qwen3:4b-instruct"]
)

if "conversation_history" not in st.session_state:
    st.session_state.conversation_history = []

if "conversation_audio" not in st.session_state:
    st.session_state.conversation_audio = None   

if "attempts" not in st.session_state:
    st.session_state.attempts = 0
    
if "mistakes" not in st.session_state:
    st.session_state.mistakes = {}
    

if "scores" not in st.session_state:
    st.session_state.scores = []

st.set_page_config(
    page_title="American English Coach Agent",
    page_icon="🇺🇸",
    layout="centered"
)

st.title("🇺🇸 Jessica's American English Coach Agent")

st.markdown(
    """
    Welcome! Practice your American English by entering a sentence below.

    The coach will provide:
    - Grammar corrections
    - Explanations
    - American English suggestions
    - Vocabulary tips
    """
)

st.divider()

sentence = st.text_area(
    "Enter an English sentence:",
    height=100
)

if st.button("Check My English"):

    corrected, corrections_count, found_mistakes = correct_sentence(sentence)

    for mistake in found_mistakes:
        if mistake not in st.session_state.mistakes:
            st.session_state.mistakes[mistake] = 0

        st.session_state.mistakes[mistake] += 1

    score = max(100 - (corrections_count * 10), 60)
    
    st.session_state.attempts += 1
    st.session_state.scores.append(score)

    with open("data/progress.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date.today(), score]) 

    st.subheader("🏆 English Score")
    st.metric("Current Score", f"{score}/100")
    st.progress(score / 100)

    if score >= 90:
        level = "Advanced"
    elif score >= 80:
        level = "Proficient"
    elif score >= 70:
        level = "Developing"
    else:
        level = "Beginner"

    st.write(f"**English Level:** {level}")

    average_score = sum(st.session_state.scores) / len(st.session_state.scores)

    st.divider()
    st.subheader("📈 Learning Progress")

    st.write(f"Practice Attempts: {st.session_state.attempts}")

    st.write(f"Average Score: {average_score:.1f}/100")

    history = pd.read_csv("data/progress.csv")

    best_score = history["Score"].max()
    lifetime_average = history["Score"].mean()
    total_sessions = len(history)

    st.divider()
    st.header("🏆 Lifetime Statistics")

    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("🏆 Best Score", best_score)

    with col2:
        st.metric("📈 Average", f"{lifetime_average:.1f}")

    with col3:
        st.metric("📚 Sessions", total_sessions)

    st.success(
            f"Great work! Across {total_sessions} practice sessions, "
            f"your best score is {best_score} and your lifetime "
            f"average is {lifetime_average:.1f}."
    )

    st.subheader("📈 Score Trend")
    st.line_chart(history["Score"])

    st.divider()
    st.subheader("📊 Common Mistakes")

    if st.session_state.mistakes:

        for mistake, count in st.session_state.mistakes.items():
            st.write(f"• {mistake}: {count}")

        most_common = max(
            st.session_state.mistakes,
            key=st.session_state.mistakes.get
        )

        advice = {
            "very exciting about":
                "Use 'very excited' when describing how you feel.",
            "more better":
                "Use 'better'. 'More better' is grammatically incorrect.",
            "discuss about":
                "Use 'discuss' without 'about'.",
            "can able":
                "Use either 'can' or 'able to', but not both together."
        }

        st.info(
            f"🎯 Most Frequent Mistake: {most_common}"
        )

        if most_common in advice:
            st.write(
                f"💡 Coaching Tip: {advice[most_common]}"
         )

    if score >= 90:
        st.success("🌟 Excellent English! Keep it up.")
    elif score >= 80:
        st.info("👍 Good progress. You're developing strong English skills.")
    elif score >= 70:
        st.warning("📚 Keep practicing. You're improving steadily.")
    else:
        st.error("💪 More practice needed. Don't give up!")

    
    st.divider()
    st.subheader("✅ Grammar Correction")
    st.write(corrected)

    st.subheader("📖 Explanation")

    if corrected != sentence:
        st.write(
            f"Your sentence contained {corrections_count} issue(s). "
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

    st.success(
        "🎉 Excellent effort! Daily practice is one of the fastest ways to improve spoken American English."
    )

st.divider()

st.subheader("🤖 AI-Powered English Coach")

if st.button("Get AI Feedback"):
    if sentence.strip():
        with st.spinner("Your AI coach is thinking..."):
            try:
                feedback = get_ai_feedback(sentence, model=selected_model)
                st.success("AI feedback is ready!")
                st.write(feedback)

                spoken_audio = generate_speech(feedback)

                st.subheader("🔊 Listen to Your AI Coach")
                st.audio(spoken_audio, format="audio/wav")

            except Exception as error:
                st.error(f"Unable to get AI feedback: {error}")
    else:
        st.warning("Please enter an English sentence first.")

st.divider()

st.subheader("🎤 Speaking Practice")

st.write("Record yourself speaking English.")

audio = st.audio_input("Record your voice")

if audio is not None:
    st.success("Your voice was recorded successfully!")
    st.audio(audio)       

    if st.button("Transcribe My Speech"):
        with st.spinner("Converting your speech to text..."):
            try:
                transcription = transcribe_audio(audio)

                st.subheader("📝 Your Spoken Words")
                st.write(transcription)
                if transcription.strip():
                    st.subheader("🤖 AI Response")

                    feedback = get_ai_feedback(transcription)
                    st.write(feedback)

                    spoken_audio = generate_speech(feedback)

                    st.subheader("🔊 Listen to Your AI Coach")
                    st.audio(spoken_audio, format="audio/wav")
                else:
                    st.warning("No speech was detected. Please try recording again.")


            except Exception as error:
                st.error(f"Speech recognition error: {error}")

st.divider()

st.header("💬 Conversation Practice")

st.write(
    "Practice natural American English conversations with your AI coach."
)

user_message = st.text_input(
    "Your message to the AI Coach:"
)

st.write("Or speak your message:")

conversation_recording = st.audio_input(
    "🎤 Record Your Conversation",
    key="conversation_microphone"
)

if conversation_recording is not None:
    if st.button("🎤 Speak to My Coach"):

        with st.spinner("Understanding your speech..."):
            try:
                spoken_message = transcribe_audio(conversation_recording)
                st.session_state.spoken_message = spoken_message
                st.session_state.send_spoken_message = bool(spoken_message.strip())
                st.success("Your speech has been transcribed!")
                st.write(spoken_message)
            except Exception as error:
                st.error(f"Transcription error: {error}")

for message in st.session_state.conversation_history:
                    with st.chat_message(message["role"]):
                        st.write(message["content"])

if st.session_state.conversation_audio is not None:
    st.subheader("🔊 Listen to Your Conversation Coach")
    st.audio(
        st.session_state.conversation_audio,
        format="audio/wav"
    )                      
                        
send_button_clicked = st.button("Send Message")

send_voice_clicked = st.session_state.get("send_spoken_message", False)

if send_button_clicked or send_voice_clicked:
    if send_voice_clicked:
        message_to_send = st.session_state.get("spoken_message", "").strip()
    else:
        message_to_send = user_message.strip()

    if message_to_send:
        with st.spinner("Your conversation coach is thinking..."):
            try:
                response = get_conversation_response(
                    message_to_send,
                    st.session_state.conversation_history,
                    model=selected_model
                )

                st.session_state.conversation_history.append({
                    "role": "user",
                    "content": message_to_send
                })

                st.session_state.conversation_history.append({
                    "role": "assistant",
                    "content": response
                })

                st.session_state.conversation_audio = generate_speech(response)

                st.session_state.spoken_message = ""
                st.session_state.send_spoken_message = False

                st.rerun()

            except Exception as error:
                st.error(f"Conversation error: {error}")
    else:
        st.warning("Please enter a message first.")