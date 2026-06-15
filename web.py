import streamlit as st
import functions

todos = functions.read_file()

def add_todo():
    todo = st.session_state['new_todo'].strip()
    todos.append(todo + '\n')
    functions.update_file(todos)
    st.session_state['new_todo'] = ''

st.title('My todo app')
st.subheader('This is my todo app')
st.checkbox('This is a checkbox')


for index,item in enumerate(todos):
    st.checkbox(item,key='{}-{}'.format(index,item))


st.text_input(label='',key='new_todo',placeholder='Enter new todo', on_change= add_todo)

print('hello')