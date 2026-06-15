import streamlit as st
import functions

todos = functions.read_file()

st.title('My todo app')
st.subheader('This is my todo app')
st.checkbox('This is a checkbox')


for index,item in enumerate(todos):
    st.checkbox(item,key='{}-{}'.format(index,item))


st.text_input(label='',key='text',placeholder='Enter new todo')