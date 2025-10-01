import streamlit as st
import streamlit.components.v1 as components

from src.utils.password_generators import PinGenerator, RandomPasswordGenerator, MemorablePasswordGenerator

col1, col2, col3 = st.columns([1, 5, 1])

with col2:
    # st.write(centered_bold_text("🔑 Password Generator", size=32),unsafe_allow_html=True)
    st.header("🔑 Password Generator")


choice = st.radio(
    "Pick one",
    ("PIN Generator", 'Random Password Generator', 'Memorable Password Generator')
)

if choice == 'PIN Generator':
    col1, col2, col3 = st.columns([1, 5, 1])

    with col2:
        # st.markdown(centered_bold_text("PIN Generator", size=32),unsafe_allow_html=True)
        st.subheader("PIN Generator")
        pin_length = st.slider('PIN length:', 4, 16, 6)

        pin_generator = PinGenerator(pin_length)
        if st.button("Generate"):
            st.write(fr'Your PIN is: ``` {pin_generator.generate()} ``` ')


if choice == 'Random Password Generator':
    st.subheader("Random Pasword Generator")

    password_length = st.slider('Password length:', 4, 64, 8)

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        number = st.toggle('Number')
    with col2:
        symbol = st.toggle('Symbol')
    with col3:
        lowercase = st.toggle('Lower Case')
    with col4:
        uppercase = st.toggle('Upper Case')

    if st.button("Generate"):
        random_password_generator = RandomPasswordGenerator(
        length=password_length,
        include_numbers=number,
        include_symbols=symbol,
        include_lowercase=lowercase,
        include_uppercase=uppercase
    )
        st.write(fr'Your password is: ``` {random_password_generator.generate()} ``` ')

if choice == 'Memorable Password Generator':
    st.subheader("Memorable-Password Genertor")

    col = st.columns([1, 1, 1])
    with col[0]:
        number_of_words = st.number_input('Number of Words (between 4 and 12)', 4, 12, 4)
    with col[1]:
        separator = st.text_input("Separator", '-')
        
    with col[2]:
        st.write('Capitalization')
        capitalization = st.toggle('Capitalized words')


    words_source = st.radio(
        "Select a library for words:",
        ('nltk', 'file')
    )

    if words_source == 'file':
        word_library = st.file_uploader("Upload a .txt file", type=["txt"])
        if word_library is None:
            st.info("Please upload a TXT file to see its contents.")
    if words_source == 'nltk':
        word_library = None,


    if st.button('Generate'):
        memorable_password_generator = MemorablePasswordGenerator(
            number_of_words=number_of_words,
            separator=separator,
            capitalization=capitalization,
            words_source=words_source,
            word_library=word_library
        )
        mem_pass = memorable_password_generator.generate()
        st.write(fr'Your password is: ``` {mem_pass} ``` ')




    







# if choice == 'Memorable Password Generator':
#     pass