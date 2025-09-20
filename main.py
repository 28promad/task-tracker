import datetime
import json
import sys
import os
import tabulate



def get_time():
    """
    Get the current time, without the microseconds
    """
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
    if len(data.keys()) == 0:
        sys.exit("No tasks found")
    if not status:
        for task in data.keys():
            headers = ["ID"] + list(data[task].keys())
            temp = [list(data.keys()).index(task)]
            for i in data[task].values():temp.append(i)
            values = [temp]
            table = tabulate.tabulate(tabular_data=values, headers=headers, tablefmt=TABLE_FORMAT)
            print(table)

    for task in data.keys():
        if status == data[task]["status"]:
            headers = list(data[task].keys())
            temp = []
            for i in data[task].values(): temp.append(i)
            values = [temp]
            table = tabulate.tabulate(tabular_data=values, headers=headers, tablefmt=TABLE_FORMAT)
            print(table)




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


def delete_task(task_id:int):
    with open('data.json', 'r') as file:
        tasks = json.load(file)
    task_id = str(task_id)
    if task_id not in tasks.keys():
        sys.exit(f"Task ID not found: {task_id}")

    del tasks[task_id]
    with open('data.json', 'w') as file:
        data = json.dumps(tasks, indent=4)
        file.write(data)


def main():
    """
    Main function, handles system arguments & passes them to other functions
    """
    # print(sys.argv)
    arguments = len(sys.argv)
    if arguments < 2:
        sys.exit("Too few arguments")
    elif arguments > 4:
        sys.exit("Too many arguments")
    else:
        if sys.argv[1] == "list":
            if arguments == 2:
                list_tasks()
            elif arguments == 3:
                list_tasks(sys.argv[2])
            else:
                sys.exit(f"Invalid argument(s)")
        elif sys.argv[1] == "update":
            if arguments < 4:
                sys.exit(f"Too few arguments")
            elif arguments > 4:
                sys.exit(f"Too many arguments")

            if not sys.argv[2].isdigit():
                sys.exit(f"Task ID should be an integer")
            update(int(sys.argv[2]), sys.argv[3])
        elif sys.argv[1] == "add":
            if arguments > 3:
                sys.exit("Too many arguments")
            add_task(sys.argv[2])
        elif sys.argv[1] == "delete":
            if arguments > 3:
                sys.exit(f"Too many arguments")
            if not sys.argv[2].isdigit():
                sys.exit(f"Task ID should be an integer")
            delete_task(int(sys.argv[2]))
        elif sys.argv[1] == "mark":
            if arguments > 4:
                sys.exit(f"Too many arguments")
            elif arguments < 4:
                sys.exit(f"Too few arguments")

            if not sys.argv[2].isdigit():
                sys.exit(f"Task ID should be an integer")

            mark(int(sys.argv[2]), sys.argv[3])
        elif sys.argv[1] in ["help", "--help", "--h", "--Help"]:
            print(PROGRAM_DESCRIPTION)


# <-- CONSTANTS
TABLE_FORMAT = "rounded_grid"
PROGRAM_DESCRIPTION = """
Task Tracker
A CLI tool by Phil

Just as the name suggests you should be able to create and manage
tasks you've set for yourself, specifically the following properties:
\tDescription:
\t\tThe task itself
\tStatus:
\t\tThe task status
\tcreatedAt:
\t\tTime of task creation
\tupdatedAt:
\t\tTime of task update

The available commands are as follows:
\tadd [task_description]
\t\t Add a new task
\tmark [task_id] [status]
\t\t Mark a task as one of these {"todo", "in-progress", "done"}
\tupdate [task_id] [description]
\t\t Update a task with the provided description
\tdelete [task_id]
\t\t Delete the task with the specified id 

This is a work-in-progress,
updated only when I'm\t...\tBORED\t...
"""

# create a json file to store tasks information
if not os.path.exists('data.json'):
    with open('data.json', 'w') as new_file:
        new_file.write("{\n\t\n}")

with open('data.json', 'r') as file:
    length = len(file.readlines())

if length == 0:
    with open('data.json', 'w') as new_file:
        new_file.write("{\n\t\n}")

main()
