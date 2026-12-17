import os

def check_path(name):
    if os.path.isfile(name):
       print(f"'{name}' File Found.")
    elif os.path.isdir(name):
       print(f"'{name}' is a folder,not a file.")
    else:
       print(f"'{name}' does not exist.")



def search_file(filename):
    results=[]
    for root, dirs, files in os.walk("."):
        if filename in files:
            results.append(os.path.join(root, filename))
    return results   
      