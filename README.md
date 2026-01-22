# Task Tracker
### (https://roadmap.sh/projects/task-tracker)

A simple yet powerful CLI tool for managing tasks from the command line. Keep track of your todos, work in progress, and completed tasks with ease.

## Features

- **Add Tasks** - Create new tasks with descriptions
- **List Tasks** - View all tasks or filter by status (todo, in-progress, done)
- **Update Tasks** - Modify task descriptions
- **Mark Status** - Change task status as you progress
- **Delete Tasks** - Remove tasks when no longer needed
- **Timestamps** - Automatic creation and update timestamps for all tasks
- **Formatted Output** - Clean table display using tabulate

## Installation

1. Clone or download this repository
2. Install required dependencies:
   ```bash
   pip install tabulate
   ```

## Usage

Run the tool with the following commands:

### Add a Task
```bash
python main.py add "Your task description"
```
Example:
```bash
python main.py add "Complete project documentation"
```

### List Tasks
View all tasks:
```bash
python main.py list
```

View tasks by status:
```bash
python main.py list [status]
```
Where `[status]` is one of: `todo`, `in-progress`, or `done`

Example:
```bash
python main.py list todo
python main.py list in-progress
python main.py list done
```

### Update a Task
```bash
python main.py update [task_id] "New description"
```
Example:
```bash
python main.py update 1 "Updated task description"
```

### Mark Task Status
```bash
python main.py mark [task_id] [status]
```
Where `[status]` is one of: `todo`, `in-progress`, or `done`

Example:
```bash
python main.py mark 1 in-progress
python main.py mark 1 done
```

### Delete a Task
```bash
python main.py delete [task_id]
```
Example:
```bash
python main.py delete 1
```

### Help
Display help information:
```bash
python main.py help
```

## Data Storage

All tasks are stored in `data.json` in a simple JSON format with the following structure:
```json
{
  "1": {
    "description": "Task description",
    "status": "todo",
    "createdAt": "2026-01-22 10:30:45",
    "updatedAt": "2026-01-22 10:30:45"
  }
}
```

## Requirements

- Python 3.x
- `tabulate` library for formatted table output

## License

This is a personal project created for learning and task management purposes.
