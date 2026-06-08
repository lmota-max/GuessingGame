import streamlit as st
import random

st.title("My cool guessing game")
st.subheader(
    "Guess a number from 1 to 100"
)

#secret = random.randint(1,100)
guess = st.number_input('Input a number between 1 and 100', min_value=1, max_value=100, step=1)
if 'secret' not in st.session_state:
    st.session_state.secret = random.randint(1,100)

if st.button('submit guess'):
    st.write('You guessed ', str(guess))
    if guess < st.session_state.secret:
        st.warning('Sorry, too low!')
    elif guess > st.session_state.secret:
        st.warning('Sorry too high')
    else:
        st.success('Yay! You Guessed It')

    if guess != st.session_state.secret:
        distance = abs(guess - st.session_state.secret)
        if distance <= 10:
            st.write('🔥 You are hot!')
        else:
            st.write('🧊 You are cold!')

if st.button('Play again'):
    st.session_state.secret = random.randint(1,100)
    st.rerun()
