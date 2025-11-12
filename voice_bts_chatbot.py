import joblib
import pandas as pd
import numpy as np
import pyttsx3
import speech_recognition as sr
import time

# -----------------------------
# Load your trained model
# -----------------------------
data, similarity, scaler = joblib.load("bts_recommender.pkl")
print("✅ Model loaded successfully!")

# -----------------------------
# Function to make bot speak (with reset to avoid stuck audio)
# -----------------------------
def speak(text):
    print("Bot:", text)
    try:
        engine = pyttsx3.init()
        engine.setProperty('rate', 175)
        engine.setProperty('volume', 1.0)
        engine.say(text)
        engine.runAndWait()
        engine.stop()
        del engine
    except Exception as e:
        print("Speech error:", e)

# -----------------------------
# Song recommendation function
# -----------------------------
def recommend(song_name, n=5):
    song_name = song_name.lower().strip()
    if song_name not in data['Title'].str.lower().values:
        speak(f"Sorry, I couldn't find {song_name} in BTS songs.")
        return []
    idx = data[data['Title'].str.lower() == song_name].index[0]
    sim_scores = list(enumerate(similarity[idx]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
    top = [data.iloc[i[0]].Title for i in sim_scores[1:n+1]]
    return top

# -----------------------------
# Voice command recognition
# -----------------------------
def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("\n🎧 Listening...")
        audio = r.listen(source)
    try:
        query = r.recognize_google(audio)
        print(f"🎙️ You said: {query}")
        return query.lower()
    except:
        speak("Sorry, I didn’t catch that.")
        return ""

# -----------------------------
# Chat Loop
# -----------------------------
speak("Hello! I’m your BTS voice assistant. Say a song name to get recommendations!")

while True:
    speak("Please say a BTS song name or say 'exit' to quit.")
    query = listen()

    if "exit" in query:
        speak("Goodbye! Have a dynamite day!")
        break

    if query:
        recommendations = recommend(query)
        if recommendations:
            speak(f"Here are some songs similar to {query}:")
            for song in recommendations:
                speak(song)
                time.sleep(0.5)  # small pause between songs
        else:
            speak("Sorry, I couldn't find that song.")