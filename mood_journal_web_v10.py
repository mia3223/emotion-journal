import streamlit as st
import datetime
import json
import os
import pandas as pd

SAVE_FILE = "mood_history.json"

# --- Load or create history ---
if os.path.exists(SAVE_FILE):
    with open(SAVE_FILE, "r", encoding="utf-8") as f:
        try:
            mood_history = json.load(f)
        except:
            mood_history = {}
else:
    mood_history = {}

# --- Page setup ---
st.set_page_config(page_title="🪶 Emotion Journal", page_icon="🪶", layout="centered")

# --- Custom CSS ---
st.markdown("""
<style>
body {
    background: linear-gradient(180deg, #f8f5f1 0%, #f3eee8 100%);
    font-family: "Georgia", "Times New Roman", serif;
    color: #2f251f;
}
.main {
    background-color: #fffcf7;
    border-radius: 15px;
    padding: 40px;
    margin: 30px auto;
    width: 90%;
    max-width: 720px;
    box-shadow: 0 3px 8px rgba(0,0,0,0.1);
    border: 1px solid #e4ded4;
    background-image: linear-gradient(to bottom, transparent 95%, rgba(0,0,0,0.04) 96%);
    background-size: 100% 2.8em;
    position: relative;
}
.decor {
    text-align: center;
    color: #a7937b;
    font-size: 28px;
    margin-bottom: 5px;
}
.header-title {
    font-family: "Georgia", serif;
    color: #3c3026;
    text-align: center;
    font-size: 28px;
    margin-bottom: 15px;
    border-bottom: 2px dashed #d3c7b8;
    padding-bottom: 5px;
}
.chatbox {
    background-color: #ffffff;
    border-left: 4px solid #a7937b;
    border-radius: 8px;
    padding: 14px 20px;
    margin: 10px 0;
    font-size: 16px;
    box-shadow: 0 2px 4px rgba(0,0,0,0.05);
}
.userbox {
    background-color: #e6dacf;
    color: #2f251f;
    border-radius: 8px;
    padding: 14px 20px;
    margin: 10px 0;
    text-align: right;
}
div.stButton > button {
    background-color: #a7937b;
    color: white;
    border: none;
    padding: 8px 20px;
    border-radius: 10px;
    font-size: 15px;
    margin-top: 8px;
}
div.stButton > button:hover {
    background-color: #c1ac94;
}
.navbar {
    display:flex;
    justify-content:flex-start;
    margin-bottom:10px;
}
</style>
""", unsafe_allow_html=True)

# --- Emotion Responses ---
emotion_responses = {
    "happy": ("😊", 2, "It’s lovely to see you feeling happy today. Take a moment to notice what brought that joy."),
    "good": ("🙂", 1, "A peaceful day can be deeply fulfilling. You’re finding balance — keep it up."),
    "calm": ("😌", 1, "A calm heart is a strong one. Enjoy the quiet moments."),
    "grateful": ("💖", 2, "Gratitude fills your day with warmth. Remember the people or things that make you feel this way."),
    "sad": ("😢", -2, "It’s okay to feel sad. Give yourself permission to rest and feel — emotions are meant to be felt, not fought."),
    "unhappy": ("😞", -2, "You sound down. It’s alright — treat yourself with kindness, and the light will return."),
    "tired": ("😴", -1, "You must have been working hard. Rest is a form of love toward yourself."),
    "stressed": ("😟", -1, "Stress weighs heavily, but it means you care. Take a breath — one thing at a time."),
    "anxious": ("😰", -2, "Anxiety can be overwhelming. Try to ground yourself — you’re safe in this moment."),
    "angry": ("😠", -1, "Anger shows that your feelings matter. Breathe slowly before you respond."),
    "frustrated": ("😣", -1, "Frustration means you care about the outcome. Pause, then continue gently."),
    "lonely": ("🥺", -2, "Feeling lonely is tough. Reach out, or write down your thoughts — your feelings deserve space."),
    "lost": ("😔", -2, "It’s okay to not have all the answers. You’re still growing."),
    "down": ("😢", -2, "Feeling low is normal. Try to rest, and be gentle with yourself today.")
}

# --- State ---
if "step" not in st.session_state:
    st.session_state.step = 1
if "username" not in st.session_state:
    st.session_state.username = ""
if "last_page" not in st.session_state:
    st.session_state.last_page = 1

today = datetime.date.today().isoformat()

# --- Navbar (Back button now truly goes to last page) ---
def navbar(show_back=True):
    st.markdown("<div class='navbar'>", unsafe_allow_html=True)
    col = st.columns([1, 8])
    with col[0]:
        if show_back and st.button("⬅ Back"):
            st.session_state.step, st.session_state.last_page = st.session_state.last_page, st.session_state.step
            st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

