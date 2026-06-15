FILEPHATH ='todos.txt'


def read_file(filepath = FILEPHATH):
    with open(filepath , 'r') as file_local:
            return  file_local.readlines()

def update_file(tasks , filepath = FILEPHATH):
    with open(filepath ,'w') as file_local:
        file_local.writelines(tasks)


def convert_to_metter(feet, inches):
    results = feet * 0.3048 + inches * 0.0254
    return results