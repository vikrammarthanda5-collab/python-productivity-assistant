def read_file(notes):
    try:
        with open(notes, 'r') as file:
            content = file.read()
        return content
    except FileNotFoundError:
        return f"File '{notes}' not found."

def write_file(notes,content):
    with open(notes,"w") as file:
        file.write(content)

def append_file(notes,content):
    with open(notes,"a") as file:
        file.write("\n"+content)

def create_file(name):
    try:
        with open(name,"x") as file:
            return f"File '{name}' created successfully."
    except FileExistsError:
        return f"File '{name}' already exists."      




