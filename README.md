# 💜 BTS VibeBot — Your Personal Song Companion 🎶

> *When words fail, BTS lyrics speak. Let AI find the song that matches your heart.*

[![Build Status](https://img.shields.io/badge/build-success-purple?style=for-the-badge)]()
[![Powered by AI](https://img.shields.io/badge/powered%20by-AI%20%26%20Love-blueviolet?style=for-the-badge)]()
[![License](https://img.shields.io/badge/license-MIT-lightgrey?style=for-the-badge)]()
[![ARMY Forever](https://img.shields.io/badge/ARMY-forever%20💜-purple?style=for-the-badge)]()

---

<p align="center">
  <img src="https://media.giphy.com/media/du3J3cXyzhj75IOgvA/giphy.gif" alt="BTS animated banner" width="720"/>
</p>

---

## 🎤 About BTS VibeBot

**BTS VibeBot** is an AI-powered chatbot that helps BTS fans discover songs based on emotions, memories, or simple vibes. Whether you're feeling joyful, broken, or inspired — the bot finds the BTS song that speaks to your soul. 💜

It’s not just a recommender — it’s an *emotional companion* for every mood, every day, every era of BTS.

---

## ✨ Features

* 🎧 **Emotion-to-song engine** — detects your vibe and suggests the perfect BTS song.
* 💬 **Interactive chat** — talk naturally, get poetic replies with lyrics and track info.
* 🌈 **Dynamic themes** — purple gradients, smooth animations, and BTS-style UI.
* 🧠 **Built-in memory** — remembers your recent moods and recommendations.
* 🎵 **Includes all eras** — from *2 Cool 4 Skool* to *Proof*.

---

## 🚀 Quick Setup

```bash
# clone repository
git clone https://github.com/unboxing745-ctrl/CHATBOT-MODEL.git
cd CHATBOT-MODEL

# install dependencies (Python)
pip install -r requirements.txt

# start the app
python run.py
```

Then visit [http://localhost:5000](http://localhost:5000) to start chatting with your **BTS VibeBot** 💜

---

## 💬 Example Interaction

**You:** I miss someone today...
**VibeBot:** Sounds like you need *“Spring Day”*. 🌸 A timeless hug in song form.

**You:** I’m full of energy!
**VibeBot:** Then dance it out with *“IDOL”*! 💃 Remember — love yourself!

---

## 🧠 How It Works

1. **Emotion Detection:** The chatbot processes your message using NLP sentiment analysis.
2. **Recommendation Engine:** It matches your mood to the BTS song database.
3. **Context Awareness:** Learns your favorite songs over time.
4. **Response Layer:** Generates thoughtful BTS-inspired replies.

```python
emotion = get_emotion(user_input)
song = suggest_bts_song(emotion)
return f"'{song['title']}' from '{song['album']}' will match your current mood 💜"
```

---

## 🖌️ Design Language

Inspired by BTS’s brand aesthetics:

* Purple gradient backgrounds (#A855F7 → #6D28D9)
* Animated chat bubbles with fade-in motion
* Minimal, heartfelt typography with soft shadows

<p align="center">
  <img src="https://media.giphy.com/media/xT0xeJpnrWC4XWblEk/giphy.gif" alt="BTS concert aesthetic" width="640"/>
</p>

---

## 🗂️ Project Structure

```
/ ├── run.py               # Main entry point
/ ├── /data                # BTS songs, albums, mood mapping
/ ├── /models              # NLP + emotion models
/ ├── /templates           # HTML templates (chat UI)
/ ├── /static              # CSS, JS, images, icons
/ └── /config              # environment + bot config
```

---

## 🌍 Future Enhancements

* 🎤 Add voice input for hands-free chat
* 🕊️ Integrate Spotify/YouTube APIs for direct playback
* 📱 Build mobile-friendly interface
* 💭 Include daily BTS lyric inspirations

---

## 🤝 Contributing

ARMYs unite! 🫶
If you’d like to help enhance **VibeBot**, you can:

1. Fork this repo
2. Create your branch: `git checkout -b feature/emotion-detection`
3. Commit your changes: `git commit -m 'Added deeper mood matching'`
4. Push and create a PR 💜

---

## 🪄 Credits

Developed with 💜 by **unboxing745-ctrl**
Inspired by **BTS**, for ARMYs worldwide 🌍

<p align="center">
  <img src="https://media.giphy.com/media/l0HlBO7eyXzSZkJri/giphy.gif" alt="BTS Logo" width="150"/>
</p>

---

> *“You gave me the best of me, so you’ll give you the best of you.” — BTS, Magic Shop*