# --- Step 1: Welcome ---
if st.session_state.step == 1:
    navbar(False)
    st.markdown("<div class='main'>", unsafe_allow_html=True)
    st.markdown("<div class='decor'>✦ ✧ ✦</div>", unsafe_allow_html=True)
    st.markdown("<div class='header-title'>Emotion Journal</div>", unsafe_allow_html=True)
    st.markdown("<div class='chatbox'>Welcome to your private journal — a calm space to reflect and express freely.</div>", unsafe_allow_html=True)
    name = st.text_input("Before we begin, what’s your name?")
    if st.button("Next ➡"):
        if name.strip():
            st.session_state.username = name
            st.session_state.last_page = 1
            st.session_state.step = 2
            st.rerun()
        else:
            st.warning("Please enter your name to continue.")
    st.markdown("</div>", unsafe_allow_html=True)

# --- Step 2: Mood Input ---
elif st.session_state.step == 2:
    navbar()
    st.markdown("<div class='main'>", unsafe_allow_html=True)
    st.markdown("<div class='header-title'>Daily Mood Entry</div>", unsafe_allow_html=True)
    st.markdown(f"<p><b>Hello {st.session_state.username}</b>, how are you feeling today ({today})?</p>", unsafe_allow_html=True)
    mood_text = st.text_input("Describe your mood (e.g., tired, calm, anxious, good):")
    if st.button("Submit 💬"):
        if mood_text.strip():
            emoji, score, response = "🙂", 0, "Thank you for sharing your feelings."
            for k, (em, s, msg) in emotion_responses.items():
                if k in mood_text.lower():
                    emoji, score, response = em, s, msg
                    break
            entry = {
                "date": today,
                "mood": mood_text,
                "emoji": emoji,
                "response": response,
                "score": score,
                "reflection": "",
                "time": datetime.datetime.now().strftime("%H:%M:%S")
            }
            mood_history[today] = entry
            with open(SAVE_FILE, "w", encoding="utf-8") as f:
                json.dump(mood_history, f, ensure_ascii=False, indent=2)
            st.session_state.last_page = 2
            st.session_state.step = 3
            st.rerun()
        else:
            st.warning("Please describe your current mood.")
    st.markdown("</div>", unsafe_allow_html=True)

# --- Step 3: Feedback ---
elif st.session_state.step == 3:
    navbar()
    entry = mood_history.get(today, {})
    st.markdown("<div class='main'>", unsafe_allow_html=True)
    st.markdown("<div class='header-title'>Your Mood Reflection</div>", unsafe_allow_html=True)
    st.markdown(f"<div class='userbox'>{entry.get('mood','')}</div>", unsafe_allow_html=True)
    st.markdown(f"<div class='chatbox'>{entry.get('emoji','')} {entry.get('response','')}</div>", unsafe_allow_html=True)
    st.markdown("<div class='chatbox'>Would you like to reflect more or view your history?</div>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("📝 Reflect"):
            st.session_state.last_page = 3
            st.session_state.step = 4
            st.rerun()
    with col2:
        if st.button("📜 History"):
            st.session_state.last_page = 3
            st.session_state.step = 5
            st.rerun()
    with col3:
        if st.button("💬 New Entry"):
            st.session_state.last_page = 3
            st.session_state.step = 2
            st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

# --- Step 4: Reflection ---
elif st.session_state.step == 4:
    navbar()
    st.markdown("<div class='main'><div class='header-title'>📝 Daily Reflection</div>", unsafe_allow_html=True)
    reflection = st.text_area("Write your thoughts or what you learned today:")
    if st.button("Save Reflection"):
        if reflection.strip():
            mood_history[today]["reflection"] = reflection
            with open(SAVE_FILE, "w", encoding="utf-8") as f:
                json.dump(mood_history, f, ensure_ascii=False, indent=2)
            st.success("Your reflection has been saved.")
        else:
            st.warning("Please write something before saving.")
    st.markdown("</div>", unsafe_allow_html=True)

# --- Step 5: History ---
elif st.session_state.step == 5:
    navbar()
    st.markdown("<div class='main'><div class='header-title'>📔 Your Past Entries</div>", unsafe_allow_html=True)
    if mood_history:
        df = pd.DataFrame([
            {
                "Date": d,
                "Mood": v.get("mood", v.get("text","")),
                "Emoji": v.get("emoji",""),
                "Reflection": v.get("reflection",""),
                "Time": v.get("time","")
            } for d, v in mood_history.items()
        ])
        st.dataframe(df)
    else:
        st.info("No entries yet. Write your first emotion today.")
    st.markdown("</div>", unsafe_allow_html=True)

# --- Future Feature Section (just for expansion) ---
st.sidebar.markdown("### 🌟 Future Features (coming soon!)")
st.sidebar.markdown("""
- 🧠 **AI-guided reflection questions**  
  *(e.g., “What do you think caused this feeling?”)*  

- 🕯️ **Night Mode (dark beige theme)**  

- 📔 **PDF Export for monthly diary print**  

- 🌷 **Add photo upload to attach a moment’s image**
""")
