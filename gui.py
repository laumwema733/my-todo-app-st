import functions
import FreeSimpleGUI as sg
import time
import os

if not os.path.exists('todos.txt'):
    with open('todos.txt','w') as f:
        pass

# sg.theme('DarkAmber')

label_clock = sg.Text(key='Clock')
label = sg.Text('Type in a to-do')
input_box = sg.InputText(tooltip="enter your todo",key= 'todo')
add_button = sg.Button(size=2, image_source='add.png',tooltip='add todos', key='Add')
list_box = sg.Listbox(values= functions.read_file(), key='todos',
                      enable_events=True, size=(45,10))
edit_button = sg.Button('Edit')
complete_button = sg.Button(size= 2,key="Complete", image_source='complete.png',tooltip='Click to complete')
exit_button = sg.Button('Exit')
message = sg.Text('',key='message')

layout=[[label_clock],[label],[input_box, add_button],[list_box, edit_button, complete_button],
        [exit_button, message]]
window =sg.Window('My To-Do-Up',
                  layout,font=('Helvetica',20) )

while True:
       event, values= window.read(timeout=1000)
       window['Clock'].update(value=time.strftime("%b-%d,%y %H:%M:%S"))
       # print(event)
       # print(values)
       # print(values['todos'])

       match event:
           case 'Add':
               if not values['todo']:
                 sg.popup_error("Error: The text input cannot be empty!")
               else:
                   window['todos'].update(values=functions.read_file())
                   todos = functions.read_file()
                   new_todos = values['todo'].strip()
                   todos.append(new_todos + '\n')
                   functions.update_file(todos)
                   window['todos'].update(values=todos)
                   window['todo'].update(value='')
           case 'Edit':
               try:
                       todo_to_edit = values['todos'][0]
                       new_todos = values['todo']

                       todos = functions.read_file()
                       index = todos.index(todo_to_edit)
                       todos[index] = new_todos + '\n'
                       functions.update_file(todos)
                       window['todos'].update(values = todos)
                       window['todo'].update(value = '')

               except IndexError:
                   sg.popup('Please select item you would  like to edit.', font=('Helvetica', 20))
           case 'Complete':
               try:
                   todo_complete = values['todos'][0]
                   todos = functions.read_file()
                   todos.remove(todo_complete)
                   functions.update_file(todos)
                   window['todos'].update(values = todos)
                   window['todo'].update(value = '')
               except IndexError:
                   sg.popup('Please select item you would  like to complete.', font=('Helvetica', 20))

           case 'Exit':
               break
           case "todos":
               window['todo'].update(value = values['todos'][0])
           case sg.WINDOW_CLOSED:
               break
window.close()