import datetime
import json
import sys


# get the current time, without the microseconds
def get_time():
    return str(datetime.datetime.now().replace(microsecond=0))



def list_tasks(status=""):
    """
    List all tasks.
    Filter by status if provided
    """
    if status not in ["", "todo", "in-progress", "done"]:
        sys.exit(f"Invalid status: {status}")
    with open('data.json', 'r') as file:
        data = json.load(file)
        # print(data, '\n\n')
    if not status:
        for key, value in data.items():
            print(f"{key}: {value}")

    for task in data.keys():
        if status == data[task]["status"]:
            print(data[task])


# adding a new task
def add_task(description:str):
    """
    Add a new task.
    description should be a string.
    """
    if not description:
        sys.exit(f"Task description is required")
    elif type(description) is not str:
        sys.exit(f"Task description must be a string")

    with open('data.json', 'r') as file:
        tasks = json.load(file)
    # print(len(tasks.keys()))

    task_id = str(len(tasks.keys()) + 1)
    new_task = {
        "description": description,
        "status": "todo",
        "createdAt": get_time(),
        "updatedAt": get_time()
    }
    tasks[task_id] = new_task
    with open('data.json', 'w') as file:
        data = json.dumps(tasks, indent=4)
        file.write(data)

    print(f"Task added successfully\n(Task ID:{task_id})")


def mark(task_id:int, status:str):
    """
    Change the status of a task.
    """
    if status not in ["todo", "in-progress", "done"]:
        sys.exit(f"Invalid status: {status}")
    task_id = str(task_id)
    with open('data.json', 'r') as file:
        tasks = json.load(file)
    tasks[task_id]["status"] = status
    tasks[task_id]["updatedAt"] = get_time()

    with open('data.json', 'w') as file:
        data = json.dumps(tasks, indent=4)
        file.write(data)

    print(f"Marked '{tasks[task_id]["description"]}' as\n\t {status}")


def update(task_id:int, description:str):
    with open('data.json', 'r') as file:
        tasks = json.load(file)
    task_id = str(task_id)
    if task_id not in tasks.keys():
        sys.exit(f"Task ID not found: {task_id}")
    tasks[task_id]["description"] = description
    tasks[task_id]["updatedAt"] = get_time()
    with open('data.json', 'w') as file:
        data = json.dumps(tasks, indent=4)
        file.write(data)


def delete(task_id:int):
    with open('data.json', 'r') as file:
        tasks = json.load(file)
    task_id = str(task_id)
    if task_id not in tasks.keys():
        sys.exit(f"Task ID not found: {task_id}")

    del tasks[task_id]
    with open('data.json', 'w') as file:
        data = json.dumps(tasks, indent=4)
        file.write(data)

task1 = {
    "description":"test task",
    "status": "todo",
    "createdAt": get_time(),
    "updatedAt": get_time(),
}

delete(7)