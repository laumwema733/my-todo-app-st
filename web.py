import streamlit as st
from streamlit import session_state

import functions

todos = functions.read_file()

def add_todo():
    todo = st.session_state['new_todo'].strip()
    todos.append(todo + '\n')
    functions.update_file(todos)
    st.session_state['new_todo'] = ''



st.title('My todo app')
st.subheader('This is my todo app')



for index,item in enumerate(todos):
    checkbox = st.checkbox(item,key=index)
    if checkbox:
        todos.pop(index)
        functions.update_file(todos)
        del st.session_state[index]
        st.rerun()



st.text_input(label='',key='new_todo',placeholder='Enter new todo', on_change= add_todo)

# session_state
# print('hello')