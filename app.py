import streamlit as st
import random

st.set_page_config(page_title="Hangman Game", page_icon="🕵️‍♂️")

st.title("🕵️‍♂️ Hangman Game")

#Words List
words = ["python", "streamlit", "developer", "coding", "hangman", "variable", "function"]

#Initialize Session State
if "word" not in st.session_state:
    st.session_state.word = random.choice(words)
if "guessed_letters" not in st.session_state:
    st.session_state.guessed_letters = []
if "game_over" not in st.session_state:
    st.session_state.game_over = False
if "lives" not in st.session_state:
    st.session_state.lives = 6
if "wins" not in st.session_state:
    st.session_state.wins = 0
if "losses" not in st.session_state:
    st.session_state.losses = 0
if "message" not in st.session_state:
    st.session_state.message = "Good Luck!"

#Logic to Check Win/Lose
win = all(letter in st.session_state.guessed_letters for letter in st.session_state.word)
lose = st.session_state.lives <= 0

if win and not st.session_state.game_over:
    st.session_state.wins += 1
    st.session_state.game_over = True
    st.session_state.message = f"🎉 You Won! The Word was: {st.session_state.word}"

elif lose and not st.session_state.game_over:
    st.session_state.losses += 1
    st.session_state.game_over = True
    st.session_state.message = f"💀 You Lost! The Word was: {st.session_state.word}"

#Layout Columns
left_col, right_col = st.columns([2, 1])

with right_col:
    st.write(f"🪕 Hangman State")
    st.image(f"hangman_images/hangman{6 - st.session_state.lives}.jpg", width=200)

with left_col:
    #Display Word with Blanks
    display_word = " ".join([l if l in st.session_state.guessed_letters else "_" for l in st.session_state.word])
    st.subheader("Word to Guess")
    st.code(display_word, language="text")

    #Game Info
    st.write(f"❤️ Lives Left: **{st.session_state.lives}**")
    st.write(f"📝 Guessed: {', '.join(st.session_state.guessed_letters).upper()}")

#Status Message
if st.session_state.game_over:
    if win: st.success(st.session_state.message)
    else: st.error(st.session_state.message)
else:
    st.info(st.session_state.message)

#Letters Button Grid
st.subheader("Keyboard")
letters = "abcdefghijklmnopqrstuvwxyz"
cols = st.columns(13)

for idx, letter in enumerate(letters):
    col = cols[idx % 13]

    #Disables If Game is Over or Letter Already Guessed
    is_guessed = letter in st.session_state.guessed_letters
    if col.button(letter.upper(), key=letter, disabled=st.session_state.game_over or is_guessed):
        st.session_state.guessed_letters.append(letter)
        if letter not in st.session_state.word:
            st.session_state.lives -= 1
            st.session_state.message = f"❌ '{letter.upper()}' is not in the Word!"
        else:
            st.session_state.message = f"✅ Nice! '{letter.upper()}' is Correct!"

        st.rerun()

#Reset Game
if st.button("🔄 New Game", use_container_width=True):
    st.session_state.word = random.choice(words)
    st.session_state.guessed_letters = []
    st.session_state.lives = 6
    st.session_state.game_over = False
    st.session_state.message = "New Game Started! Good Luck!"
    st.rerun()

# Scoreboard
st.divider()
st.subheader("📊 Scoreboard")
c1, c2 = st.columns(2)
c1.metric("Wins", st.session_state.wins)
c2.metric("Losses", st.session_state.losses)