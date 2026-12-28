from tasks import (
    create_subtask,
    create_task,
    delete_item,
    get_item,
    toggle_completed,
    update_title,
)

def test_create_task_and_subtask():
    store = {}
    task_id = create_task("  Ship MVP  ", task_store=store)
    sub_id = create_subtask(task_id, " Write tests ", task_store=store)
    
    assert task_id == "1"
    assert sub_id == "1.1"
    assert store["1"]["title"] == "Ship MVP"
    assert store["1"]["completed"] is False
    assert get_item("1.1", task_store=store) == {
        "title": "Write tests",
        "completed": False,
    }
    
def test_update_title():
    store = {}
    t1 = create_task("Draft", task_store=store)
    s1 = create_subtask(t1, "Outline", task_store=store)
    
    assert update_title(t1, "Final Draft", task_store=store) is True
    assert update_title(s1, "Review", task_store=store) is True
    
    assert get_item(t1, task_store=store)["title"] == "Final Draft"
    
def test_toggle_completed():
    store = {}
    t1 = create_task("Draft", task_store=store)
    
    assert toggle_completed(t1, task_store=store) is True
    assert store[t1]["completed"] is True
    
    assert toggle_completed(t1, task_store=store) is True
    assert store[t1]["completed"] is False
    
def test_delete():
    store = {}
    t1 = create_task("Delete Me.", task_store=store)
    
    assert get_item(t1, task_store=store) is not None
    assert delete_item(t1, task_store=store) is True
    assert get_item(t1, task_store=store) is None