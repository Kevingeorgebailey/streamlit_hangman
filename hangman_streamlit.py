import random
import string
import streamlit as st

# ---- IMPORT YOUR EXISTING FILES ----
from hangman_words import word_list
from hangman_art import stages  # logo is optional

MAX_LIVES = 6


# ---- NEW GAME / RESET ----
def new_game():
    st.session_state.chosen_word = random.choice(word_list)
    st.session_state.lives = MAX_LIVES
    st.session_state.correct_letters = set()
    st.session_state.wrong_letters = set()
    st.session_state.game_over = False
    st.session_state.message = ""
    st.session_state.guess = ""


# ---- INITIALISE SESSION STATE ----
if "chosen_word" not in st.session_state:
    new_game()

# Shortcuts
chosen_word = st.session_state.chosen_word
lives = st.session_state.lives
correct_letters = st.session_state.correct_letters
wrong_letters = st.session_state.wrong_letters
game_over = st.session_state.game_over

# ---- PAGE SETUP ----
st.set_page_config(page_title="Hangman", page_icon="🎯", layout="centered")

st.title("🎯 Hangman")
st.write("Guess the word one letter at a time. You have 6 lives.")

# Build current display (underscores + correct letters)
display = ""
for letter in chosen_word:
    if letter in correct_letters:
        display += letter
    else:
        display += "_"

st.markdown(f"### ⭐ **{lives}/{MAX_LIVES} LIVES LEFT**")
st.header(" ".join(display))

if st.session_state.message:
    st.info(st.session_state.message)

# Show ASCII stage
stage = stages[lives]
st.code(stage, language="text")



# Show wrong guesses
if wrong_letters:
    st.write("Wrong guesses:", ", ".join(sorted(wrong_letters)))

# ---- INPUT + BUTTON ----
col1, col2 = st.columns([3, 1])

with col1:
    guess = st.text_input(
        "Guess a letter:",
        max_chars=1,
        key="guess",
    )

with col2:
    submit = st.button("Guess")


# ---- PROCESS GUESS ----
def process_guess(letter: str):
    letter = letter.lower()

    # validation
    if not letter or len(letter) != 1 or letter not in string.ascii_lowercase:
        st.session_state.message = "Please enter a single letter (a–z)."
        return

    # already guessed?
    if letter in correct_letters or letter in wrong_letters:
        st.session_state.message = f"You already guessed '{letter}'."
        return

    # correct guess
    if letter in chosen_word:
        correct_letters.add(letter)
        st.session_state.message = f"✅ Good guess: '{letter}' is in the word!"
    else:
        wrong_letters.add(letter)
        st.session_state.lives -= 1
        st.session_state.message = (
            f"You guessed '{letter}', that's not in the word. You lose a life."
        )

    # lose condition
    if st.session_state.lives == 0:
        st.session_state.game_over = True
        st.session_state.message = (
            f"💀 You lose! The word was **{chosen_word}**."
        )

    # win condition
    if all(l in correct_letters for l in chosen_word):
        st.session_state.game_over = True
        st.session_state.message = "🎉 YOU WIN!"


if submit and not game_over:
    process_guess(guess)
    st.rerun()


# ---- PLAY AGAIN ----
if st.session_state.game_over:
    if st.button("🔁 Play again"):
        new_game()
        st.experimental_rerun()
