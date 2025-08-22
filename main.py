import datetime
import json
import sys

def get_time():
    return str(datetime.datetime.now().replace(microsecond=0))

def list_tasks(status=""):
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


task1 = {
    "description":"test task",
    "status": "todo",
    "createdAt": get_time(),
    "updatedAt": get_time(),
}


example_tasks = {
    "1":task1,
    "2":task1
}
"""
with open('data.json', 'w') as file:
    tempData = json.dumps(example_tasks, indent=4)
    file.write(tempData)
"""
list_tasks("in-asasd")