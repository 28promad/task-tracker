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
        print("No tasks found")
    if not status:
        for task in data.keys():
            # print(f"{task}: \n\t{data[task]}")
            headers = list(data[task].keys())

            # values = list(data[task].values())
            # values = []
            temp = []
            for i in data[task].values():temp.append(i)
            # values.append(temp)
            values = [temp]

            table = tabulate.tabulate(tabular_data=values, headers=headers, tablefmt="rounded_grid")
            print(table)

    for task in data.keys():
        if status == data[task]["status"]:
            # print(data[task])
            headers = list(data[task].keys())

            # values = list(data[task].values())
            # values = []
            temp = []
            for i in data[task].values(): temp.append(i)
            # values.append(temp)
            values = [temp]

            table = tabulate.tabulate(tabular_data=values, headers=headers, tablefmt="rounded_grid")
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


# create a json file to store tasks information
if not os.path.exists('data.json'):
    with open('data.json', 'w') as new_file:
        new_file.write("{\n\t\n}")

main()