tasks=[]
next_id=1
def add_task(title):
    if title.strip() == "":
        print("Task title cannot be empty.")
        return
    global next_id
    task={
        "id": next_id,
        "title": title,
        "completed": False
    }
    tasks.append(task)
    next_id += 1
    


def view_tasks():
    if not tasks:
        print("No tasks available.")
        return
    for task in tasks:
        print(f"ID: {task['id']}, Title: {task['title']}, Completed: {task['completed']}")  


def complete_task(task_id):
    if task_id <= 0:
       return "Invalid task ID."
    for task in tasks:
        if task["id"] == task_id:
            if task["completed"]:
                return f"Task {task_id} is already completed."
            task["completed"] = True
            return f"Task {task_id} completed successfully."
    return f"Task {task_id} not found."


def delete_task(task_id):
    if task_id <= 0:
        return "Invalid task ID."
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            return f"Task {task_id} deleted successfully."
    return f"Task {task_id} not found."


