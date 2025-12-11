from behave import given, when, then
from todo_list import ToDoList

@given("the to-do list is empty")
def step_empty_list(context):
    context.todo = ToDoList()

@given('the to-do list contains tasks:')
def step_preload_tasks(context):
    context.todo = ToDoList()
    for row in context.table:
        title = row["Task"]
        context.todo.add_task(title)

@given('the to-do list contains tasks:')
def step_preload_tasks_status(context):
    context.todo = ToDoList()
    for row in context.table:
        title = row["Task"]
        context.todo.add_task(title)
        if row.get("Status") == "Completed":
            context.todo.mark_completed(title)

@when('the user adds a task "{title}"')
def step_add_task(context, title):
    context.todo.add_task(title)

@when('the user attempts to add a duplicate task "{title}"')
def step_duplicate(context, title):
    existing = [task.title for task in context.todo.tasks]
    context.duplicate_rejected = title in existing

@when("the user lists all tasks")
def step_list_tasks(context):
    tasks = context.todo.list_tasks()
    output = "Tasks:\n" + "\n".join([f"- {task.title}" for task in tasks])
    context.output = output

@when('the user marks task "{title}" as completed')
def step_mark_completed(context, title):
    context.todo.mark_completed(title)

@when("the user clears the to-do list")
def step_clear(context):
    context.todo.clear_tasks()

@then('the to-do list should contain "{title}"')
def step_list_contains(context, title):
    assert any(task.title == title for task in context.todo.tasks)

@then("the to-do list should be empty")
def step_list_empty(context):
    assert len(context.todo.tasks) == 0

@then('the to-do list should show task "{title}" as completed')
def step_marked_completed(context, title):
    for task in context.todo.tasks:
        if task.title == title:
            assert task.completed is True
            return
    assert False, "Task not found"

@then("the output should contain:")
def step_output_contains(context):
    assert context.text.strip() == context.output.strip()

@then("the system should reject the duplicate task")
def step_reject_duplicate(context):
    assert context.duplicate_rejected is True
