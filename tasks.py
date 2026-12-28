tasks = {}

def _next_task_id(task_store):
    existing = [int(k) for k in task_store.keys() if k.isdigit()]
    return str(max(existing, default=0) + 1)

def _next_subtask_id(parent_task, task_id):
    subs = parent_task["subtasks"]
    existing = []
    for k in subs.keys():
        parts = k.split(".")
        if len(parts) == 2 and parts[1].isdigit():
            existing.append(int(parts[1]))
    return f"{task_id}.{max(existing, default=0) + 1}"

def create_task(title, task_store = tasks):
    task_id = _next_task_id(task_store)
    task_store[task_id] = {
        "title": title.strip(),
        "completed": False,
        "subtasks": {},
    }
    return task_id

def create_subtask(task_id, title, task_store=tasks):
    parent = task_store.get(str(task_id))
    if not parent:
        return None
    sub_id = _next_subtask_id(parent, str(task_id))
    parent["subtasks"][sub_id] = {
        "title": title.strip(),
        "completed": False,
    }
    return sub_id

def list_tasks(task_store=tasks):
    return task_store

def get_item(item_id, task_store=tasks):
    item_id = str(item_id)
    if item_id in task_store:
        return task_store[item_id]
    if "." in item_id:
        parent_id = item_id.split(".", 1)[0]
        parent = task_store.get(parent_id)
        if parent:
            return parent["subtasks"].get(item_id)
    return None

def update_title(item_id, new_title, task_store=tasks):
    item = get_item(item_id, task_store)
    if not item:
        return False
    item["title"] = new_title.strip()
    return True

def toggle_completed(item_id, task_store=tasks):
    item = get_item(item_id, task_store)
    if not item:
        return False
    item["completed"] = not item["completed"]
    return True

def delete_item(item_id, task_store=tasks):
    item_id = str(item_id)
    if item_id in task_store:
        del task_store[item_id]
        return True
    if "." in item_id:
        parent_id = item_id.split(".", 1)[0]
        parent = task_store.get(parent_id)
        if parent and item_id in parent["subtasks"]:
            del parent["subtasks"][item_id]
            return True
    return False

def print_tasks(task_store=tasks):
    if not task_store:
        print("No tasks yet.")
        return
    for taskid, task in task_store.items():
        mark = "x" if task["completed"] else " "
        subs = task["subtasks"]
        print(f"[{mark}] {taskid}: {task['title']}")
        for subid, sub in subs.items():
            sub_mark = "x" if sub["completed"] else " "
            print(f"    └─ [{sub_mark}] {subid}: {sub['title']}")

def run_menu():
    while True:
        print("\n1. View Tasks\n2. Add Task\n3. Add Subtask\n4. Rename\n5. Toggle\n6. Delete\n0. Return")
        choice = input("Select: ").strip()
        
        if choice == "1":
            print_tasks()
        elif choice == "2":
            title = input("Task Title: ").strip()
            if title:
                tid = create_task(title)
                print(f"Created task {tid}.")
        elif choice == "3":
            taskid = input("Parent task ID: ").strip()
            title = input("Subtask title: ").strip()
            if taskid and title:
                subid = create_subtask(taskid, title)
                print(f"Created subtask {subid}." if subid else "Parent task not found.")
        elif choice == "4":
            item_id = input("Task or subtask ID: ").strip()
            title = input("New title: ").strip()
            print("Renamed." if update_title(item_id, title) else "ID not found.")
        elif choice == "5":
            item_id = input("Task or subtask ID: ").strip()
            print("Toggled." if toggle_completed(item_id) else "ID not found.")
        elif choice == "6":
            item_id = input("Task or subtask ID: ").strip()
            print("Deleted." if delete_item(item_id) else "ID not found.")
        elif choice == "0":
            break
        else:
            print("Invalid option.")
        
if __name__ == "__main__":
    t1 = create_task("Build an app")
    create_subtask(t1, "Keep it simple")
    run_menu()