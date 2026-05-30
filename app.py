import streamlit as st
from transformers import pipeline

text_transformer = pipeline('text2text-generation')

st.title('AI Text Transformer')

input_text = st.text_area('Enter your text')

styles = ['Formal', 'Informal', 'Humorous', 'Serious']
style = st.selectbox('Choose a rewrite style', styles)

if st.button('Transform Text'):
    if style == 'Formal':
        output = text_transformer(input_text, max_length=200)
    elif style == 'Informal':
        output = text_transformer(input_text, max_length=150)
    elif style == 'Humorous':
        output = text_transformer(input_text, max_length=250)
    elif style == 'Serious':
        output = text_transformer(input_text, max_length=100)
    st.write(output[0]['generated_text'])