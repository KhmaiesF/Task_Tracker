import json
import os
import sys
from datetime import datetime  # Add this import

# Constants
TASKS_FILE = "tasks.json"

def load_tasks():
    """Load tasks from JSON file or return empty list if file doesn't exist"""
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, 'r') as f:
            return json.load(f)
    return []

def save_tasks(tasks):
    """Save tasks to JSON file"""
    with open(TASKS_FILE, 'w') as f:
        json.dump(tasks, f, indent=2)

def add_task(name, description=""):
    """Add a new task"""
    tasks = load_tasks()
    now = datetime.now().isoformat()
    new_task = {
        "id": len(tasks) + 1,
        "name": name,
        "description": description,
        "status": "todo",
        "createdAt": now,
        "updatedAt": now
    }
    tasks.append(new_task)
    save_tasks(tasks)
    print(f"Task '{name}' added with ID {new_task['id']}")

def update_task(task_id, name=None, description=None, status=None):
    """Update an existing task"""
    tasks = load_tasks()
    for task in tasks:
        if task['id'] == task_id:
            if name:
                task['name'] = name
            if description:
                task['description'] = description
            if status and status in ['todo', 'in_progress', 'done']:
                task['status'] = status
            task['updatedAt'] = datetime.now().isoformat()  # Update timestamp
            save_tasks(tasks)
            print(f"Task ID {task_id} updated")
            return
    print(f"Task ID {task_id} not found")

def delete_task(task_id):
    """Delete a task"""
    tasks = load_tasks()
    for i, task in enumerate(tasks):
        if task['id'] == task_id:
            del tasks[i]
            save_tasks(tasks)
            print(f"Task ID {task_id} deleted")
            return
    print(f"Task ID {task_id} not found")

def delete_tasks(task_ids):
    """Delete multiple tasks by their IDs"""
    tasks = load_tasks()
    initial_count = len(tasks)
    tasks = [task for task in tasks if task['id'] not in task_ids]
    save_tasks(tasks)
    deleted_count = initial_count - len(tasks)
    print(f"{deleted_count} task(s) deleted")

def list_tasks(status_filter=None):
    """List tasks with optional status filter"""
    tasks = load_tasks()
    if status_filter:
        filtered_tasks = [t for t in tasks if t['status'] == status_filter]
        print(f"\nTasks with status '{status_filter}':")
    else:
        filtered_tasks = tasks
        print("\nAll tasks:")
    
    if not filtered_tasks:
        print("No tasks found")
        return
    
    for task in filtered_tasks:
        print(f"\nID: {task['id']}")
        print(f"Name: {task['name']}")
        print(f"Description: {task['description']}")
        print(f"Status: {task['status']}")
        print(f"Created At: {task.get('createdAt', 'N/A')}")
        print(f"Updated At: {task.get('updatedAt', 'N/A')}")

def print_help():
    """Print help information"""
    print("""
Task Tracker CLI - Manage your tasks

Commands:
  add <name> [description]       - Add a new task
  update <id> [name] [description] [status] - Update a task
  delete <id>                   - Delete a task
  list                          - List all tasks
  list todo                     - List all todo tasks
  list in_progress              - List all in-progress tasks
  list done                     - List all done tasks
  help                          - Show this help message

Status values: todo, in_progress, done
""")

def main():
    if len(sys.argv) < 2:
        print_help()
        return

    command = sys.argv[1].lower()

    try:
        if command == "add":
            if len(sys.argv) < 3:
                print("Error: Task name is required")
                return
            name = sys.argv[2]
            description = " ".join(sys.argv[3:]) if len(sys.argv) > 3 else ""
            add_task(name, description)
        
        elif command == "update":
            if len(sys.argv) < 3:
                print("Error: Task ID is required")
                return
            try:
                task_id = int(sys.argv[2])
            except ValueError:
                print("Error: Task ID must be a number")
                return
            
            # Parse optional arguments
            name = None
            description = None
            status = None
            
            i = 3
            while i < len(sys.argv):
                arg = sys.argv[i]
                if arg in ['todo', 'in_progress', 'done'] and status is None:
                    status = arg
                elif name is None:
                    name = arg
                elif description is None:
                    description = arg
                else:
                    description += " " + arg
                i += 1
            
            update_task(task_id, name, description, status)
        
        elif command == "delete":
            if len(sys.argv) < 3:
                print("Error: At least one Task ID is required")
                return
            try:
                ids = [int(arg) for arg in sys.argv[2:]]
            except ValueError:
                print("Error: All Task IDs must be numbers")
                return
            delete_tasks(ids)
        
        elif command == "list":
            status_filter = sys.argv[2].lower() if len(sys.argv) > 2 else None
            valid_filters = ['todo', 'in_progress', 'done']
            if status_filter and status_filter not in valid_filters:
                print(f"Error: Invalid status filter. Use one of: {', '.join(valid_filters)}")
                return
            list_tasks(status_filter)
        
        elif command == "help":
            print_help()
        
        else:
            print(f"Error: Unknown command '{command}'")
            print_help()
    
    except Exception as e:
        print(f"An error occurred: {str(e)}")

if __name__ == "__main__":
    main()