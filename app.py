# detective-name.py
import streamlit as st
from datetime import date

st.set_page_config(
    page_title="CASE FILE 027",
    page_icon="🔎",
    layout="centered"
)

# -------------------------------
# GAME STATE
# -------------------------------

if "stage" not in st.session_state:
    st.session_state.stage = 0

if "letters" not in st.session_state:
    st.session_state.letters = []

def next_stage():
    st.session_state.stage += 1
    st.rerun()

def add_letter(letter):
    if letter not in st.session_state.letters:
        st.session_state.letters.append(letter)

# -------------------------------
# HEADER
# -------------------------------

st.title("🔎 CASE FILE 027")
st.caption("Department of Unnecessary Mysteries")
st.divider()

stage = st.session_state.stage

# -------------------------------
# STAGE 0: INTRODUCTION
# -------------------------------

if stage == 0:

    st.subheader("CONFIDENTIAL INVESTIGATION")

    st.write("""
    Detective Aastha,

    An archive has been compromised.

    One document carries your name.

    Its contents have been encrypted.

    Your task is to investigate the evidence,
    identify the contradictions, and uncover
    the truth behind CASE FILE 027.

    """)

    if st.button("ACCEPT CASE"):
        next_stage()

# -------------------------------
# STAGE 1: TIMELINE
# -------------------------------

elif stage == 1:

    st.subheader("EVIDENCE 001: THE ARCHIVE")

    st.write("""
    Three records have been recovered.

    **Record A:** Created December 28, 2026.

    **Record B:** Sealed December 30, 2026.

    **Record C:** Accessed January 2, 2027.

    Today is January 1, 2027.

    Which record contains the impossible timestamp?
    """)

    answer = st.radio(
        "Select the suspicious record:",
        ["Record A", "Record B", "Record C"],
        index=None
    )

    if st.button("SUBMIT FINDING"):

        if answer == "Record C":
            st.success("CORRECT. The archive contains a future timestamp.")
            next_stage()
        else:
            st.error("Incorrect. Examine the dates again.")

# -------------------------------
# STAGE 2: CAESAR CIPHER
# -------------------------------

elif stage == 2:

    st.subheader("EVIDENCE 002: ENCRYPTED MESSAGE")

    st.code("WKH NHB LV PRRQ")

    st.info("Hint: Caesar cipher. Shift each letter backward by 3.")

    answer = st.text_input("Enter the secret keyword:")

    if st.button("DECRYPT"):

        if answer.strip().upper() == "MOON":
            st.success("DECRYPTION SUCCESSFUL.")
            next_stage()
        else:
            st.error("Incorrect keyword.")

# -------------------------------
# STAGE 3: AUTHOR PUZZLE
# -------------------------------

elif stage == 3:

    st.subheader("EVIDENCE 003: THE AUTHOR")

    st.write("""
    The next clue is hidden within a famous author's name.

    **ARTHUR CONAN DOYLE**

    Create a valid English word using letters from this name.

    You cannot use any letter more times than it appears.
    """)

    valid_words = {
        "ANOTHER",
        "OTHER",
        "CLOUD",
        "LOUD",
        "YOU",
        "COULD",
        "RAY",
        "AUTHOR",
        "THEORY",
        "THUNDER"
    }

    answer = st.text_input("Enter your word:").strip().upper()

    if st.button("VERIFY WORD"):

        if answer in valid_words:
            st.success("WORD ACCEPTED.")
            next_stage()
        else:
            st.error("Word not recognised. Try another.")

# -------------------------------
# STAGE 4: FIRST LETTER
# -------------------------------

elif stage == 4:

    st.subheader("EVIDENCE 004: THE FIRST FRAGMENT")

    add_letter("A")

    st.write("""
    You have successfully completed the first investigation sequence.

    A fragment of the architect's identity has been recovered.
    """)

    st.metric("Recovered Letter", "A")

    st.code("A _ _ _ _ _ _ _ _ _")

    if st.button("CONTINUE INVESTIGATION"):
        next_stage()

# -------------------------------
# STAGE 5: END OF CHAPTER ONE
# -------------------------------

elif stage == 5:

    st.subheader("CASE FILE 027: CLOSED")

    st.success("INVESTIGATION COMPLETE")

    st.write("""
    You have successfully completed the investigation.

    However, one record remains unexplained.

    The archive contains evidence that does not
    belong to this case.

    No further information is available.

    — The Department of Unnecessary Mysteries
    """)

    st.code("IDENTITY FRAGMENT: A")

st.divider()
st.caption("CASE FILE 027 | Fictional interactive mystery")
